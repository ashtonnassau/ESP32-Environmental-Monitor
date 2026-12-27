import os
import csv
import serial
from datetime import datetime
port = serial.Serial("COM3", 115200)
needs_header = not os.path.exists("log.csv") or os.path.getsize("log.csv") == 0
with open("log.csv", "a", newline = "") as f:
    writer = csv.writer(f)
    if needs_header:
        writer.writerow(["time", "temperature_C", "humidity_pct", "pressure_hPa"])
    while True:
        try:
            stats_byte = port.readline()
            stats_string = stats_byte.decode()
            stats_string_clean = stats_string.strip()
            stats_list_string = stats_string_clean.split(",")
            stats_list = stats_list_string.copy()
            if len(stats_list) != 3:
                continue
            for i in range(len(stats_list)):
                    stats_list[i] = float(stats_list[i])
        except ValueError:
            continue
        timestamp = datetime.now().isoformat(timespec="seconds")
        writer.writerow([timestamp] + stats_list)
        f.flush()
        print(stats_list)
        print(timestamp)