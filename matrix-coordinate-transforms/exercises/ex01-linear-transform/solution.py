"""
演習01: 2D線形変換と非可換性の検証（解答コード）

実行:
    python ./exercises/ex01-linear-transform/solution.py
"""

import numpy as np


def task1():
    print("=== 課題 1: 基底ベクトルから変換行列を組み立てる ===")
    i_hat = np.array([2.0, 1.0])
    j_hat = np.array([-1.0, 3.0])
    v1 = np.array([3.0, 2.0])

    M = np.column_stack([i_hat, j_hat])
    print("変換行列 M:")
    print(np.round(M, 6))

    v1_after = M @ v1
    print("変換後 M @ v1:", np.round(v1_after, 6))


def task2():
    print("=== 課題 2: 2D拡大縮小行列と2D回転行列 ===")
    v_scale = np.array([1.0, 2.0])
    v_i = np.array([1.0, 0.0])
    v_j = np.array([0.0, 1.0])

    S = np.array([[2.0, 0.0], [0.0, 3.0]])
    print("拡大 S(2, 3) @ [1, 2]:    ", np.round(S @ v_scale, 6))

    rad90 = np.deg2rad(90.0)
    R90 = np.array([
        [np.cos(rad90), -np.sin(rad90)],
        [np.sin(rad90),  np.cos(rad90)],
    ])
    print("90度回転 R(90°) @ [1, 0]: ", np.round(R90 @ v_i, 6))
    print("90度回転 R(90°) @ [0, 1]: ", np.round(R90 @ v_j, 6))

    rad45 = np.deg2rad(45.0)
    R45 = np.array([
        [np.cos(rad45), -np.sin(rad45)],
        [np.sin(rad45),  np.cos(rad45)],
    ])
    print("45度回転 R(45°) @ [1, 0]: ", np.round(R45 @ v_i, 6))


def task3():
    print("=== 課題 3: 行列積の非可換性の検証 ===")
    v3 = np.array([2.0, 0.0])

    S = np.array([[2.0, 0.0], [0.0, 1.0]])
    rad90 = np.deg2rad(90.0)
    R = np.array([
        [np.cos(rad90), -np.sin(rad90)],
        [np.sin(rad90),  np.cos(rad90)],
    ])

    scale_then_rotate = (R @ S) @ v3
    print("拡大 -> 回転:", np.round(scale_then_rotate, 6))

    rotate_then_scale = (S @ R) @ v3
    print("回転 -> 拡大:", np.round(rotate_then_scale, 6))


if __name__ == "__main__":
    for task in (task1, task2, task3):
        task()
        print()
