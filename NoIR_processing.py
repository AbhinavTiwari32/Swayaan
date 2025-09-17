import rawpy
import numpy as np
import matplotlib.pyplot as plt

# Open the RAW DNG file
raw = rawpy.imread("noir_raw.dng")
rgb = raw.postprocess(no_auto_bright=True, output_bps=16)

# Convert to float (normalize 0–1)
rgb = rgb.astype(np.float32) / 65535.0

# Extract channels
red = rgb[:, :, 0]   # Red channel
nir = rgb[:, :, 2]   # Blue channel (used as NIR in NoIR cameras)

# Compute NDVI: (NIR - Red) / (NIR + Red)
ndvi = (nir - red) / (nir + red + 1e-6)  # add small value to avoid divide by zero

# Clip values between -1 and 1
ndvi = np.clip(ndvi, -1, 1)

# Display results
plt.figure(figsize=(12, 5))

# Original image
plt.subplot(1, 2, 1)
plt.imshow(rgb)
plt.title("NoIR RAW Image")
plt.axis("off")

# NDVI heatmap
plt.subplot(1, 2, 2)
plt.imshow(ndvi, cmap='RdYlGn')
plt.colorbar(label="NDVI")
plt.title("NDVI Map")
plt.axis("off")

plt.show()
