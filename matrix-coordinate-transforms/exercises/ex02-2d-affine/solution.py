"""
演習02: 2D同次座標・ピボット回転・親子階層（解答コード）

実行:
    python ./exercises/ex02-2d-affine/solution.py
"""

import numpy as np


def task1():
    print("=== 課題 1: 2Dアフィン変換の基本3行列（3x3） ===")
    p1 = np.array([2.0, 0.0, 1.0])
    p2 = np.array([2.0, 3.0, 1.0])

    T = np.array([
        [1.0, 0.0, 10.0],
        [0.0, 1.0,  5.0],
        [0.0, 0.0,  1.0],
    ])
    rad = np.deg2rad(90.0)
    R = np.array([
        [np.cos(rad), -np.sin(rad), 0.0],
        [np.sin(rad),  np.cos(rad), 0.0],
        [0.0,          0.0,         1.0],
    ])
    p1_after = (T @ R) @ p1
    print("回転 -> 平行移動 (p1):", np.round(p1_after, 6))

    S = np.array([
        [3.0, 0.0, 0.0],
        [0.0, 2.0, 0.0],
        [0.0, 0.0, 1.0],
    ])
    p2_after = S @ p2
    print("拡大縮小 (p2):        ", np.round(p2_after, 6))


def task2():
    print("=== 課題 2: ピボット回転 ===")
    px, py = 5.0, 3.0
    deg = 90.0
    rect_vertices = [
        np.array([3.0, 2.0, 1.0]),
        np.array([7.0, 2.0, 1.0]),
        np.array([7.0, 4.0, 1.0]),
        np.array([3.0, 4.0, 1.0]),
    ]
    pivot_point = np.array([px, py, 1.0])

    T_to_origin = np.array([
        [1.0, 0.0, -px],
        [0.0, 1.0, -py],
        [0.0, 0.0, 1.0],
    ])
    rad = np.deg2rad(deg)
    R = np.array([
        [np.cos(rad), -np.sin(rad), 0.0],
        [np.sin(rad),  np.cos(rad), 0.0],
        [0.0,          0.0,         1.0],
    ])
    T_back = np.array([
        [1.0, 0.0, px],
        [0.0, 1.0, py],
        [0.0, 0.0, 1.0],
    ])
    M_pivot = T_back @ R @ T_to_origin

    for i, v in enumerate(rect_vertices, start=1):
        print(f"頂点{i} {v[:2]} ->", np.round((M_pivot @ v)[:2], 6))
    print(f"ピボット {pivot_point[:2]} ->", np.round((M_pivot @ pivot_point)[:2], 6))


def task3():
    print("=== 課題 3: 2D親子階層と w = 1 vs w = 0 ===")
    sword_tip_local = np.array([3.0, 0.0, 1.0])  # 点 (w=1)
    sword_dir_local = np.array([1.0, 0.0, 0.0])  # 方向 (w=0)
    wrong_dir_local = np.array([1.0, 0.0, 1.0])  # 誤って w=1 にした例

    T_player = np.array([
        [1.0, 0.0, 10.0],
        [0.0, 1.0,  5.0],
        [0.0, 0.0,  1.0],
    ])
    rad = np.deg2rad(90.0)
    R_player = np.array([
        [np.cos(rad), -np.sin(rad), 0.0],
        [np.sin(rad),  np.cos(rad), 0.0],
        [0.0,          0.0,         1.0],
    ])
    M_player = T_player @ R_player

    M_sword_local = np.array([
        [1.0, 0.0, 2.0],
        [0.0, 1.0, 0.0],
        [0.0, 0.0, 1.0],
    ])
    M_sword_world = M_player @ M_sword_local

    print("剣先 (点 w=1):      ", np.round(M_sword_world @ sword_tip_local, 6))
    print("剣の向き (方向 w=0):", np.round(M_sword_world @ sword_dir_local, 6))
    print("誤った向き (w=1):   ", np.round(M_sword_world @ wrong_dir_local, 6))


if __name__ == "__main__":
    for task in (task1, task2, task3):
        task()
        print()
