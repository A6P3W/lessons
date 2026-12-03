"""
演習01: 2D線形変換と非可換性の検証（解答コード）
"""

import numpy as np


def matrix_from_basis(i_hat: np.ndarray, j_hat: np.ndarray) -> np.ndarray:
    return np.column_stack([i_hat, j_hat]).astype(float)


def scale_2d(sx: float, sy: float) -> np.ndarray:
    return np.array([[sx, 0.0], [0.0, sy]], dtype=float)


def rotate_2d(deg: float) -> np.ndarray:
    rad = np.deg2rad(deg)
    c, s = float(np.cos(rad)), float(np.sin(rad))
    return np.array([[c, -s], [s, c]], dtype=float)


# 課題 1
i_hat = np.array([2.0, 1.0], dtype=float)
j_hat = np.array([-1.0, 3.0], dtype=float)
v1 = np.array([3.0, 2.0], dtype=float)
M = matrix_from_basis(i_hat, j_hat)
print(M)
print(np.round(M @ v1, 6))

# 課題 2
S_test = scale_2d(2.0, 3.0)
R90 = rotate_2d(90.0)
R45 = rotate_2d(45.0)
print(np.round(S_test @ np.array([1.0, 2.0]), 6))
print(np.round(R90 @ np.array([1.0, 0.0]), 6))
print(np.round(R90 @ np.array([0.0, 1.0]), 6))
print(np.round(R45 @ np.array([1.0, 0.0]), 6))

# 課題 3
v3 = np.array([2.0, 0.0], dtype=float)
S = scale_2d(2.0, 1.0)
R = rotate_2d(90.0)
print(np.round((R @ S) @ v3, 6))
print(np.round((S @ R) @ v3, 6))
