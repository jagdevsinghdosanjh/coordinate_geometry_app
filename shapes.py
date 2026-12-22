import numpy as np

def from_coordinates(x_list, y_list):
    """Create a polygon from user-provided coordinate lists."""
    return np.array(x_list), np.array(y_list)

def regular_polygon(n, radius):
    angles = np.linspace(0, 2*np.pi, n, endpoint=False)
    x = radius * np.cos(angles)
    y = radius * np.sin(angles)

    # Close the polygon by repeating the first point
    x = np.append(x, x[0])
    y = np.append(y, y[0])

    return x, y

# def regular_polygon(n_sides, radius=1, center=(0, 0)):
#     """Generate a regular polygon with n sides."""
#     angles = np.linspace(0, 2*np.pi, n_sides + 1)[:-1]
#     x = radius * np.cos(angles) + center[0]
#     y = radius * np.sin(angles) + center[1]
#     return x, y