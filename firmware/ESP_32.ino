#include <ESP32Servo.h>
#include <WiFi.h>

const char* ssid = "Tanay";             // Replace with your Wi-Fi name
const char* password = "Tanay2005";   // Replace with your Wi-Fi password

// Servo setup
Servo Pan;
Servo Tilt;
int servo_pan_pin = 18;
int servo_tilt_pin = 19;

// TFmini UART setup
HardwareSerial tfmini(2);
const int TF_RX = 16;  // TFmini TX → ESP32 RX
const int TF_TX = 17;  // TFmini RX → ESP32 TX

void setup() {
  Serial.begin(115200);

  // Connect to Wi-Fi
  WiFi.begin(ssid, password);
  Serial.print("Connecting to Wi-Fi");
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }

  Serial.println("\nConnected to Wi-Fi!");
  Serial.print("ESP32 IP Address: ");
  Serial.println(WiFi.localIP());  // 🎯 THIS is the IP you want

  // (Optional) Initialize TFmini for future use
  tfmini.begin(115200, SERIAL_8N1, TF_RX, TF_TX);

  // (Optional) Initialize servos
  Pan.setPeriodHertz(50);
  Tilt.setPeriodHertz(50);
  Pan.attach(servo_pan_pin, 500, 2400);
  Tilt.attach(servo_tilt_pin, 500, 2400);
  Pan.write(90);
  Tilt.write(90);
}

void loop() {
  // Nothing to do here — IP address is printed once during setup
}