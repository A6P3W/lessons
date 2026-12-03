"""
演習06: 実戦ゲームシナリオ総合演習（解答コード）

実行:
    python ./exercises/ex06-game-scenarios/solution.py
"""

import numpy as np


def task1():
    print("=== 課題 1: 行列の線形補間（Lerp）が破綻する実験 ===")
    R0 = np.array([[ 1.0,  0.0, 0.0], [0.0,  1.0, 0.0], [0.0, 0.0, 1.0]])
    R1 = np.array([[-1.0,  0.0, 0.0], [0.0, -1.0, 0.0], [0.0, 0.0, 1.0]])
    t = 0.5
    v = np.array([1.0, 0.0, 0.0])

    R_mid = (1.0 - t) * R0 + t * R1
    det_mid = np.linalg.det(R_mid)
    length_after = np.linalg.norm(R_mid @ v)

    print(f"det(R_mid):       {det_mid:.6f}")
    print(f"||R_mid @ v||:    {length_after:.6f}")


def task2():
    print("=== 課題 2: 2ボーンによる Linear Blend Skinning（LBS） ===")
    M_bind_0 = np.eye(4)
    M_bind_1 = np.array([
        [1.0, 0.0, 0.0, 2.0],
        [0.0, 1.0, 0.0, 0.0],
        [0.0, 0.0, 1.0, 0.0],
        [0.0, 0.0, 0.0, 1.0],
    ])
    M_pose_0 = np.eye(4)
    M_pose_1 = np.array([
        [0.0, -1.0, 0.0, 2.0],
        [1.0,  0.0, 0.0, 0.0],
        [0.0,  0.0, 1.0, 0.0],
        [0.0,  0.0, 0.0, 1.0],
    ])
    v_elbow = np.array([2.4, 0.2, 0.0, 1.0])
    w0, w1 = 0.5, 0.5

    S0 = M_pose_0 @ np.linalg.inv(M_bind_0)
    S1 = M_pose_1 @ np.linalg.inv(M_bind_1)
    v0 = S0 @ v_elbow
    v1 = S1 @ v_elbow
    v_skinned = w0 * v0 + w1 * v1

    print("Bone 0 のみ追従:", np.round(v0[:3], 6) + 0.0)
    print("Bone 1 のみ追従:", np.round(v1[:3], 6) + 0.0)
    print("LBS ブレンド:   ", np.round(v_skinned[:3], 6) + 0.0)


def task3():
    print("=== 課題 3: 頭上HPバーの画面投影＋視錐台内外判定 ===")
    width, height = 1920, 1080
    fov_y_deg = 60.0
    near, far = 0.5, 100.0
    eye = np.array([0.0, 2.0, 10.0])
    target = np.array([0.0, 2.0, 0.0])
    up = np.array([0.0, 1.0, 0.0])

    # カメラの View 行列 V と透視投影行列 P（用意済み）
    f = (target - eye) / np.linalg.norm(target - eye)
    r = np.cross(f, up)
    r = r / np.linalg.norm(r)
    u = np.cross(r, f)
    V = np.eye(4)
    V[0, :3], V[1, :3], V[2, :3] = r, u, -f
    V[0, 3], V[1, 3], V[2, 3] = -np.dot(r, eye), -np.dot(u, eye), np.dot(f, eye)

    f_scale = 1.0 / np.tan(np.deg2rad(fov_y_deg) / 2.0)
    P = np.zeros((4, 4))
    P[0, 0] = f_scale / (width / height)
    P[1, 1] = f_scale
    P[2, 2] = -(far + near) / (far - near)
    P[2, 3] = -(2.0 * far * near) / (far - near)
    P[3, 2] = -1.0

    enemies = [
        ("敵1 (正面)      ", np.array([  2.0, 3.0,  0.0, 1.0])),
        ("敵2 (画面外左)  ", np.array([-15.0, 2.0,  0.0, 1.0])),
        ("敵3 (カメラ後方)", np.array([  0.0, 2.0, 15.0, 1.0])),
    ]

    VP = P @ V

    for label, pos in enemies:
        clip = VP @ pos
        x, y, z, w = clip
        inside = bool((w > 0.0) and (-w <= x <= w) and (-w <= y <= w) and (-w <= z <= w))

        if inside:
            ndc = clip[:3] / clip[3]
            sx = (ndc[0] + 1.0) * 0.5 * width
            sy = (1.0 - ndc[1]) * 0.5 * height
            print(f"{label}: 視錐台内={inside} | スクリーン=({sx:.2f}, {sy:.2f})")
        else:
            print(f"{label}: 視錐台内={inside}")


if __name__ == "__main__":
    for task in (task1, task2, task3):
        task()
        print()
