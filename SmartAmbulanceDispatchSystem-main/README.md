# 🚑 Smart Ambulance Dispatch System

An intelligent, one-click emergency response system designed to help hospitals **quickly locate and assign the nearest available ambulance**, using basic **Machine Learning (KNN)** and **location-based logic**.

> 🧠 Built for emergency situations where **every second counts**, this system reduces manual coordination time and supports hospital networks in faster ambulance allocation.

---

## 💡 Features

- 🆘 **One-Click Emergency Button** – Web-based SOS interface for instant ambulance request
- 📍 **Auto Location Detection** – Uses browser geolocation API to get current position
- 🚑 **Nearest Ambulance Locator** – Uses KNN to find the closest available unit
- 🏥 **Hospital Bed Status** – Checks for hospitals with available beds
- 🌐 **Web-Based Interface** – Responsive design works on mobile and desktop
- 🧪 **Real-Time Dispatch** – Instant ambulance allocation with distance calculation
- 📄 **Python Flask Backend** – Built using Flask, Pandas, Scikit-learn, Geopy

---

## 📁 Project Structure

SmartAmbulanceDispatchSystem/
├── app.py                 # Flask web application
├── run_web_app.py         # Web app runner
├── ambulance_dispatch.py  # Original CLI version
├── templates/
│   └── index.html         # Web interface
├── mock_data.csv
├── requirements.txt
└── README.md
---
## 🚀 How to Run

### Web Application (Recommended)
```bash
git clone <repo-url>
cd SmartAmbulanceDispatchSystem
pip install -r requirements.txt
python run_web_app.py
```
Then open http://localhost:5000 in your browser

### Command Line Version
```bash
python ambulance_dispatch.py
```
 ## 🚧 Future Improvements
Add real-time GPS tracking

Add live alerts via SMS or WhatsApp

Google Maps integration

Real hospital API integration

---
 ## 📊 Example Output
 📢 DISPATCH DECISION
Nearest Ambulance: A3
Hospital: Global Hospital (5 beds free)
ETA: 4.3 km
✅ Alert sent!

---

## 🛠️ Technologies Used
| Component     | Tech               |
| ------------- | ------------------ |
| Backend       | Flask (Python)     |
| ML            | KNN (Scikit-learn) |
| Data Handling | Pandas             |
| Location      | Geopy + Browser API|
| Frontend      | HTML, CSS, JS      |
| Geolocation   | Browser API        |

---

## 🚧 Future Improvements
Add real-time GPS tracking

Add live alerts via SMS or WhatsApp

Google Maps integration

Real hospital API integration

---





 
