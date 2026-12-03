"""
演習03: 3D座標変換・TRS・親子階層・ジンバルロック（解答コード）

実行:
    python ./exercises/ex03-3d-trs-hierarchy/solution.py
"""

import numpy as np


def task1():
    print("=== 課題 1: 3D基本変換行列と TRS 合成 ===")
    v_x = np.array([1.0, 0.0, 0.0, 1.0])
    v_y = np.array([0.0, 1.0, 0.0, 1.0])
    v_z = np.array([0.0, 0.0, 1.0, 1.0])
    p = np.array([1.0, 0.0, 0.0, 1.0])

    rad = np.deg2rad(90.0)
    c, s = np.cos(rad), np.sin(rad)

    Rx90 = np.array([
        [1.0, 0.0, 0.0, 0.0],
        [0.0,   c,  -s, 0.0],
        [0.0,   s,   c, 0.0],
        [0.0, 0.0, 0.0, 1.0],
    ])
    print("Rx(90°) @ +Y:", np.round((Rx90 @ v_y)[:3], 6) + 0.0)

    Ry90 = np.array([
        [  c, 0.0,   s, 0.0],
        [0.0, 1.0, 0.0, 0.0],
        [ -s, 0.0,   c, 0.0],
        [0.0, 0.0, 0.0, 1.0],
    ])
    print("Ry(90°) @ +Z:", np.round((Ry90 @ v_z)[:3], 6) + 0.0)

    Rz90 = np.array([
        [  c,  -s, 0.0, 0.0],
        [  s,   c, 0.0, 0.0],
        [0.0, 0.0, 1.0, 0.0],
        [0.0, 0.0, 0.0, 1.0],
    ])
    print("Rz(90°) @ +X:", np.round((Rz90 @ v_x)[:3], 6) + 0.0)

    T = np.array([
        [1.0, 0.0, 0.0, 10.0],
        [0.0, 1.0, 0.0, 20.0],
        [0.0, 0.0, 1.0, 30.0],
        [0.0, 0.0, 0.0,  1.0],
    ])
    S = np.array([
        [2.0, 0.0, 0.0, 0.0],
        [0.0, 1.0, 0.0, 0.0],
        [0.0, 0.0, 1.0, 0.0],
        [0.0, 0.0, 0.0, 1.0],
    ])
    M_trs = T @ Rz90 @ S
    print("TRS @ [1, 0, 0]:", np.round((M_trs @ p)[:3], 6) + 0.0)


def task2():
    print("=== 課題 2: ロボット腕の親子階層（シーングラフ） ===")
    origin = np.array([0.0, 0.0, 0.0, 1.0])
    angle_patterns = [(0.0, 0.0), (90.0, 0.0), (90.0, -90.0)]

    for shoulder_z, elbow_z in angle_patterns:
        print(f"--- パターン: shoulder={shoulder_z:g}°, elbow={elbow_z:g}° ---")

        M_body = np.array([
            [1.0, 0.0, 0.0, 1.0],
            [0.0, 1.0, 0.0, 2.0],
            [0.0, 0.0, 1.0, 0.0],
            [0.0, 0.0, 0.0, 1.0],
        ])

        rad_s = np.deg2rad(shoulder_z)
        cs, ss = np.cos(rad_s), np.sin(rad_s)
        M_shoulder_local = np.array([
            [ cs, -ss, 0.0, 0.5],
            [ ss,  cs, 0.0, 1.0],
            [0.0, 0.0, 1.0, 0.0],
            [0.0, 0.0, 0.0, 1.0],
        ])
        M_shoulder = M_body @ M_shoulder_local

        rad_e = np.deg2rad(elbow_z)
        ce, se = np.cos(rad_e), np.sin(rad_e)
        M_elbow_local = np.array([
            [ ce, -se, 0.0, 1.0],
            [ se,  ce, 0.0, 0.0],
            [0.0, 0.0, 1.0, 0.0],
            [0.0, 0.0, 0.0, 1.0],
        ])
        M_elbow = M_shoulder @ M_elbow_local

        M_hand_local = np.array([
            [1.0, 0.0, 0.0, 0.8],
            [0.0, 1.0, 0.0, 0.0],
            [0.0, 0.0, 1.0, 0.0],
            [0.0, 0.0, 0.0, 1.0],
        ])
        M_hand = M_elbow @ M_hand_local

        print("  Body:    ", np.round((M_body @ origin)[:3], 6) + 0.0)
        print("  Shoulder:", np.round((M_shoulder @ origin)[:3], 6) + 0.0)
        print("  Elbow:   ", np.round((M_elbow @ origin)[:3], 6) + 0.0)
        print("  Hand:    ", np.round((M_hand @ origin)[:3], 6) + 0.0)


def task3():
    print("=== 課題 3: ジンバルロックの数値再現 ===")
    cases = [(30.0, 90.0, 0.0), (0.0, 90.0, -30.0)]  # (yaw, pitch, roll)

    for yaw, pitch, roll in cases:
        print(f"--- yaw={yaw:g}°, pitch={pitch:g}°, roll={roll:g}° ---")

        ry, rx, rz = np.deg2rad([yaw, pitch, roll])
        cy, sy = np.cos(ry), np.sin(ry)
        cx, sx = np.cos(rx), np.sin(rx)
        cz, sz = np.cos(rz), np.sin(rz)

        Ry = np.array([
            [ cy, 0.0,  sy, 0.0],
            [0.0, 1.0, 0.0, 0.0],
            [-sy, 0.0,  cy, 0.0],
            [0.0, 0.0, 0.0, 1.0],
        ])
        Rx = np.array([
            [1.0, 0.0, 0.0, 0.0],
            [0.0,  cx, -sx, 0.0],
            [0.0,  sx,  cx, 0.0],
            [0.0, 0.0, 0.0, 1.0],
        ])
        Rz = np.array([
            [ cz, -sz, 0.0, 0.0],
            [ sz,  cz, 0.0, 0.0],
            [0.0, 0.0, 1.0, 0.0],
            [0.0, 0.0, 0.0, 1.0],
        ])
        R_yxz = Ry @ Rx @ Rz

        print(np.round(R_yxz[:3, :3], 6) + 0.0)


if __name__ == "__main__":
    for task in (task1, task2, task3):
        task()
        print()
