"""
演習03: 3D座標変換・TRS・親子階層・ジンバルロック（解答コード）
"""

import numpy as np


def translate_3d(x: float, y: float, z: float) -> np.ndarray:
    return np.array(
        [[1.0, 0.0, 0.0, x], [0.0, 1.0, 0.0, y], [0.0, 0.0, 1.0, z], [0.0, 0.0, 0.0, 1.0]],
        dtype=float,
    )


def scale_3d(sx: float, sy: float, sz: float) -> np.ndarray:
    return np.array(
        [[sx, 0.0, 0.0, 0.0], [0.0, sy, 0.0, 0.0], [0.0, 0.0, sz, 0.0], [0.0, 0.0, 0.0, 1.0]],
        dtype=float,
    )


def rotate_x(deg: float) -> np.ndarray:
    rad = np.deg2rad(deg)
    c, s = float(np.cos(rad)), float(np.sin(rad))
    return np.array(
        [[1.0, 0.0, 0.0, 0.0], [0.0, c, -s, 0.0], [0.0, s, c, 0.0], [0.0, 0.0, 0.0, 1.0]],
        dtype=float,
    )


def rotate_y(deg: float) -> np.ndarray:
    rad = np.deg2rad(deg)
    c, s = float(np.cos(rad)), float(np.sin(rad))
    return np.array(
        [[c, 0.0, s, 0.0], [0.0, 1.0, 0.0, 0.0], [-s, 0.0, c, 0.0], [0.0, 0.0, 0.0, 1.0]],
        dtype=float,
    )


def rotate_z(deg: float) -> np.ndarray:
    rad = np.deg2rad(deg)
    c, s = float(np.cos(rad)), float(np.sin(rad))
    return np.array(
        [[c, -s, 0.0, 0.0], [s, c, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]],
        dtype=float,
    )


def trs_matrix(
    translation: tuple[float, float, float] = (0.0, 0.0, 0.0),
    euler_xyz_deg: tuple[float, float, float] = (0.0, 0.0, 0.0),
    scale: tuple[float, float, float] = (1.0, 1.0, 1.0),
) -> np.ndarray:
    tx, ty, tz = translation
    rx, ry, rz = euler_xyz_deg
    sx, sy, sz = scale
    return translate_3d(tx, ty, tz) @ (rotate_z(rz) @ rotate_y(ry) @ rotate_x(rx)) @ scale_3d(sx, sy, sz)


# 課題 1
print(np.round((rotate_x(90.0) @ np.array([0.0, 1.0, 0.0, 1.0]))[:3], 6))
print(np.round((rotate_y(90.0) @ np.array([0.0, 0.0, 1.0, 1.0]))[:3], 6))
print(np.round((rotate_z(90.0) @ np.array([1.0, 0.0, 0.0, 1.0]))[:3], 6))
M_trs = trs_matrix(translation=(10.0, 20.0, 30.0), euler_xyz_deg=(0.0, 0.0, 90.0), scale=(2.0, 1.0, 1.0))
print(np.round((M_trs @ np.array([1.0, 0.0, 0.0, 1.0]))[:3], 6))

# 課題 2
origin = np.array([0.0, 0.0, 0.0, 1.0])
for shoulder_z, elbow_z in [(0.0, 0.0), (90.0, 0.0), (90.0, -90.0)]:
    M_body = trs_matrix(translation=(1.0, 2.0, 0.0))
    M_shoulder = M_body @ trs_matrix(translation=(0.5, 1.0, 0.0), euler_xyz_deg=(0.0, 0.0, shoulder_z))
    M_elbow = M_shoulder @ trs_matrix(translation=(1.0, 0.0, 0.0), euler_xyz_deg=(0.0, 0.0, elbow_z))
    M_hand = M_elbow @ trs_matrix(translation=(0.8, 0.0, 0.0))
    for mat in (M_body, M_shoulder, M_elbow, M_hand):
        print(np.round((mat @ origin)[:3], 6))

# 課題 3
for yaw, pitch, roll in [(30.0, 90.0, 0.0), (0.0, 90.0, -30.0)]:
    R_yxz = rotate_y(yaw) @ rotate_x(pitch) @ rotate_z(roll)
    print(np.round(R_yxz[:3, :3], 6))
