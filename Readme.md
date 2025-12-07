<h1 align="center">🚨 Disaster-Rescue Robot — Live Human Detection (Streamlit + ESP32-CAM)</h1>

<p align="center">
  <i>ESP32-CAM streams live video to Streamlit dashboard with MobileNet-SSD human detection for disaster zones.<br>
  <b>Robot streams → Streamlit receives → AI detects humans → Alerts + snapshots saved!</b>
  </i>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Backend-Streamlit-ff4b4b?style=for-the-badge&logo=streamlit">
  <img src="https://img.shields.io/badge/AI-MobileNet%20SSD-27338e?style=for-the-badge&logo=opencv">
  <img src="https://img.shields.io/badge/Hardware-ESP32%20CAM-red?style=for-the-badge&logo=esp32">
  <img src="https://img.shields.io/badge/MQTT-Paho%20MQTT-0078D4?style=for-the-badge&logo=mqtt">
  <img src="https://img.shields.io/badge/Offline-Setup-brightgreen?style=for-the-badge">
</p>

---

## ✨ Features

- 🚨 <b>Real-time human detection:</b> MobileNet-SSD identifies trapped humans in disaster debris.
- 📹 <b>Live ESP32-CAM streaming:</b> Direct video feed to Streamlit dashboard.
- 🔔 <b>Automatic alerts:</b> Snapshots saved when humans detected in /snapshots folder.
- 🌐 <b>MQTT communication:</b> Reliable robot-to-dashboard data transfer.
- 📱 <b>Cross-platform:</b> Works on Windows, macOS, Linux.

---

<h2 align="center">📁 Project Structure</h2>
<div align="left">

  <br>
 Disaster Bot/<br>
├── app.py <br>
├── detector.py<br>
├── video.py<br>
├── ui.py<br>
├── utils.py<br>
├── mqtt_client.py<br>
├── download_models.py<br>
├── model_files/ # Place your model files here<br>
├── snapshots/ # Saved alert images<br>
├── requirements.txt<br>
└── README.md<br>
</div>

---

## 🛠️ Tech Stack

<table>
  <tr>
    <td><strong>Dashboard</strong></td>
    <td>Streamlit (Python)</td>
  </tr>
  <tr>
    <td><strong>AI Detection</strong></td>
    <td>MobileNet-SSD (OpenCV DNN)</td>
  </tr>
  <tr>
    <td><strong>Robot Hardware</strong></td>
    <td>ESP32-CAM Module</td>
  </tr>
  <tr>
    <td><strong>Communication</strong></td>
    <td>Paho MQTT Client</td>
  </tr>
  <tr>
    <td><strong>Video Processing</strong></td>
    <td>OpenCV-Python</td>
  </tr>
</table>

---

## 🚀 Getting Started (Windows PowerShell)

<ol>
  <li><b>Enable PowerShell scripts (one-time):</b>
    <pre>Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser</pre>
  </li>
  <li><b>Create virtual environment:</b>
    <pre>python -m venv venv</pre>
  </li>
  <li><b>Activate environment:</b>
    <pre>venv\Scripts\Activate.ps1</pre>
  </li>
  <li><b>Install dependencies:</b>
    <pre>pip install -r requirements.txt</pre>
  </li>
  <li><b><b>Download model files (CRITICAL):</b></b><br>
    Get from: <a href="https://drive.google.com/drive/folders/1zAvhq4Vo3-Q12XPxfwtJkJi9QzbyK6fc?usp=sharing">Google Drive</a><br>
    Place <e>MobileNetSSD_deploy.prototxt</code> and de>MobileNetSSD_deploy.caffemodel</code> in de>model_files/</code>
  </li>
  <li><b>Run Streamlit app:</b>
    <pre>streamlit run app.py</pre>
  </li>
  <li><b>Open browser:</b> http://localhost:8501
  </li>
</ol>

---

## 🎮 Usage Instructions

1. Enter ESP32-CAM stream URL: de>http://192.168.4.1:81/stream</code>
2. Set resolution: 320x240 (recommended)
3. Select MobileNet-SSD detector
4. Click **Start Detection**
5. Watch live stream + human detection
6. Alerts auto-save snapshots to de>/snapshots</code>

**ESP32 Troubleshooting:**
- Ensure ESP32 & PC on same WiFi
- Verify IP from Serial Monitor
- Test stream URL in browser first

---

## 👤 Author

<p align="center">
  <a href="https://github.com/shaurya-tiwari">
    <img src="https://img.shields.io/badge/GitHub-shaurya%20tiwari-blue?style=flat-square&logo=github">
  </a>
</p>

---

<p align="center"><i>⭐ Star the repo! Contributions welcome — help improve disaster response tech! [web:1][web:21][web:6]</i></p>
