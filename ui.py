# ui.py
"""
UI helpers for Streamlit:
- render_sidebar(defaults): render config controls and return a dict of values
- placeholders(): create main layout placeholders and return them
"""

import streamlit as st

def render_sidebar(defaults):
    """
    Render the sidebar config panel and return a config dict.
    'defaults' should be a dict containing default values for fields.
    """
    st.sidebar.title("Config Panel")

    stream_url = st.sidebar.text_input("ESP32-CAM stream URL", value=defaults.get("esp_url", "http://192.168.4.1:81/stream"))
    display_res = st.sidebar.selectbox("Display resolution", ["640x480", "320x240", "160x120"], index=1)    # use for shift the pixels of video 
    model_choice = st.sidebar.selectbox("Model", ["MobileNet-SSD (recommended)", "None (display only)"])
    conf_threshold = st.sidebar.slider("Confidence threshold", 0.1, 0.99, float(defaults.get("conf_threshold", 0.5)), 0.05)
    consecutive = st.sidebar.slider("Consecutive frames to confirm", 1, 6, defaults.get("consecutive", 3))
    process_every = st.sidebar.slider("Process every Nth frame", 1, 5, defaults.get("process_every", 2))
    cooldown = st.sidebar.number_input("Alert cooldown (s)", min_value=1, max_value=300, value=defaults.get("cooldown", 10))
    snapshot_dir = st.sidebar.text_input("Snapshot folder", value=defaults.get("snapshot_dir", "snapshots"))
    mqtt_broker = st.sidebar.text_input("MQTT broker (optional)", value=defaults.get("mqtt_broker", ""))
    mqtt_topic = st.sidebar.text_input("MQTT topic", value=defaults.get("mqtt_topic", "robot/alert"))
    auto_save = st.sidebar.checkbox("Auto-save snapshots", value=defaults.get("auto_save", True))

    st.sidebar.markdown("---")
    start = st.sidebar.button("Start Detection")
    stop = st.sidebar.button("Stop Detection")
    manual_snap = st.sidebar.button("Manual Snapshot")

    return {
        "esp_url": stream_url,
        "display_res": display_res,
        "model_choice": model_choice,
        "conf_threshold": conf_threshold,
        "consecutive": consecutive,
        "process_every": process_every,
        "cooldown": cooldown,
        "snapshot_dir": snapshot_dir,
        "mqtt_broker": mqtt_broker,
        "mqtt_topic": mqtt_topic,
        "auto_save": auto_save,
        "start": start,
        "stop": stop,
        "manual_snap": manual_snap
    }

def placeholders():
    """
    Create main UI placeholders and return them in a dict.
    Caller will update these during the runtime loop.
    """
    st.title("🚨 Rescue Robot — Live Monitor")
    left_col, right_col = st.columns([3, 1])

    with left_col:
        stream_ph = st.empty()
        fps_ph = st.empty()

    with right_col:
        st.markdown("### Status Panel")
        status_ph = st.empty()
        alert_ph = st.empty()
        history_ph = st.empty()

    return {
        "stream": stream_ph,
        "fps": fps_ph,
        "status": status_ph,
        "alert": alert_ph,
        "history": history_ph
    }
