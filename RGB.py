from picamera2 import Picamera2
import time

# Initialize camera
picam2 = Picamera2()

# Configure camera for preview and still capture
preview_config = picam2.create_preview_configuration()
capture_config = picam2.create_still_configuration(raw={"format": "DNG"})

picam2.configure(preview_config)

# Start camera
picam2.start()
time.sleep(2)  # warm-up time

# Capture normal JPEG (quick preview)
picam2.capture_file("image_rgb.jpg")
print("Saved preview image: image_rgb.jpg")

# Switch to RAW capture
picam2.configure(capture_config)
picam2.start()
time.sleep(2)

# Save RAW DNG file
picam2.capture_file("image_rgb.dng")
print("Saved RAW image: image_rgb.dng")

picam2.stop()
