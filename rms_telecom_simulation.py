import requests
import random
import datetime
import time

url = "http://localhost:1880/RMS_Telecom"

temperature = 30.0
humidity = 70
battery_voltage = 48.0
differential_pressure = 1.0

while True:
    temperature += (random.uniform(-0.2, 0.2))
    humidity += random.randint(-1, 1)
    battery_voltage += random.uniform(-0.1, 0.1)
    differential_pressure += random.uniform(-0.05, 0.05) 
    data = {
        "siteid": "site_001",
        "timestamp": datetime.datetime.now().isoformat(),
        "temperature": round(temperature, 2),
        "humidity": humidity,
        "battery_voltage": round(battery_voltage, 2),
        "differential_pressure": round(differential_pressure, 2)
        }
    response = requests.post(url, json=data)
    print("Sent site data:", data, "Response:", response.status_code)
    time.sleep(2)
