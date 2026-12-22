import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

from shapes import from_coordinates, regular_polygon
from utils import translate, rotate, scale, reflect

# ---------------------------------------------------
# Sidebar – Input Controls
# ---------------------------------------------------
st.sidebar.title("Coordinate Geometry Controls - Version 2")

shape_type = st.sidebar.selectbox(
    "Select Shape Input Type",
    ["User Coordinates", "Regular Polygon"]
)

# -----------------------------
# User Coordinates Section
# -----------------------------
if shape_type == "User Coordinates":
    st.sidebar.subheader("Enter Coordinates")

    x_values = st.sidebar.text_input("X Coordinates (comma-separated)", "0, 2, 4")
    y_values = st.sidebar.text_input("Y Coordinates (comma-separated)", "0, 3, 0")

    try:
        x = np.array([float(i.strip()) for i in x_values.split(",")])
        y = np.array([float(i.strip()) for i in y_values.split(",")])
    except:
        st.sidebar.error("Invalid coordinate format. Use comma-separated numbers.")
        x, y = np.array([]), np.array([])

    if len(x) == len(y) and len(x) > 0:
        x, y = from_coordinates(x, y)

# -----------------------------
# Regular Polygon Section
# -----------------------------
else:
    st.sidebar.subheader("Regular Polygon Settings")

    n_sides = st.sidebar.slider("Number of Sides", 3, 12, 5)
    radius = st.sidebar.slider("Radius", 1.0, 10.0, 4.0)

    # FIXED: regular_polygon now returns n+1 points (closed shape)
    x, y = regular_polygon(n_sides, radius)

# ---------------------------------------------------
# Sidebar – Transformations
# ---------------------------------------------------
st.sidebar.subheader("Transformations")

dx = st.sidebar.slider("Translate X", -10.0, 10.0, 0.0)
dy = st.sidebar.slider("Translate Y", -10.0, 10.0, 0.0)

angle = st.sidebar.slider("Rotate (degrees)", -180, 180, 0)

sx = st.sidebar.slider("Scale X", 0.1, 5.0, 1.0)
sy = st.sidebar.slider("Scale Y", 0.1, 5.0, 1.0)

reflect_axis = st.sidebar.selectbox("Reflect Axis", ["None", "X-axis", "Y-axis"])

# ---------------------------------------------------
# Apply Transformations
# ---------------------------------------------------
x, y = translate(x, y, dx, dy)
x, y = rotate(x, y, angle)
x, y = scale(x, y, sx, sy)

if reflect_axis == "X-axis":
    x, y = reflect(x, y, "x")
elif reflect_axis == "Y-axis":
    x, y = reflect(x, y, "y")

# ---------------------------------------------------
# Main Screen – Plot Section
# ---------------------------------------------------
st.title("Coordinate Geometry Plot")

fig, ax = plt.subplots(figsize=(6, 6))
ax.plot(x, y, marker='o')
ax.set_aspect('equal', adjustable='box')
ax.grid(True)
ax.axhline(0, color='black', linewidth=0.5)
ax.axvline(0, color='black', linewidth=0.5)

st.pyplot(fig)