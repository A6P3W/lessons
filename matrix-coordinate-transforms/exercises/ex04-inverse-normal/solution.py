"""
演習04: 逆行列・視野判定・法線変換（解答コード）

実行:
    python ./exercises/ex04-inverse-normal/solution.py
"""

import numpy as np


def task1():
    print("=== 課題 1: 剛体変換の高速逆行列 ===")
    # 剛体変換行列 M = T(12, -3.5, 8) @ Ry(45°)
    rad = np.deg2rad(45.0)
    c, s = np.cos(rad), np.sin(rad)
    M = np.array([
        [  c, 0.0,   s, 12.0],
        [0.0, 1.0, 0.0, -3.5],
        [ -s, 0.0,   c,  8.0],
        [0.0, 0.0, 0.0,  1.0],
    ])

    R_T = M[:3, :3].T
    t = M[:3, 3]
    M_inv = np.eye(4)
    M_inv[:3, :3] = R_T
    M_inv[:3, 3] = -R_T @ t

    print("M @ M_inv（単位行列になればOK）:")
    print(np.round(M @ M_inv, 6) + 0.0)


def task2():
    print("=== 課題 2: ローカル空間への逆変換で前方視野判定 ===")
    # プレイヤー: 位置 (10, 0, 5), Y軸回転 +90°（前方 -Z がワールド -X を向く）
    rad = np.deg2rad(90.0)
    c, s = np.cos(rad), np.sin(rad)
    M_player = np.array([
        [  c, 0.0,   s, 10.0],
        [0.0, 1.0, 0.0,  0.0],
        [ -s, 0.0,   c,  5.0],
        [0.0, 0.0, 0.0,  1.0],
    ])

    forward = np.array([0.0, 0.0, -1.0])          # ローカル前方 (-Z)
    max_dist = 10.0                               # 視野距離
    half_fov_cos = np.cos(np.deg2rad(30.0))       # 左右30度（視野角60度）

    enemies = [
        ("敵1", np.array([ 5.0, 0.0,  5.0, 1.0])),
        ("敵2", np.array([ 4.0, 0.0,  3.0, 1.0])),
        ("敵3", np.array([ 5.0, 0.0, 10.0, 1.0])),
        ("敵4", np.array([-2.0, 0.0,  5.0, 1.0])),
        ("敵5", np.array([14.0, 0.0,  5.0, 1.0])),
    ]

    R_T = M_player[:3, :3].T
    t = M_player[:3, 3]
    M_player_inv = np.eye(4)
    M_player_inv[:3, :3] = R_T
    M_player_inv[:3, 3] = -R_T @ t

    for name, world_pos in enemies:
        local_pos = (M_player_inv @ world_pos)[:3]
        dist = np.linalg.norm(local_pos)
        cos_val = np.dot(local_pos / dist, forward)
        in_fov = bool((dist <= max_dist) and (cos_val >= half_fov_cos))
        print(f"{name}: ローカル {np.round(local_pos, 2) + 0.0} | 視界内: {in_fov}")


def task3():
    print("=== 課題 3: 非一様スケールの法線変換 & 行列式チェック ===")
    # モデル行列 M_model = T(3, 2, -1) @ Rz(30°) @ S(2.0, 0.5, 1.0)
    rad30 = np.deg2rad(30.0)
    c30, s30 = np.cos(rad30), np.sin(rad30)
    M_model = (
        np.array([[1.0, 0.0, 0.0, 3.0], [0.0, 1.0, 0.0, 2.0], [0.0, 0.0, 1.0, -1.0], [0.0, 0.0, 0.0, 1.0]])
        @ np.array([[c30, -s30, 0.0, 0.0], [s30, c30, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]])
        @ np.array([[2.0, 0.0, 0.0, 0.0], [0.0, 0.5, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]])
    )

    # ミラー反転行列 M_mirror = T(1, 0, 0) @ Ry(45°) @ S(-1.0, 1.0, 1.0)
    rad45 = np.deg2rad(45.0)
    c45, s45 = np.cos(rad45), np.sin(rad45)
    M_mirror = (
        np.array([[1.0, 0.0, 0.0, 1.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]])
        @ np.array([[c45, 0.0, s45, 0.0], [0.0, 1.0, 0.0, 0.0], [-s45, 0.0, c45, 0.0], [0.0, 0.0, 0.0, 1.0]])
        @ np.array([[-1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]])
    )

    t = np.array([1.0, 1.0, 0.0]) / np.sqrt(2.0)   # 接線ベクトル
    n = np.array([-1.0, 1.0, 0.0]) / np.sqrt(2.0)  # 法線ベクトル

    M3 = M_model[:3, :3]

    t_prime = M3 @ t
    t_prime = t_prime / np.linalg.norm(t_prime)

    n_wrong = M3 @ n
    n_wrong = n_wrong / np.linalg.norm(n_wrong)

    n_correct = np.linalg.inv(M3).T @ n
    n_correct = n_correct / np.linalg.norm(n_correct)

    print(f"誤った法線と接線の内積: {np.dot(n_wrong, t_prime):.6f}")
    print(f"正しい法線と接線の内積: {np.dot(n_correct, t_prime):.6f}")

    det_M = np.linalg.det(M3)
    det_mirror = np.linalg.det(M_mirror[:3, :3])
    print(f"det(M_model):  {det_M:.6f} | 裏返り: {det_M < 0.0}")
    print(f"det(M_mirror): {det_mirror:.6f} | 裏返り: {det_mirror < 0.0}")


if __name__ == "__main__":
    for task in (task1, task2, task3):
        task()
        print()
