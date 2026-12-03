"""
演習05: MVPパイプラインとカメラ投影の実装（解答コード）

実行:
    python ./exercises/ex05-mvp-pipeline/solution.py
"""

import numpy as np


# 全課題で共通のカメラ・画面設定
WIDTH, HEIGHT = 1280, 720
FOV_Y_DEG = 60.0
NEAR, FAR = 0.1, 100.0
EYE = np.array([0.0, 2.0, 5.0])
TARGET = np.array([0.0, 0.0, 0.0])
UP = np.array([0.0, 1.0, 0.0])


def task1():
    print("=== 課題 1: LookAt 行列と透視投影行列 ===")

    f = (TARGET - EYE) / np.linalg.norm(TARGET - EYE)
    r = np.cross(f, UP)
    r = r / np.linalg.norm(r)
    u = np.cross(r, f)

    V = np.eye(4)
    V[0, :3] = r
    V[1, :3] = u
    V[2, :3] = -f
    V[0, 3] = -np.dot(r, EYE)
    V[1, 3] = -np.dot(u, EYE)
    V[2, 3] = np.dot(f, EYE)
    print("eye    のビュー座標:", np.round((V @ np.array([*EYE, 1.0]))[:3], 4) + 0.0)
    print("target のビュー座標:", np.round((V @ np.array([*TARGET, 1.0]))[:3], 4) + 0.0)

    aspect = WIDTH / HEIGHT
    f_scale = 1.0 / np.tan(np.deg2rad(FOV_Y_DEG) / 2.0)
    P = np.zeros((4, 4))
    P[0, 0] = f_scale / aspect
    P[1, 1] = f_scale
    P[2, 2] = -(FAR + NEAR) / (FAR - NEAR)
    P[2, 3] = -(2.0 * FAR * NEAR) / (FAR - NEAR)
    P[3, 2] = -1.0

    p_near_clip = P @ np.array([0.0, 0.0, -NEAR, 1.0])
    p_far_clip = P @ np.array([0.0, 0.0, -FAR, 1.0])
    print("Near 面中央の NDC:  ", np.round(p_near_clip[:3] / p_near_clip[3], 4) + 0.0)
    print("Far  面中央の NDC:  ", np.round(p_far_clip[:3] / p_far_clip[3], 4) + 0.0)

    return V, P


def task2(V, P):
    print("=== 課題 2: MVP パイプライン & World-to-Screen ===")

    front_left = np.array([-1.0, 1.0, 1.0])
    front_right = np.array([1.0, 1.0, 1.0])
    back_left = np.array([-1.0, 1.0, -1.0])
    back_right = np.array([1.0, 1.0, -1.0])

    MVP = P @ V @ np.eye(4)

    points = [TARGET, front_left, front_right, back_left, back_right]
    screen_pts = []
    for pt in points:
        p_clip = MVP @ np.array([*pt, 1.0])
        ndc = p_clip[:3] / p_clip[3]
        sx = (ndc[0] + 1.0) * 0.5 * WIDTH
        sy = (1.0 - ndc[1]) * 0.5 * HEIGHT
        screen_pts.append((sx, sy))

    sx_c, sy_c = screen_pts[0]
    fl, fr, bl, br = screen_pts[1:]
    print(f"注視点のスクリーン座標: ({sx_c:.2f}, {sy_c:.2f})")
    print(f"手前の面の上辺幅 (px):  {fr[0] - fl[0]:.2f}")
    print(f"奥の面の上辺幅   (px):  {br[0] - bl[0]:.2f}")


def task3(V, P):
    print("=== 課題 3: Screen-to-World レイ（逆投影） ===")

    center_px = (640.0, 360.0)
    click_px = (960.0, 180.0)

    inv_vp = np.linalg.inv(P @ V)

    rays = []
    for sx, sy in (center_px, click_px):
        x_ndc = (2.0 * sx / WIDTH) - 1.0
        y_ndc = 1.0 - (2.0 * sy / HEIGHT)

        p_near_h = inv_vp @ np.array([x_ndc, y_ndc, -1.0, 1.0])
        p_far_h = inv_vp @ np.array([x_ndc, y_ndc, 1.0, 1.0])
        p_near = p_near_h[:3] / p_near_h[3]
        p_far = p_far_h[:3] / p_far_h[3]

        ray_origin = p_near
        ray_dir = (p_far - p_near) / np.linalg.norm(p_far - p_near)
        rays.append((ray_origin, ray_dir))

    _, center_dir = rays[0]
    cam_forward = (TARGET - EYE) / np.linalg.norm(TARGET - EYE)
    print("画面中央レイの方向:", np.round(center_dir, 6) + 0.0)
    print("カメラの視線方向:  ", np.round(cam_forward, 6) + 0.0)

    click_origin, click_dir = rays[1]
    p_on_ray = click_origin + 5.0 * click_dir
    p_clip = (P @ V) @ np.array([*p_on_ray, 1.0])
    ndc = p_clip[:3] / p_clip[3]
    reproj_sx = (ndc[0] + 1.0) * 0.5 * WIDTH
    reproj_sy = (1.0 - ndc[1]) * 0.5 * HEIGHT
    print(f"レイ上の点を再投影: ({reproj_sx:.2f}, {reproj_sy:.2f})")


if __name__ == "__main__":
    V, P = task1()
    print()
    for task in (task2, task3):
        task(V, P)
        print()
