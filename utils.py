import numpy as np

def translate(x, y, dx, dy):
    return x + dx, y + dy

def scale(x, y, sx, sy):
    return x * sx, y * sy

def rotate(x, y, angle_deg):
    angle = np.radians(angle_deg)
    xr = x*np.cos(angle) - y*np.sin(angle)
    yr = x*np.sin(angle) + y*np.cos(angle)
    return xr, yr

def reflect(x, y, axis='x'):
    if axis == 'x':
        return x, -y
    if axis == 'y':
        return -x, y
    return x, y