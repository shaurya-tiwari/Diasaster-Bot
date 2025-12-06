# detector.py
"""
Lightweight detection wrapper for MobileNet-SSD.
Exposes a Detector class with:
    - Detector(conf_threshold=0.5)
    - enabled() -> bool
    - infer(frame) -> (annotated_frame, found_bool, best_conf)
"""
import os
import cv2
import numpy as np
from config import PROTOTXT, CAFFEMODEL, PERSON_CLASS_ID


class Detector:
    def __init__(self, prototxt=PROTOTXT, model=CAFFEMODEL, conf_threshold=0.5):
        """
        Load MobileNet-SSD model from given files.
        If loading fails (files missing/corrupt), self.net remains None.
        """
        self.net = None
        self.conf_threshold = float(conf_threshold)
        # Try to load only if files exist
        if prototxt and model and os.path.exists(prototxt) and os.path.exists(model):
            try:
                self.net = cv2.dnn.readNetFromCaffe(prototxt, model)
            except Exception as e:
                # Keep net as None; calling code should handle disabled detector.
                print("Detector load error:", e)
                self.net = None
        else:
            # model files not present
            self.net = None

    def enabled(self):
        """Return True if the model is loaded and ready."""
        return self.net is not None

    def infer(self, frame):
        """
        Run inference on a single BGR frame.

        Args:
            frame: numpy array (BGR) from OpenCV.

        Returns:
            annotated (np.array): copy of frame with boxes/labels drawn.
            found (bool): whether a 'person' was detected above threshold.
            best_conf (float): highest confidence detected for person class (0..1).
        """
        if not self.enabled():
            # Return frame as-is, no detection
            return frame.copy(), False, 0.0

        h, w = frame.shape[:2]
        # Preprocess for MobileNet-SSD
        blob = cv2.dnn.blobFromImage(
            cv2.resize(frame, (300, 300)), 0.007843, (300, 300), 127.5
        )
        self.net.setInput(blob)
        detections = self.net.forward()

        annotated = frame.copy()
        found = False
        best_conf = 0.0

        # iterate detections
        for i in range(detections.shape[2]):
            conf = float(detections[0, 0, i, 2])
            cls = int(detections[0, 0, i, 1])
            if cls == PERSON_CLASS_ID and conf >= self.conf_threshold:
                # bounding box
                box = detections[0, 0, i, 3:7] * np.array([w, h, w, h])
                (sx, sy, ex, ey) = box.astype("int")
                # clamp box coords
                sx, sy = max(0, sx), max(0, sy)
                ex, ey = min(w - 1, ex), min(h - 1, ey)
                # draw
                cv2.rectangle(annotated, (sx, sy), (ex, ey), (0, 255, 0), 2)
                text = f"Person {conf:.2f}"
                cv2.putText(
                    annotated,
                    text,
                    (sx, max(0, sy - 6)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.45,
                    (0, 255, 0),
                    1,
                )
                found = True
                if conf > best_conf:
                    best_conf = conf

        return annotated, found, float(best_conf)
