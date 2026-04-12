import requests
import random
import time

url = "http://localhost:1880/temperature"
while True:
    data = {"temperature": random.randint(20, 35)}
    response = requests.post(url, json=data)
    print("Sent tempearture data:", data, "Response:", response.status_code)
    time.sleep(2)
