import serial
import math
import time
import csv

# ---------- Step 1: Set up serial connection ----------
ser = serial.Serial('COM7', 9600, timeout=1)  # Change 'COM3' as per your system
time.sleep(2)  # Wait for connection to initialize

# ---------- Step 2: Spherical to Cartesian conversion ----------
def spherical_to_cartesian(distance, pan_deg, tilt_deg):
    tilt_rad = math.radians(tilt_deg)
    pan_rad = math.radians(pan_deg)


    x = distance * math.cos(tilt_rad) * math.cos(pan_rad)
    y = distance * math.cos(tilt_rad) * math.sin(pan_rad)
    z = distance * math.sin(tilt_rad)

    return x, y, z

# ---------- Step 3: Read and process 10 data points ----------
points = []

print("Reading 20 points from Arduino...")

while len(points) < 20:
    line = ser.readline().decode('utf-8').strip()
    if line.startswith("distance:"):
        try:
            # Parse the line
            parts = line.split(',')
            dist = int(parts[0].split(':')[1].strip())
            pan = int(parts[1].split(':')[1].strip())
            tilt = int(parts[2].split(':')[1].strip())

            # Convert to (x, y, z)
            tilt = 45  # force it for testing
            x, y, z = map(int, spherical_to_cartesian(dist, pan, tilt))
            points.append((x, y, z))

            print(f"Point {len(points)}: X={x}, Y={y}, Z={z}")

        except Exception as e:
            print("Error parsing line:", line, "|", e)

# ---------- Step 4: Save points to CSV ----------
with open("coordinates.csv", "w", newline='') as f:
    writer = csv.writer(f)
    writer.writerow(["X", "Y", "Z"])
    writer.writerows(points)

print("\nAll 20 points saved to 'coordinates.csv'")