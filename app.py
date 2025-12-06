# app.py
"""
Main orchestrator for Rescue Robot Streamlit app.
Responsible for:
- Rendering UI via ui.render_sidebar() and ui.placeholders()
- Starting/stopping capture & detection threads
- Displaying annotated frames + status + snapshots
Note: heavy logic is in separate modules (video.py, detector.py, utils.py, mqtt_client.py)
"""

import streamlit as st
import threading
import time
import queue
import cv2
import os

from ui import render_sidebar, placeholders
from video import start_capture
from detector import Detector
from utils import save_snapshot, ensure_dir
from config import ESP_STREAM_URL_DEFAULT, SNAPSHOT_DIR
from mqtt_client import send_alert  # optional; safe if broker empty

# --- Page setup ---
st.set_page_config("Rescue Robot Monitor", layout="wide")
defaults = {
    "esp_url": ESP_STREAM_URL_DEFAULT,
    "conf_threshold": 0.5,
    "consecutive": 3,
    "process_every": 2,
    "cooldown": 10,
    "snapshot_dir": SNAPSHOT_DIR,
    "mqtt_broker": "",
    "mqtt_topic": "robot/alert",
    "auto_save": True,
}

# Render UI and placeholders
cfg = render_sidebar(defaults)
ph = placeholders()

# --- Session state defaults ---
if "running" not in st.session_state:
    st.session_state.running = False
if "last_alert_time" not in st.session_state:
    st.session_state.last_alert_time = 0
if "consec_count" not in st.session_state:
    st.session_state.consec_count = 0
if "frame_count" not in st.session_state:
    st.session_state.frame_count = 0

# Shared objects between threads
frame_q = queue.Queue(maxsize=2)
stop_event = threading.Event()
annotated_lock = threading.Lock()
annotated_frame = None

# Threads refs (so we can join/replace)
capture_thr = None
detect_thr = None


def detection_thread_fn(local_cfg):
    """
    Pull frames from frame_q, run detection every Nth frame, manage consecutive logic & cooldown,
    save snapshots and optionally send MQTT alerts.
    """
    global annotated_frame
    detector = None
    if local_cfg["model_choice"].startswith("MobileNet"):
        detector = Detector(conf_threshold=local_cfg["conf_threshold"])

    while not stop_event.is_set():
        try:
            frame = frame_q.get(timeout=1.0)
        except queue.Empty:
            continue

        st.session_state.frame_count += 1

        # If detector not available, just pass the frame through
        if detector is None or (
            st.session_state.frame_count % local_cfg["process_every"] != 0
        ):
            with annotated_lock:
                annotated_frame = frame.copy()
            continue

        annotated, found, conf = detector.infer(frame)
        if found:
            st.session_state.consec_count += 1
        else:
            st.session_state.consec_count = 0

        now = time.time()
        if st.session_state.consec_count >= local_cfg["consecutive"]:
            if now - st.session_state.last_alert_time > local_cfg["cooldown"]:
                st.session_state.last_alert_time = now
                # save snapshot if configured
                if local_cfg["auto_save"]:
                    ensure_dir(local_cfg["snapshot_dir"])
                    path = save_snapshot(annotated, folder=local_cfg["snapshot_dir"])
                    ph["alert"].info(f"ALERT saved: {path}")
                # mqtt publish (optional)
                if local_cfg["mqtt_broker"]:
                    payload = f'{{"time":"{time.ctime()}","msg":"human_detected"}}'
                    try:
                        send_alert(
                            local_cfg["mqtt_broker"], local_cfg["mqtt_topic"], payload
                        )
                    except Exception as e:
                        ph["status"].warning(f"MQTT publish failed: {e}")

        # draw banner while cooldown active
        if (time.time() - st.session_state.last_alert_time) < local_cfg["cooldown"]:
            h, w = annotated.shape[:2]
            cv2.rectangle(annotated, (0, 0), (w, 36), (0, 0, 255), -1)
            cv2.putText(
                annotated,
                "!! HUMAN DETECTED !!",
                (8, 24),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 255, 255),
                2,
            )

        with annotated_lock:
            annotated_frame = annotated.copy()


def start_system(local_cfg):
    """
    Start capture + detection threads using given config dict.
    """
    global capture_thr, detect_thr, stop_event
    if st.session_state.running:
        return
    stop_event.clear()
    st.session_state.consec_count = 0
    st.session_state.frame_count = 0
    st.session_state.last_alert_time = 0

    ensure_dir(local_cfg["snapshot_dir"])

    # start capture thread
    capture_thr = threading.Thread(
        target=start_capture,
        args=(local_cfg["esp_url"], frame_q, stop_event, local_cfg["display_res"]),
        daemon=True,
    )
    capture_thr.start()

    # start detection thread
    detect_thr = threading.Thread(
        target=detection_thread_fn, args=(local_cfg,), daemon=True
    )
    detect_thr.start()

    st.session_state.running = True
    ph["status"].success("System started.")


def stop_system():
    """
    Stop threads and clear queue.
    """
    global stop_event
    if not st.session_state.running:
        return
    stop_event.set()
    time.sleep(0.2)
    # drain queue
    try:
        while not frame_q.empty():
            frame_q.get_nowait()
    except Exception:
        pass
    st.session_state.running = False
    ph["status"].info("System stopped.")


# Handle sidebar buttons
if cfg["start"]:
    start_system(cfg)
if cfg["stop"]:
    stop_system()
if cfg["manual_snap"]:
    with annotated_lock:
        if annotated_frame is not None:
            path = save_snapshot(
                annotated_frame, folder=cfg["snapshot_dir"], prefix="manual"
            )
            st.sidebar.success(f"Saved snapshot: {path}")
        else:
            st.sidebar.warning("No frame available to save.")

# Main UI loop to display annotated frames & status
prev_time = time.time()
display_count = 0
try:
    while True:
        time.sleep(0.03)  # small sleep to yield
        with annotated_lock:
            frame = None if annotated_frame is None else annotated_frame.copy()

        if frame is None:
            if st.session_state.running:
                ph["stream"].text("Waiting for frames...")
            else:
                ph["stream"].text("System stopped. Click Start in sidebar.")
            ph["fps"].text("")
            time.sleep(0.1)
            continue

        # convert BGR->RGB for display
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        ph["stream"].image(rgb, use_column_width=True)

        # fps info (display only)
        display_count += 1
        if time.time() - prev_time >= 1.0:
            ph["fps"].info(
                f"Display FPS: {display_count} | Processed: {st.session_state.frame_count}"
            )
            display_count = 0
            prev_time = time.time()

        # update status & history
        last_alert = (
            time.ctime(st.session_state.last_alert_time)
            if st.session_state.last_alert_time
            else "never"
        )
        ph["status"].markdown(
            f"- Running: **{st.session_state.running}**  \n- Consecutive detections: **{st.session_state.consec_count}**  \n- Last alert: **{last_alert}**"
        )

        # show recent snapshots
        try:
            snaps = sorted(
                [
                    f
                    for f in os.listdir(cfg["snapshot_dir"])
                    if f.lower().endswith((".jpg", ".png", ".jpeg"))
                ],
                reverse=True,
            )[:6]
        except Exception:
            snaps = []
        if snaps:
            ph["history"].markdown("**Saved snapshots**")
            cols = st.columns(len(snaps))
            for c, s in zip(cols, snaps):
                try:
                    c.image(
                        os.path.join(cfg["snapshot_dir"], s),
                        use_column_width=True,
                        caption=s,
                    )
                except Exception:
                    pass
        else:
            ph["history"].markdown("No snapshots yet.")

except Exception:
    # Ensures we try to stop cleanly if Streamlit session ends
    stop_system()
