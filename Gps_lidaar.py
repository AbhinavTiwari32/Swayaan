import pandas as pd
import numpy as np
import plotly.graph_objects as go
from scipy.interpolate import griddata
df = pd.read_csv("D:\Importants\Python Workspace\Agasthya\\newagastya\sample_lidar_drone_data.csv")
lat = df["Latitude"].values
lon = df["Longitude"].values
elevation = df["Height"].values
grid_lon = np.linspace(min(lon), max(lon), 300)
grid_lat = np.linspace(min(lat), max(lat), 300)
grid_x, grid_y = np.meshgrid(grid_lon, grid_lat)
grid_z = griddata((lon, lat), elevation, (grid_x, grid_y), method='cubic')
flat_lat = grid_y.flatten()
flat_lon = grid_x.flatten()
flat_z = grid_z.flatten()
hover_text = [
f"Latitude: {lat:.5f}<br>Longitude: {lon:.5f}<br>Elevation: {z:.2f} m"
for lat, lon, z in zip(flat_lat, flat_lon, flat_z)
]
hover_text_grid = np.reshape(hover_text, grid_z.shape)
fig = go.Figure(data=go.Heatmap(
z=grid_z,
x=grid_lon,
y=grid_lat,
colorscale='Jet',
colorbar=dict(title='Elevation (meters)'),
text=hover_text_grid,
hoverinfo='text'
))
fig.update_layout(
title='2D Interpolated Ground Elevation Map',
xaxis_title='Longitude',
yaxis_title='Latitude',
width=700,
height=650,
template = 'plotly_dark'
)
fig.show()