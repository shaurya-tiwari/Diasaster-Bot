# config.py
import os

# Default ESP32-CAM stream URL (you will change this in the Streamlit UI)
ESP_STREAM_URL_DEFAULT = "http://192.168.4.1:81/stream"

# Folders
SNAPSHOT_DIR = "snapshots"
MODEL_DIR = "model_files"

# Model file paths
PROTOTXT = os.path.join(MODEL_DIR, "MobileNetSSD_deploy.prototxt")
CAFFEMODEL = os.path.join(MODEL_DIR, "MobileNetSSD_deploy.caffemodel")

# MobileNet-SSD class ID for "person"
PERSON_CLASS_ID = 15
