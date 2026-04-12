# 🌡️ IoT Temperature Monitoring System

## 📌 Overview

This project simulates an IoT temperature sensor using Python and visualizes real-time data using Node-RED.

## ⚙️ How It Works

* A Python script generates random temperature data every 2 seconds
* The data is sent via HTTP to a Node-RED server
* Node-RED processes the data and displays it on a dashboard gauge

## 🧱 Architecture

Python (Sensor Simulation) → HTTP → Node-RED → Dashboard

## 🛠️ Technologies Used

* Python
* Node-RED
* HTTP
* JSON

## ▶️ How to Run

### 1. Start Node-RED

node-red

### 2. Import Node-RED flow

Import the file `node_red_flow.json` into Node-RED

### 3. Run Python script

python3 sensor_simulation.py

### 4. Open Dashboard

http://localhost:1880/ui

## 📸 Output

![Dashboard](dashboard.png)

## 🚀 Learnings

* Built an end-to-end IoT data pipeline
* Understood HTTP communication between systems
* Learned how to process and visualize real-time data
