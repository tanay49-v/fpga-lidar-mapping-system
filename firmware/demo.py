import socket

ESP32_IP = "10.49.196.229"  # Replace with actual IP
PORT = 8080

s = socket.socket()
s.connect((ESP32_IP, PORT))
print("Connected to ESP32")

try:
    while True:
        data = s.recv(1024)
        if not data:
            print("Connection lost or no data.")
            break
        print(data.decode().strip())
except KeyboardInterrupt:
    print("Stopped by user")
finally:
    s.close()