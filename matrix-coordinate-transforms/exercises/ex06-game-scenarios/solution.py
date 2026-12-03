"""
演習06: 実戦ゲームシナリオ総合演習（解答コード）
"""

import numpy as np


def look_at(eye: np.ndarray, target: np.ndarray, up: np.ndarray) -> np.ndarray:
    f = (target - eye) / np.linalg.norm(target - eye)
    r = np.cross(f, up)
    r = r / np.linalg.norm(r)
    u = np.cross(r, f)

    V = np.eye(4, dtype=float)
    V[0, :3] = r
    V[1, :3] = u
    V[2, :3] = -f
    V[0, 3] = -float(np.dot(r, eye))
    V[1, 3] = -float(np.dot(u, eye))
    V[2, 3] = float(np.dot(f, eye))
    return V


def perspective(fov_y_deg: float, aspect: float, near: float, far: float) -> np.ndarray:
    f = 1.0 / np.tan(np.deg2rad(fov_y_deg) / 2.0)
    P = np.zeros((4, 4), dtype=float)
    P[0, 0] = f / aspect
    P[1, 1] = f
    P[2, 2] = -(far + near) / (far - near)
    P[2, 3] = -(2.0 * far * near) / (far - near)
    P[3, 2] = -1.0
    return P


def is_inside_frustum(clip: np.ndarray) -> bool:
    x, y, z, w = clip
    return (w > 0.0) and (-w <= x <= w) and (-w <= y <= w) and (-w <= z <= w)


def clip_to_screen(clip: np.ndarray, width: int, height: int) -> tuple[float, float]:
    ndc = clip[:3] / clip[3]
    return float((ndc[0] + 1.0) * 0.5 * width), float((1.0 - ndc[1]) * 0.5 * height)


# 課題 1
R0 = np.array([[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]])
R1 = np.array([[-1.0, 0.0, 0.0], [0.0, -1.0, 0.0], [0.0, 0.0, 1.0]])
R_mid = 0.5 * R0 + 0.5 * R1
v = np.array([1.0, 0.0, 0.0])
print(f"{np.linalg.det(R_mid):.6f}")
print(f"{np.linalg.norm(R_mid @ v):.6f}")

# 課題 2
M_bind_0 = np.eye(4)
M_bind_1 = np.array([[1.0, 0.0, 0.0, 2.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]])
M_pose_0 = np.eye(4)
M_pose_1 = np.array([[0.0, -1.0, 0.0, 2.0], [1.0, 0.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]])
v_elbow = np.array([2.4, 0.2, 0.0, 1.0])

S0 = M_pose_0 @ np.linalg.inv(M_bind_0)
S1 = M_pose_1 @ np.linalg.inv(M_bind_1)
v0 = S0 @ v_elbow
v1 = S1 @ v_elbow
print(np.round(v0[:3], 6))
print(np.round(v1[:3], 6))
print(np.round((0.5 * v0 + 0.5 * v1)[:3], 6))

# 課題 3
width, height = 1920, 1080
V = look_at(np.array([0.0, 2.0, 10.0]), np.array([0.0, 2.0, 0.0]), np.array([0.0, 1.0, 0.0]))
P = perspective(60.0, width / height, 0.5, 100.0)
VP = P @ V

for pos in [
    np.array([2.0, 3.0, 0.0, 1.0]),
    np.array([-15.0, 2.0, 0.0, 1.0]),
    np.array([0.0, 2.0, 15.0, 1.0]),
]:
    clip = VP @ pos
    if is_inside_frustum(clip):
        sx, sy = clip_to_screen(clip, width, height)
        print(f"True {sx:.2f} {sy:.2f}")
    else:
        print("False")
