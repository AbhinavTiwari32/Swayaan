import rawpy
import numpy as np
import matplotlib.pyplot as plt

# Load RAW image from normal RGB Pi camera
raw = rawpy.imread("rgb_raw.dng")
rgb = raw.postprocess(no_auto_bright=True, output_bps=16)

# Normalize to 0–1 range
rgb = rgb.astype(np.float32) / 65535.0

# Extract channels
red   = rgb[:, :, 0]
green = rgb[:, :, 1]
blue  = rgb[:, :, 2]

# Compute vegetation indices using only RGB channels
# 1. Excess Green Index (ExG) = 2*G - R - B
exg = 2 * green - red - blue

# 2. Visible Atmospherically Resistant Index (VARI)
# VARI = (G - R) / (G + R - B)
vari = (green - red) / (green + red - blue + 1e-6)

# Normalize for display (0–1)
exg_norm = (exg - exg.min()) / (exg.max() - exg.min())
vari_norm = (vari - vari.min()) / (vari.max() - vari.min())

# Show results
plt.figure(figsize=(15, 5))

plt.subplot(1, 3, 1)
plt.imshow(rgb)
plt.title("Original RGB Image")
plt.axis("off")

plt.subplot(1, 3, 2)
plt.imshow(exg_norm, cmap="Greens")
plt.title("Excess Green Index (ExG)")
plt.axis("off")

plt.subplot(1, 3, 3)
plt.imshow(vari_norm, cmap="RdYlGn")
plt.title("VARI (Proxy Vegetation Index)")
plt.axis("off")

plt.show()
