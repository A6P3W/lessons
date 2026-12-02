"""
演習03: 3D座標変換・TRS・親子階層・ジンバルロック — 解答例

右手系・列ベクトル流儀（OpenGL / GLM スタイル）:
- 座標変換: v' = M @ v
- 行列合成: 右から左に適用（M = T @ R @ S は Scale -> Rotate -> Translate）
- 親子階層: M_world_child = M_world_parent @ M_local_child
"""

from __future__ import annotations

import numpy as np


# =============================================================================
# 課題1: 3D基本変換行列とTRS合成関数
# =============================================================================


def translate_3d(x: float, y: float, z: float) -> np.ndarray:
    """3D平行移動行列（4x4）を返す。"""
    return np.array(
        [
            [1.0, 0.0, 0.0, x],
            [0.0, 1.0, 0.0, y],
            [0.0, 0.0, 1.0, z],
            [0.0, 0.0, 0.0, 1.0],
        ],
        dtype=np.float64,
    )


def scale_3d(sx: float, sy: float, sz: float) -> np.ndarray:
    """3Dスケーリング行列（4x4）を返す。"""
    return np.array(
        [
            [sx, 0.0, 0.0, 0.0],
            [0.0, sy, 0.0, 0.0],
            [0.0, 0.0, sz, 0.0],
            [0.0, 0.0, 0.0, 1.0],
        ],
        dtype=np.float64,
    )


def rotate_x(deg: float) -> np.ndarray:
    """X軸まわりの3D回転行列（4x4、右手系・度数法）を返す。"""
    rad = np.deg2rad(deg)
    c, s = np.cos(rad), np.sin(rad)
    return np.array(
        [
            [1.0, 0.0, 0.0, 0.0],
            [0.0, c, -s, 0.0],
            [0.0, s, c, 0.0],
            [0.0, 0.0, 0.0, 1.0],
        ],
        dtype=np.float64,
    )


def rotate_y(deg: float) -> np.ndarray:
    """Y軸まわりの3D回転行列（4x4、右手系・度数法）を返す。"""
    rad = np.deg2rad(deg)
    c, s = np.cos(rad), np.sin(rad)
    return np.array(
        [
            [c, 0.0, s, 0.0],
            [0.0, 1.0, 0.0, 0.0],
            [-s, 0.0, c, 0.0],
            [0.0, 0.0, 0.0, 1.0],
        ],
        dtype=np.float64,
    )


def rotate_z(deg: float) -> np.ndarray:
    """Z軸まわりの3D回転行列（4x4、右手系・度数法）を返す。"""
    rad = np.deg2rad(deg)
    c, s = np.cos(rad), np.sin(rad)
    return np.array(
        [
            [c, -s, 0.0, 0.0],
            [s, c, 0.0, 0.0],
            [0.0, 0.0, 1.0, 0.0],
            [0.0, 0.0, 0.0, 1.0],
        ],
        dtype=np.float64,
    )


def trs_matrix(
    translation: tuple[float, float, float] = (0.0, 0.0, 0.0),
    euler_xyz_deg: tuple[float, float, float] = (0.0, 0.0, 0.0),
    scale: tuple[float, float, float] = (1.0, 1.0, 1.0),
) -> np.ndarray:
    """TRS変換行列 M = T @ R @ S を返す。

    回転行列 R は XYZ 適用順（R = Rz @ Ry @ Rx）で合成する。
    """
    tx, ty, tz = translation
    rx, ry, rz = euler_xyz_deg
    sx, sy, sz = scale

    T = translate_3d(tx, ty, tz)
    R = rotate_z(rz) @ rotate_y(ry) @ rotate_x(rx)
    S = scale_3d(sx, sy, sz)
    return T @ R @ S


# =============================================================================
# 課題2: ロボット腕の親子階層（シーングラフ）
# =============================================================================


def extract_world_position(world_matrix: np.ndarray) -> np.ndarray:
    """ワールド変換行列から原点 (0, 0, 0, 1) のワールド座標 (x, y, z) を取得する。"""
    origin = np.array([0.0, 0.0, 0.0, 1.0], dtype=np.float64)
    return (world_matrix @ origin)[:3]


def compute_robot_arm_pose(
    shoulder_z_deg: float,
    elbow_z_deg: float,
) -> dict[str, tuple[np.ndarray, np.ndarray]]:
    """胴体 -> 肩 -> 肘 -> 手先 の各関節の (ワールド行列, ワールド位置) を計算する。"""
    # 各ノードのローカルTRS行列
    M_local_body = trs_matrix(translation=(1.0, 2.0, 0.0))
    M_local_shoulder = trs_matrix(
        translation=(0.5, 1.0, 0.0),
        euler_xyz_deg=(0.0, 0.0, shoulder_z_deg),
    )
    M_local_elbow = trs_matrix(
        translation=(1.0, 0.0, 0.0),
        euler_xyz_deg=(0.0, 0.0, elbow_z_deg),
    )
    M_local_hand = trs_matrix(translation=(0.8, 0.0, 0.0))

    # 親から子へ順にワールド行列を伝播: M_world_child = M_world_parent @ M_local_child
    M_world_body = M_local_body
    M_world_shoulder = M_world_body @ M_local_shoulder
    M_world_elbow = M_world_shoulder @ M_local_elbow
    M_world_hand = M_world_elbow @ M_local_hand

    nodes = {
        "Body": M_world_body,
        "Shoulder": M_world_shoulder,
        "Elbow": M_world_elbow,
        "Hand": M_world_hand,
    }
    return {name: (mat, extract_world_position(mat)) for name, mat in nodes.items()}


# =============================================================================
# 課題3: オイラー角とジンバルロックの数値再現
# =============================================================================


def euler_yxz_matrix(yaw_deg: float, pitch_deg: float, roll_deg: float) -> np.ndarray:
    """Yaw(Y) -> Pitch(X) -> Roll(Z) の回転行列 R = Ry(yaw) @ Rx(pitch) @ Rz(roll) を返す。"""
    return rotate_y(yaw_deg) @ rotate_x(pitch_deg) @ rotate_z(roll_deg)


# =============================================================================
# 検証・デモ実行
# =============================================================================


def verify_task1() -> None:
    print("=== 課題1: 3D基本変換行列とTRS合成の検証 ===")

    # 1. 各軸90度回転の右手系チェック
    # X軸+90度: +Y(0,1,0) -> +Z(0,0,1)
    v_y = np.array([0.0, 1.0, 0.0, 1.0])
    assert np.allclose(rotate_x(90.0) @ v_y, [0.0, 0.0, 1.0, 1.0])

    # Y軸+90度: +Z(0,0,1) -> +X(1,0,0)
    v_z = np.array([0.0, 0.0, 1.0, 1.0])
    assert np.allclose(rotate_y(90.0) @ v_z, [1.0, 0.0, 0.0, 1.0])

    # Z軸+90度: +X(1,0,0) -> +Y(0,1,0)
    v_x = np.array([1.0, 0.0, 0.0, 1.0])
    assert np.allclose(rotate_z(90.0) @ v_x, [0.0, 1.0, 0.0, 1.0])

    # 2. TRS合成チェック:
    # 点 (1, 0, 0) を X方向に2倍スケール -> (2, 0, 0)
    # -> Z軸まわりに+90度回転 -> (0, 2, 0)
    # -> (10, 20, 30) へ平行移動 -> (10, 22, 30)
    M = trs_matrix(
        translation=(10.0, 20.0, 30.0),
        euler_xyz_deg=(0.0, 0.0, 90.0),
        scale=(2.0, 1.0, 1.0),
    )
    p = np.array([1.0, 0.0, 0.0, 1.0])
    p_world = M @ p
    print(f"入力点: {p[:3]} -> TRS変換後: {np.round(p_world[:3], 6)}")
    assert np.allclose(p_world, [10.0, 22.0, 30.0, 1.0])

    # 参考: 順序を間違えて S @ R @ T にすると結果が全く異なる
    M_wrong = scale_3d(2.0, 1.0, 1.0) @ rotate_z(90.0) @ translate_3d(10.0, 20.0, 30.0)
    p_wrong = M_wrong @ p
    print(f"誤った順序 (S @ R @ T) の結果: {np.round(p_wrong[:3], 6)}")
    assert not np.allclose(p_world, p_wrong)
    print("-> 課題1 OK!\n")


def verify_task2() -> None:
    print("=== 課題2: ロボット腕の親子階層（シーングラフ）の検証 ===")

    # パターンA: 初期姿勢 (肩=0度, 肘=0度) — 右方向 (+X) にまっすぐ伸ばす
    pose_a = compute_robot_arm_pose(shoulder_z_deg=0.0, elbow_z_deg=0.0)
    print("[パターンA] 肩=0度, 肘=0度（初期姿勢）")
    for name, (_, pos) in pose_a.items():
        print(f"  {name:8s}: {np.round(pos, 6)}")
    assert np.allclose(pose_a["Body"][1], [1.0, 2.0, 0.0])
    assert np.allclose(pose_a["Shoulder"][1], [1.5, 3.0, 0.0])
    assert np.allclose(pose_a["Elbow"][1], [2.5, 3.0, 0.0])
    assert np.allclose(pose_a["Hand"][1], [3.3, 3.0, 0.0])

    # パターンB: 肩を+90度回転 (肩=90度, 肘=0度) — 腕全体が真上 (+Y) を向く
    pose_b = compute_robot_arm_pose(shoulder_z_deg=90.0, elbow_z_deg=0.0)
    print("[パターンB] 肩=+90度, 肘=0度（肩から上へ振り上げ）")
    for name, (_, pos) in pose_b.items():
        print(f"  {name:8s}: {np.round(pos, 6)}")
    assert np.allclose(pose_b["Body"][1], [1.0, 2.0, 0.0])
    assert np.allclose(pose_b["Shoulder"][1], [1.5, 3.0, 0.0])
    assert np.allclose(pose_b["Elbow"][1], [1.5, 4.0, 0.0])
    assert np.allclose(pose_b["Hand"][1], [1.5, 4.8, 0.0])

    # パターンC: 肩を+90度、肘を-90度回転 — 上腕は真上、前腕は右 (+X) を向く
    pose_c = compute_robot_arm_pose(shoulder_z_deg=90.0, elbow_z_deg=-90.0)
    print("[パターンC] 肩=+90度, 肘=-90度（肘を曲げて前腕を右へ）")
    for name, (_, pos) in pose_c.items():
        print(f"  {name:8s}: {np.round(pos, 6)}")
    assert np.allclose(pose_c["Elbow"][1], [1.5, 4.0, 0.0])
    assert np.allclose(pose_c["Hand"][1], [2.3, 4.0, 0.0])
    print("-> 課題2 OK!\n")


def verify_task3() -> None:
    print("=== 課題3: ジンバルロックの数値再現（R = Ry @ Rx @ Rz） ===")

    # Pitch = 90度 のとき、R は (yaw - roll) のみに依存する
    R_case1 = euler_yxz_matrix(yaw_deg=30.0, pitch_deg=90.0, roll_deg=0.0)
    R_case2 = euler_yxz_matrix(yaw_deg=0.0, pitch_deg=90.0, roll_deg=-30.0)
    R_case3 = euler_yxz_matrix(yaw_deg=45.0, pitch_deg=90.0, roll_deg=15.0)

    print("R(yaw=30, pitch=90, roll=0) の上3x3:")
    print(np.round(R_case1[:3, :3], 6))
    print("R(yaw=0, pitch=90, roll=-30) の上3x3:")
    print(np.round(R_case2[:3, :3], 6))

    assert np.allclose(R_case1, R_case2)
    assert np.allclose(R_case1, R_case3)
    print("-> Pitch=90度では (30, 90, 0), (0, 90, -30), (45, 90, 15) がすべて完全一致!")

    # 比較: Pitch = 30度（通常の姿勢）では Yaw と Roll は独立した軸として機能する
    R_normal1 = euler_yxz_matrix(yaw_deg=30.0, pitch_deg=30.0, roll_deg=0.0)
    R_normal2 = euler_yxz_matrix(yaw_deg=0.0, pitch_deg=30.0, roll_deg=-30.0)
    assert not np.allclose(R_normal1, R_normal2)
    print("-> 一方、Pitch=30度では (30, 30, 0) と (0, 30, -30) は異なる回転行列になる。")
    print("-> 課題3 OK!\n")


if __name__ == "__main__":
    verify_task1()
    verify_task2()
    verify_task3()
    print("すべての検証に合格しました!")
