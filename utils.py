# utils.py
import os
from datetime import datetime
import cv2


def ensure_dir(path):
    """
    Ensure a directory exists.
    """
    if not os.path.exists(path):
        os.makedirs(path, exist_ok=True)


def timestamp_str():
    """
    Return a compact timestamp string for filenames.
    """
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def save_snapshot(frame, folder="snapshots", prefix="alert"):
    """
    Save a BGR OpenCV frame as a compressed JPEG in 'folder' with a timestamped name.
    Returns the full path to the saved file.
    """
    ensure_dir(folder)
    ts = timestamp_str()
    filename = f"{prefix}_{ts}.jpg"
    path = os.path.join(folder, filename)
    # Save with reasonable JPEG quality
    try:
        cv2.imwrite(path, frame, [int(cv2.IMWRITE_JPEG_QUALITY), 80])
    except Exception as e:
        # If saving fails, raise so caller can handle/log
        raise
    return path


def pretty_time(ts=None):
    """
    Convert a timestamp (seconds since epoch) to a human-readable string.
    If ts is None, returns current time string.
    """
    if ts is None:
        return datetime.now().isoformat()
    try:
        return datetime.fromtimestamp(ts).isoformat()
    except Exception:
        return str(ts)
