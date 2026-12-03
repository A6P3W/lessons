"""
演習05: MVPパイプラインとカメラ投影の実装（解答コード）
"""

import numpy as np


def normalize(v: np.ndarray) -> np.ndarray:
    return v / np.linalg.norm(v)


def look_at(eye: np.ndarray, target: np.ndarray, up: np.ndarray) -> np.ndarray:
    f = normalize(target - eye)
    r = normalize(np.cross(f, up))
    u = np.cross(r, f)

    view = np.eye(4, dtype=float)
    view[0, :3] = r
    view[1, :3] = u
    view[2, :3] = -f
    view[0, 3] = -float(np.dot(r, eye))
    view[1, 3] = -float(np.dot(u, eye))
    view[2, 3] = float(np.dot(f, eye))
    return view


def perspective(fov_y_deg: float, aspect: float, near: float, far: float) -> np.ndarray:
    f_scale = 1.0 / np.tan(np.deg2rad(fov_y_deg) / 2.0)
    proj = np.zeros((4, 4), dtype=float)
    proj[0, 0] = f_scale / aspect
    proj[1, 1] = f_scale
    proj[2, 2] = -(far + near) / (far - near)
    proj[2, 3] = -(2.0 * far * near) / (far - near)
    proj[3, 2] = -1.0
    return proj


def project_point(point_local: np.ndarray, mvp: np.ndarray, width: int, height: int) -> tuple[float, float]:
    p_clip = mvp @ np.array([*point_local, 1.0], dtype=float)
    ndc = p_clip[:3] / p_clip[3]
    return float((ndc[0] + 1.0) * 0.5 * width), float((1.0 - ndc[1]) * 0.5 * height)


def screen_to_world_ray(
    sx: float, sy: float, width: int, height: int, view: np.ndarray, proj: np.ndarray
) -> tuple[np.ndarray, np.ndarray]:
    x_ndc = (2.0 * sx / width) - 1.0
    y_ndc = 1.0 - (2.0 * sy / height)

    inv_vp = np.linalg.inv(proj @ view)
    p_near_h = inv_vp @ np.array([x_ndc, y_ndc, -1.0, 1.0], dtype=float)
    p_far_h = inv_vp @ np.array([x_ndc, y_ndc, 1.0, 1.0], dtype=float)

    p_near = p_near_h[:3] / p_near_h[3]
    p_far = p_far_h[:3] / p_far_h[3]
    return p_near, normalize(p_far - p_near)


# 課題 1
width, height = 1280, 720
near, far = 0.1, 100.0
eye = np.array([0.0, 2.0, 5.0])
target = np.array([0.0, 0.0, 0.0])
up = np.array([0.0, 1.0, 0.0])

V = look_at(eye, target, up)
P = perspective(60.0, width / height, near, far)

print(np.round((V @ np.array([*eye, 1.0]))[:3], 4))
print(np.round((V @ np.array([*target, 1.0]))[:3], 4))
p_near_clip = P @ np.array([0.0, 0.0, -near, 1.0])
p_far_clip = P @ np.array([0.0, 0.0, -far, 1.0])
print(np.round(p_near_clip[:3] / p_near_clip[3], 4))
print(np.round(p_far_clip[:3] / p_far_clip[3], 4))

# 課題 2
MVP = P @ V @ np.eye(4, dtype=float)
sx_c, sy_c = project_point(target, MVP, width, height)
print(f"{sx_c:.2f} {sy_c:.2f}")

fl = project_point(np.array([-1.0, 1.0, 1.0]), MVP, width, height)
fr = project_point(np.array([1.0, 1.0, 1.0]), MVP, width, height)
bl = project_point(np.array([-1.0, 1.0, -1.0]), MVP, width, height)
br = project_point(np.array([1.0, 1.0, -1.0]), MVP, width, height)
print(f"{fr[0] - fl[0]:.2f}")
print(f"{br[0] - bl[0]:.2f}")

# 課題 3
_, ray_dir = screen_to_world_ray(640.0, 360.0, width, height, V, P)
print(np.round(ray_dir, 6))
print(np.round(normalize(target - eye), 6))

r_orig, r_dir = screen_to_world_ray(960.0, 180.0, width, height, V, P)
reproj_sx, reproj_sy = project_point(r_orig + 5.0 * r_dir, MVP, width, height)
print(f"{reproj_sx:.2f} {reproj_sy:.2f}")
