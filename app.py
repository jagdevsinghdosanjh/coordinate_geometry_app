import streamlit as st
import matplotlib.pyplot as plt
from shapes import from_coordinates, regular_polygon
from utils import translate, rotate, scale, reflect

st.title("Shape Builder App")
def main():
    st.header("App Version 1")
    st.write("This is version 1 of the Coordinate Geometry App.")

shape_type = st.selectbox("Choose Shape Type", ["User Coordinates", "Regular Polygon"])

if shape_type == "User Coordinates":
    x_vals = st.text_input("Enter X values (comma-separated)", "2,0,-2,-2,2,2")
    y_vals = st.text_input("Enter Y values (comma-separated)", "2,4,2,-2,-2,2")
    x = list(map(float, x_vals.split(",")))
    y = list(map(float, y_vals.split(",")))
    x, y = from_coordinates(x, y)

else:
    n = st.slider("Number of sides", 3, 12, 5)
    radius = st.slider("Radius", 1, 10, 3)
    x, y = regular_polygon(n, radius)

# Transformations
dx = st.slider("Shift X", -20, 20, 0)
dy = st.slider("Shift Y", -20, 20, 0)
angle = st.slider("Rotation (degrees)", 0, 360, 0)
sx = st.slider("Scale X", 1, 5, 1)
sy = st.slider("Scale Y", 1, 5, 1)
reflect_axis = st.selectbox("Reflect", ["None", "x", "y"])

# Apply transformations
x, y = translate(x, y, dx, dy)
x, y = rotate(x, y, angle)
x, y = scale(x, y, sx, sy)
if reflect_axis != "None":
    x, y = reflect(x, y, reflect_axis)

# Plot
fig, ax = plt.subplots(figsize=(7,7))
ax.plot(x, y, marker='o')
ax.set_aspect('equal')
ax.grid(True)
ax.axhline(0, color='black')
ax.axvline(0, color='black')

st.pyplot(fig)