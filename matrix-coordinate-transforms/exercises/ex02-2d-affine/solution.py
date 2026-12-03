"""
演習02: 2D同次座標・ピボット回転・親子階層（解答コード）
"""

import numpy as np


def translate_2d(tx: float, ty: float) -> np.ndarray:
    return np.array([[1.0, 0.0, tx], [0.0, 1.0, ty], [0.0, 0.0, 1.0]], dtype=float)


def rotate_2d(deg: float) -> np.ndarray:
    rad = np.deg2rad(deg)
    c, s = float(np.cos(rad)), float(np.sin(rad))
    return np.array([[c, -s, 0.0], [s, c, 0.0], [0.0, 0.0, 1.0]], dtype=float)


def scale_2d(sx: float, sy: float) -> np.ndarray:
    return np.array([[sx, 0.0, 0.0], [0.0, sy, 0.0], [0.0, 0.0, 1.0]], dtype=float)


def rotate_around_pivot(pivot: tuple[float, float], deg: float) -> np.ndarray:
    px, py = pivot
    return translate_2d(px, py) @ rotate_2d(deg) @ translate_2d(-px, -py)


# 課題 1
print(np.round((translate_2d(10.0, 5.0) @ rotate_2d(90.0)) @ np.array([2.0, 0.0, 1.0]), 6))
print(np.round(scale_2d(3.0, 2.0) @ np.array([2.0, 3.0, 1.0]), 6))

# 課題 2
m_pivot = rotate_around_pivot((5.0, 3.0), 90.0)
for v in [
    np.array([3.0, 2.0, 1.0]),
    np.array([7.0, 2.0, 1.0]),
    np.array([7.0, 4.0, 1.0]),
    np.array([3.0, 4.0, 1.0]),
    np.array([5.0, 3.0, 1.0]),
]:
    print(np.round((m_pivot @ v)[:2], 6))

# 課題 3
m_player = translate_2d(10.0, 5.0) @ rotate_2d(90.0)
m_sword_local = translate_2d(2.0, 0.0) @ rotate_2d(0.0)
m_sword_world = m_player @ m_sword_local

print(np.round(m_sword_world @ np.array([3.0, 0.0, 1.0]), 6))
print(np.round(m_sword_world @ np.array([1.0, 0.0, 0.0]), 6))
print(np.round(m_sword_world @ np.array([1.0, 0.0, 1.0]), 6))
