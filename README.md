# 📡 IoT Telemetry Monitoring System (Enhanced Simulation)

## 📌 Overview

This project simulates a real-world IoT telemetry system for a telecom site using Python and visualizes real-time data using Node-RED.

It extends a basic temperature monitoring system into a multi-parameter monitoring solution with realistic sensor behavior.

---

## ⚙️ How It Works

* A Python script simulates multiple sensors:
  - Temperature
  - Humidity
  - Battery Voltage
  - Differential Pressure
* Sensor values change smoothly over time to mimic real-world behavior
* Each data packet includes:
  - Timestamp
  - Site ID
* Data is sent via HTTP to a Node-RED server
* Node-RED processes the data and displays:
  - Real-time gauges
  - Historical trend charts

---

## 🧱 Architecture

Python (Sensor Simulation) → HTTP → Node-RED → Dashboard

---

## 🛠️ Technologies Used

* Python
* Node-RED
* HTTP
* JSON

---

## ▶️ How to Run

### 1. Start Node-RED

node-red

### 2. Import Node-RED flow

Import the file `flows.json` into Node-RED

### 3. Run Python script

python3 rms_telecom_simulation.py

### 4. Open Dashboard

http://localhost:1880/ui

---

## 📊 Features

* Multi-sensor simulation
* Smooth (realistic) sensor behavior
* Time-series visualization (trend charts)
* Gauge-based monitoring
* Timestamped telemetry data
* Device identification (`siteid`)
* Structured JSON payload

---

## 📸 Output

![Dashboard](dashboard.png)

## 🚀 Learnings
* Transitioned from random data generation to behavior-based simulation
* Built a multi-parameter IoT monitoring system
* Understood real-time vs historical data visualization
* Learned importance of timestamps and device identity in IoT systems
* Improved system thinking (data → processing → visualization)
