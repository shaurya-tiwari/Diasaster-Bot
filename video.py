# video.py
"""
Video capture / reconnect module.

Provides:
    start_capture(stream_url, frame_queue, stop_event, display_res="320x240")

This function is blocking and intended to run inside a daemon thread.
It continuously reads frames from the provided stream_url (e.g. ESP32-CAM MJPEG URL),
resizes to display_res and pushes frames into frame_queue (dropping oldest if full).
It automatically reconnects on failure with exponential backoff.
"""
import cv2
import time
import queue


def parse_res(res_str):
    """Parse strings like '320x240' -> (320, 240)."""
    w, h = map(int, res_str.split("x"))
    return w, h


def start_capture(stream_url, frame_queue, stop_event, display_res="320x240"):
    """
    Continuously capture frames from stream_url and push them into frame_queue.

    Args:
        stream_url (str): e.g. "http://192.168.4.1:81/stream"
        frame_queue (queue.Queue): shared queue where frames (BGR numpy arrays) are pushed
        stop_event (threading.Event): when set, loop breaks and function returns
        display_res (str): resolution to resize frames for consistency, e.g. "320x240"
    """
    reconnect_delay = 1.0
    w, h = parse_res(display_res)
    cap = None

    while not stop_event.is_set():
        # Ensure capture is open; try to connect if not
        if cap is None or not getattr(cap, "isOpened", lambda: False)():
            try:
                cap = cv2.VideoCapture(stream_url)
                # small pause to let connection establish
                time.sleep(0.4)
                if not cap.isOpened():
                    raise RuntimeError("unable to open stream")
                # reset backoff
                reconnect_delay = 1.0
            except Exception:
                # Wait and retry with backoff
                time.sleep(reconnect_delay)
                reconnect_delay = min(reconnect_delay * 2, 10.0)
                cap = None
                continue

        # Read a frame
        try:
            ret, frame = cap.read()
        except Exception:
            ret, frame = False, None

        if not ret or frame is None:
            # Force reconnect on failure
            try:
                cap.release()
            except Exception:
                pass
            cap = None
            time.sleep(0.2)
            continue

        # Resize frame for consistent processing/display
        try:
            frame_disp = cv2.resize(frame, (w, h))
        except Exception:
            frame_disp = frame

        # Push into queue, dropping oldest if queue is full
        try:
            if frame_queue.full():
                try:
                    _ = frame_queue.get_nowait()
                except Exception:
                    pass
            frame_queue.put_nowait(frame_disp)
        except queue.Full:
            # best-effort drop if still full
            pass

    # Cleanup on exit
    try:
        if cap is not None and cap.isOpened():
            cap.release()
    except Exception:
        pass
