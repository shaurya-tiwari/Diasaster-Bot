# mqtt_client.py
"""
Safe MQTT helper: tries to use paho.mqtt if available.
If not installed, send_alert() will return False and print a friendly message.
"""

def _try_import_paho():
    try:
        import paho.mqtt.publish as publish
        return publish
    except Exception:
        return None

_publish = _try_import_paho()

def send_alert(broker, topic, payload, timeout=3):
    """
    Send a single MQTT message. Returns True on success, False otherwise.
    If paho-mqtt isn't installed or broker is empty, returns False.
    """
    if not broker:
        # no broker configured (expected in many setups)
        return False

    if _publish is None:
        # paho.mqtt not installed — log friendly message and return False
        print("MQTT not available: install 'paho-mqtt' to enable MQTT alerts.")
        return False

    try:
        _publish.single(topic, payload, hostname=broker, timeout=timeout)
        return True
    except Exception as e:
        print("MQTT publish error:", e)
        return False
