from picamera2 import Picamera2
import time

# Initialize camera
picam2 = Picamera2()

# Create a RAW (DNG) configuration
config = picam2.create_still_configuration(raw={"format": "SRGGB10", "size": (4056, 3040)})
picam2.configure(config)

# Start camera
picam2.start()
time.sleep(2)   # allow auto-exposure to adjust

# Capture raw DNG file
picam2.capture_file("noir_raw.dng")
print("RAW image saved as noir_raw.dng")
