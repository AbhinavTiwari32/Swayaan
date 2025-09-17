import numpy as np
import matplotlib.pyplot as plt
import time

rows, cols = 24, 32
num_frames = 10

# Function to generate a single frame with a warm object at (x, y)
def generate_frame(x_pos, y_pos):
    frame = 25 + 2 * np.random.randn(rows, cols)  # ambient
    # Warm object: 3x3 square
    frame[y_pos:y_pos+3, x_pos:x_pos+3] += 10
    return frame

# Display frames as a "live" heatmap
plt.ion()
fig, ax = plt.subplots()
heatmap = ax.imshow(generate_frame(0, 0), cmap='inferno', interpolation='nearest')
plt.colorbar(heatmap, ax=ax, label='Temperature (°C)')

for i in range(num_frames):
    x = i * 2  # move horizontally
    y = 10     # fixed vertical position
    frame = generate_frame(x, y)
    heatmap.set_data(frame)
    ax.set_title(f'Frame {i+1}')
    plt.pause(0.5)  # pause to simulate live feed

plt.ioff()
plt.show()
