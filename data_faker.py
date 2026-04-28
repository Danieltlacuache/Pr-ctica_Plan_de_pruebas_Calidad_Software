import pandas as pd
import numpy as np
import random


NUM_RECORDS = 2000

data = []

for i in range(NUM_RECORDS):
    record_id = i + 1
    
    status = np.random.choice(['Normal', 'Warning', 'Critical'], p=[0.7, 0.2, 0.1])
    
    if status == 'Normal': # Normal
        temp = round(random.uniform(20.0, 35.0), 1)
        hum = round(random.uniform(40.0, 60.0), 1)
        vib = round(random.uniform(10.0, 50.0), 1)
        lat = round(random.uniform(5.0, 20.0), 1)
    elif status == 'Warning': # Warning
        temp = round(random.uniform(35.1, 55.0), 1)
        hum = round(random.uniform(60.1, 80.0), 1)
        vib = round(random.uniform(50.1, 100.0), 1)
        lat = round(random.uniform(21.0, 80.0), 1)
    else: # Critical_Anomaly
        temp = round(random.uniform(55.1, 90.0), 1)
        hum = round(random.uniform(80.1, 100.0), 1)
        vib = round(random.uniform(100.1, 200.0), 1)
        lat = round(random.uniform(81.0, 300.0), 1)
        
    data.append([record_id, temp, hum, vib, lat, status])

df = pd.DataFrame(data, columns=[
    'record_id', 
    'temperature_c', 
    'humidity_pct', 
    'vibration_hz', 
    'latency_ms', 
    'system_status'
])

df.to_csv('iot_telemetry_test.csv', index=False)
print("Archivo iot_telemetry.csv generado")