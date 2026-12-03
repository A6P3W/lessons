"""
演習04: 逆行列・視野判定・法線変換（解答コード）
"""

import numpy as np


def normalize(v: np.ndarray) -> np.ndarray:
    return v / np.linalg.norm(v)


def make_translation(tx: float, ty: float, tz: float) -> np.ndarray:
    return np.array(
        [[1.0, 0.0, 0.0, tx], [0.0, 1.0, 0.0, ty], [0.0, 0.0, 1.0, tz], [0.0, 0.0, 0.0, 1.0]],
        dtype=float,
    )


def make_scale(sx: float, sy: float, sz: float) -> np.ndarray:
    return np.array(
        [[sx, 0.0, 0.0, 0.0], [0.0, sy, 0.0, 0.0], [0.0, 0.0, sz, 0.0], [0.0, 0.0, 0.0, 1.0]],
        dtype=float,
    )


def make_rotation_y(deg: float) -> np.ndarray:
    rad = np.deg2rad(deg)
    c, s = float(np.cos(rad)), float(np.sin(rad))
    return np.array(
        [[c, 0.0, s, 0.0], [0.0, 1.0, 0.0, 0.0], [-s, 0.0, c, 0.0], [0.0, 0.0, 0.0, 1.0]],
        dtype=float,
    )


def make_rotation_z(deg: float) -> np.ndarray:
    rad = np.deg2rad(deg)
    c, s = float(np.cos(rad)), float(np.sin(rad))
    return np.array(
        [[c, -s, 0.0, 0.0], [s, c, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]],
        dtype=float,
    )


def invert_rigid_transform(M: np.ndarray) -> np.ndarray:
    R_T = M[:3, :3].T
    t = M[:3, 3]
    M_inv = np.eye(4, dtype=float)
    M_inv[:3, :3] = R_T
    M_inv[:3, 3] = -R_T @ t
    return M_inv


# 課題 1
M = make_translation(12.0, -3.5, 8.0) @ make_rotation_y(45.0)
M_inv = invert_rigid_transform(M)
print(np.round(M @ M_inv, 6))

# 課題 2
M_player = make_translation(10.0, 0.0, 5.0) @ make_rotation_y(90.0)
M_player_inv = invert_rigid_transform(M_player)
forward = np.array([0.0, 0.0, -1.0])
half_fov_cos = float(np.cos(np.deg2rad(30.0)))

for world_pos in [
    np.array([5.0, 0.0, 5.0, 1.0]),
    np.array([4.0, 0.0, 3.0, 1.0]),
    np.array([5.0, 0.0, 10.0, 1.0]),
    np.array([-2.0, 0.0, 5.0, 1.0]),
    np.array([14.0, 0.0, 5.0, 1.0]),
]:
    local_pos = (M_player_inv @ world_pos)[:3]
    dist = float(np.linalg.norm(local_pos))
    cos_val = float(np.clip(np.dot(local_pos / dist, forward), -1.0, 1.0))
    in_fov = (dist <= 10.0) and (cos_val >= half_fov_cos)
    print(np.round(local_pos, 2), in_fov)

# 課題 3
M_model = make_translation(3.0, 2.0, -1.0) @ make_rotation_z(30.0) @ make_scale(2.0, 0.5, 1.0)
M3 = M_model[:3, :3]

t = normalize(np.array([1.0, 1.0, 0.0]))
n = normalize(np.array([-1.0, 1.0, 0.0]))
t_prime = normalize(M3 @ t)

dot_wrong = float(np.dot(normalize(M3 @ n), t_prime))
dot_correct = float(np.dot(normalize(np.linalg.inv(M3).T @ n), t_prime))
det_M = float(np.linalg.det(M3))

M_mirror = make_translation(1.0, 0.0, 0.0) @ make_rotation_y(45.0) @ make_scale(-1.0, 1.0, 1.0)
det_mirror = float(np.linalg.det(M_mirror[:3, :3]))

print(f"{dot_wrong:.6f}")
print(f"{dot_correct:.6f}")
print(f"{det_M:.6f} {det_M < 0.0}")
print(f"{det_mirror:.6f} {det_mirror < 0.0}")
