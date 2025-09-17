#include <SoftwareSerial.h>
#include <TinyGPS++.h>
#include <SPI.h>
#include <SD.h>

// Serial interfaces
SoftwareSerial gpsSerial(8, 9);      // GPS: RX, TX
SoftwareSerial tfSerial(10, 11);     // TFmini-S: RX, TX

TinyGPSPlus gps;
File logfile;

void setup() {
  Serial.begin(9600);
  gpsSerial.begin(9600);      // GPS default baud
  tfSerial.begin(115200);     // TFmini-S default baud

  // SD card setup
  if (!SD.begin(4)) {
    Serial.println("SD initialization failed!");
    while (1);
  }
  Serial.println("SD card initialized.");

  // Create log file
  logfile = SD.open("log.csv", FILE_WRITE);
  if (logfile) {
    logfile.println("Latitude,Longitude,Height(m)");
    logfile.flush();
    Serial.println("Logging started.");
  } else {
    Serial.println("Could not open log file.");
    while (1);
  }
}

void loop() {
  static unsigned int distance = 0;

  // Read LiDAR frame (9 bytes)
  if (tfSerial.available() >= 9) {
    uint8_t buffer[9];
    tfSerial.readBytes(buffer, 9);
    if (buffer[0] == 0x59 && buffer[1] == 0x59) {
      distance = buffer[2] + buffer[3] * 256;  // in cm
    }
  }

  // Decode GPS
  while (gpsSerial.available() > 0) {
    gps.encode(gpsSerial.read());
  }

  // Log only when GPS has a fix and distance is valid
  if (gps.location.isUpdated() && gps.location.isValid() && distance > 0) {
    float lat = gps.location.lat();
    float lon = gps.location.lng();
    float height = distance / 100.0;  // cm to m

    // Print to serial monitor
    Serial.print(lat, 6);
    Serial.print(", ");
    Serial.print(lon, 6);
    Serial.print(", ");
    Serial.println(height, 2);

    // Write to SD card
    logfile.print(lat, 6);
    logfile.print(",");
    logfile.print(lon, 6);
    logfile.print(",");
    logfile.println(height, 2);
    logfile.flush();  // Ensure data is saved
  }

  delay(200);  // Adjust logging rate
}