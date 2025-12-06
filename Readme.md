🚨 Disaster-Rescue Robot — Live Human Detection (Streamlit + ESP32-CAM)
This project uses an ESP32-CAM robot to stream live video into a Streamlit dashboard, where a MobileNet-SSD model detects humans trapped in debris or disaster zones.

⚡ Robot streams → Streamlit receives → Model detects → Alerts trigger + snapshots saved.

🛠 Requirements
Python 3.8+

ESP32-CAM module

Windows / macOS / Linux

Stable internet (only for first setup)

📁 Project Structure
Disaster Bot/
│
├── app.py
├── detector.py
├── video.py
├── ui.py
├── utils.py
├── mqtt_client.py
├── download_models.py
│
├── model_files/ # Place your model files here
├── snapshots/ # Saved alert images
├── requirements.txt
└── README.md

🚀 How To Run the Project (Windows PowerShell)
Follow these steps exactly.

1️⃣ Allow PowerShell to run scripts (one-time)
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

2️⃣ Create Virtual Environment
python -m venv venv

3️⃣ Activate the Virtual Environment
venv\Scripts\Activate.ps1

You should now see something like:
(venv) PS C:\Users\shaurya\Desktop\Code\Disaster Bot>

4️⃣ Install All Required Packages
pip install -r requirements.txt

This installs:

streamlit

opencv-python

numpy

paho-mqtt

5️⃣ Download the Model Files (IMPORTANT)
The MobileNet-SSD model is large and not stored in GitHub.
Download both files from Google Drive:

Model download folder:
https://drive.google.com/drive/folders/1zAvhq4Vo3-Q12XPxfwtJkJi9QzbyK6fc?usp=sharing

Download:

MobileNetSSD_deploy.prototxt

MobileNetSSD_deploy.caffemodel

Place them into:
Disaster Bot/model_files/

Your final folder should look like:

model_files/
MobileNetSSD_deploy.prototxt
MobileNetSSD_deploy.caffemodel

6️⃣ Run the Streamlit App
streamlit run app.py

Open the URL shown in terminal (usually http://localhost:8501).

🎮 Using the App
Enter your ESP32-CAM stream URL, e.g.
http://192.168.4.1:81/stream

Set display resolution (320x240 recommended)

Choose MobileNet-SSD

Click Start Detection

Robot stream appears + human detection activates

Alerts automatically save snapshots in /snapshots

📝 Notes
model_files/ is ignored in Git — teammates must download models manually.

If ESP32 stream does not load:

Check ESP & PC are on same WiFi network

Confirm the ESP IP address from Serial Monitor

Try opening the stream URL in browser first

🧑‍💻 Quick Developer Commands
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py