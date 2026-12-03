import numpy as np

# --- 課題 1 ---
rad = np.deg2rad(45.0)
c, s = np.cos(rad), np.sin(rad)
M = np.array([
    [c, 0.0, s, 12.0],
    [0.0, 1.0, 0.0, -3.5],
    [-s, 0.0, c, 8.0],
    [0.0, 0.0, 0.0, 1.0],
], dtype=float)

# TODO: 課題 1


# --- 課題 2 ---
enemies = [
    np.array([5.0, 0.0, 5.0, 1.0]),
    np.array([4.0, 0.0, 3.0, 1.0]),
    np.array([5.0, 0.0, 10.0, 1.0]),
    np.array([-2.0, 0.0, 5.0, 1.0]),
    np.array([14.0, 0.0, 5.0, 1.0]),
]

# TODO: 課題 2


# --- 課題 3 ---
t = np.array([1.0, 1.0, 0.0]) / np.sqrt(2.0)
n = np.array([-1.0, 1.0, 0.0]) / np.sqrt(2.0)

# TODO: 課題 3
