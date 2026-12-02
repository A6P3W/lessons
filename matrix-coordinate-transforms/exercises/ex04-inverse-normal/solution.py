"""演習 04: 逆行列・視野判定・法線変換 解答コード

右手系・列ベクトル流儀（OpenGL / GLM スタイル）
- 変換: v' = M @ v
- 合成: 右から左 (M = T @ R @ S)
- ローカル空間の標準方向: 右 = +X, 上 = +Y, 前方 = -Z
"""

import numpy as np


# =============================================================================
# 共通ヘルパー関数
# =============================================================================

def normalize(v: np.ndarray) -> np.ndarray:
    """ベクトルを単位ベクトルに正規化する。"""
    norm = np.linalg.norm(v)
    if np.isclose(norm, 0.0):
        raise ValueError("ゼロベクトルは正規化できません。")
    return v / norm


def make_translation(tx: float, ty: float, tz: float) -> np.ndarray:
    """4x4 平行移動行列を作成する。"""
    return np.array([
        [1.0, 0.0, 0.0, tx],
        [0.0, 1.0, 0.0, ty],
        [0.0, 0.0, 1.0, tz],
        [0.0, 0.0, 0.0, 1.0],
    ], dtype=np.float64)


def make_scale(sx: float, sy: float, sz: float) -> np.ndarray:
    """4x4 スケール行列を作成する。"""
    return np.array([
        [sx,  0.0, 0.0, 0.0],
        [0.0, sy,  0.0, 0.0],
        [0.0, 0.0, sz,  0.0],
        [0.0, 0.0, 0.0, 1.0],
    ], dtype=np.float64)


def make_rotation_x(deg: float) -> np.ndarray:
    """X軸周りの 4x4 回転行列を作成する（右手系）。"""
    rad = np.deg2rad(deg)
    c, s = np.cos(rad), np.sin(rad)
    return np.array([
        [1.0, 0.0, 0.0, 0.0],
        [0.0,  c,  -s,  0.0],
        [0.0,  s,   c,  0.0],
        [0.0, 0.0, 0.0, 1.0],
    ], dtype=np.float64)


def make_rotation_y(deg: float) -> np.ndarray:
    """Y軸周りの 4x4 回転行列を作成する（右手系）。"""
    rad = np.deg2rad(deg)
    c, s = np.cos(rad), np.sin(rad)
    return np.array([
        [ c,  0.0,  s,  0.0],
        [0.0, 1.0, 0.0, 0.0],
        [-s,  0.0,  c,  0.0],
        [0.0, 0.0, 0.0, 1.0],
    ], dtype=np.float64)


def make_rotation_z(deg: float) -> np.ndarray:
    """Z軸周りの 4x4 回転行列を作成する（右手系）。"""
    rad = np.deg2rad(deg)
    c, s = np.cos(rad), np.sin(rad)
    return np.array([
        [ c,  -s,  0.0, 0.0],
        [ s,   c,  0.0, 0.0],
        [0.0, 0.0, 1.0, 0.0],
        [0.0, 0.0, 0.0, 1.0],
    ], dtype=np.float64)


# =============================================================================
# 課題 1: 剛体変換の高速逆行列
# =============================================================================

def invert_rigid_transform(M: np.ndarray) -> np.ndarray:
    """回転と平行移動のみの 4x4 剛体変換行列の逆行列を高速に計算する。

    M = [[R, t], [0, 1]] に対して、R が直交行列 (R⁻¹ = Rᵀ) であることを利用し、
    M⁻¹ = [[Rᵀ, -Rᵀ @ t], [0, 1]] を返す。
    """
    R = M[:3, :3]
    t = M[:3, 3]
    R_T = R.T

    M_inv = np.eye(4, dtype=np.float64)
    M_inv[:3, :3] = R_T
    M_inv[:3, 3] = -R_T @ t
    return M_inv


def run_task1() -> None:
    print("=== 課題 1: 剛体変換の高速逆行列 ===")
    T = make_translation(12.0, -3.5, 8.0)
    R = make_rotation_y(45.0) @ make_rotation_x(30.0) @ make_rotation_z(-20.0)
    M = T @ R

    M_inv_fast = invert_rigid_transform(M)
    M_inv_ref = np.linalg.inv(M)

    print("高速逆行列 invert_rigid_transform(M):")
    print(np.round(M_inv_fast, 6))
    print("np.linalg.inv(M) との最大誤差:", np.max(np.abs(M_inv_fast - M_inv_ref)))

    assert np.allclose(M_inv_fast, M_inv_ref), "np.linalg.inv の結果と一致しません"
    assert np.allclose(M @ M_inv_fast, np.eye(4)), "M @ M_inv が単位行列になりません"
    assert np.allclose(M_inv_fast @ M, np.eye(4)), "M_inv @ M が単位行列になりません"
    print("-> 課題 1 検証 OK!\n")


# =============================================================================
# 課題 2: ローカル空間への逆変換で前方視野判定
# =============================================================================

def is_in_fov(
    enemy_world_pos: np.ndarray,
    M_player_inv: np.ndarray,
    fov_deg: float = 60.0,
    max_distance: float = 10.0,
) -> tuple[bool, np.ndarray, float, float]:
    """敵のワールド座標をプレイヤーのローカル空間へ逆変換し、視野内かを判定する。

    Returns:
        (in_fov, local_pos_3d, distance, angle_deg)
    """
    p_world_h = np.array([enemy_world_pos[0], enemy_world_pos[1], enemy_world_pos[2], 1.0], dtype=np.float64)
    p_local_h = M_player_inv @ p_world_h
    p_local = p_local_h[:3]

    distance = float(np.linalg.norm(p_local))
    if np.isclose(distance, 0.0):
        return False, p_local, 0.0, 0.0

    # ローカル空間での前方ベクトルは -Z
    forward = np.array([0.0, 0.0, -1.0], dtype=np.float64)
    dir_local = p_local / distance
    cos_angle = float(np.clip(np.dot(dir_local, forward), -1.0, 1.0))
    angle_deg = float(np.rad2deg(np.arccos(cos_angle)))

    half_fov_cos = float(np.cos(np.deg2rad(fov_deg * 0.5)))
    in_fov = (distance <= max_distance) and (cos_angle >= half_fov_cos)
    return in_fov, p_local, distance, angle_deg


def run_task2() -> None:
    print("=== 課題 2: ローカル空間への逆変換で前方視野判定 ===")
    # プレイヤー: 位置 (10, 0, 5), Yaw = +90度（前方 -Z はワールド -X を向く）
    M_player = make_translation(10.0, 0.0, 5.0) @ make_rotation_y(90.0)
    M_player_inv = invert_rigid_transform(M_player)

    enemies = [
        ("Goblin_A", np.array([5.0, 0.0, 5.0]), True),
        ("Goblin_B", np.array([4.0, 0.0, 3.0]), True),
        ("Goblin_C", np.array([5.0, 0.0, 10.0]), False),
        ("Goblin_D", np.array([-2.0, 0.0, 5.0]), False),
        ("Goblin_E", np.array([14.0, 0.0, 5.0]), False),
    ]

    for name, world_pos, expected in enemies:
        in_fov, local_pos, dist, angle = is_in_fov(
            world_pos, M_player_inv, fov_deg=60.0, max_distance=10.0
        )
        status = "視界内" if in_fov else "視界外"
        print(
            f"{name:8s} | world={world_pos} -> local={np.round(local_pos, 2)} "
            f"| dist={dist:5.2f}, angle={angle:6.2f}° -> {status}"
        )
        assert in_fov == expected, f"{name} の判定が期待値 {expected} と異なります"

    print("-> 課題 2 検証 OK!\n")


# =============================================================================
# 課題 3: 非一様スケールの法線変換 & 行列式チェック
# =============================================================================

def run_task3() -> None:
    print("=== 課題 3: 非一様スケールの法線変換 & 行列式チェック ===")
    # モデル行列 M = T @ R_z(30°) @ S(2.0, 0.5, 1.0)
    M = make_translation(3.0, 2.0, -1.0) @ make_rotation_z(30.0) @ make_scale(2.0, 0.5, 1.0)
    M3 = M[:3, :3]

    # 斜め 45 度の面の接線 t と法線 n（直交する単位ベクトル）
    t = normalize(np.array([1.0, 1.0, 0.0], dtype=np.float64))
    n = normalize(np.array([-1.0, 1.0, 0.0], dtype=np.float64))
    assert np.isclose(np.dot(n, t), 0.0), "変換前の接線と法線が直交していません"

    # 接線は M[:3, :3] をそのまま掛けて正規化
    t_prime = normalize(M3 @ t)

    # (a) 誤った法線変換: M[:3, :3] をそのまま掛ける
    n_wrong = normalize(M3 @ n)
    dot_wrong = float(np.dot(n_wrong, t_prime))
    angle_wrong = float(np.rad2deg(np.arccos(np.clip(dot_wrong, -1.0, 1.0))))
    print(f"(a) 誤った法線変換 (M @ n):      dot(n_wrong, t')   = {dot_wrong:+.6f} (なす角 {angle_wrong:.2f}°)")
    assert abs(dot_wrong) > 0.5, "非一様スケールで法線の直交性が崩れているはずです"

    # (b) 正しい法線変換: 逆転置行列 (M⁻¹)ᵀ を掛けて正規化
    normal_matrix = np.linalg.inv(M3).T
    n_correct = normalize(normal_matrix @ n)
    dot_correct = float(np.dot(n_correct, t_prime))
    angle_correct = float(np.rad2deg(np.arccos(np.clip(dot_correct, -1.0, 1.0))))
    print(f"(b) 正しい法線変換 ((M⁻¹)ᵀ @ n): dot(n_correct, t') = {dot_correct:+.6f} (なす角 {angle_correct:.2f}°)")
    assert np.isclose(dot_correct, 0.0, atol=1e-12), "逆転置行列による法線が接線と直交していません"
    assert np.isclose(np.linalg.norm(n_correct), 1.0), "変換後の法線が正規化されていません"

    # (c) 行列式チェック（体積倍率 & 負のスケールによる裏返り検知）
    det_M = float(np.linalg.det(M3))
    print(f"(c) det(M[:3, :3])        = {det_M:+.6f} (体積倍率 = 2.0 * 0.5 * 1.0 = 1.0)")
    assert np.isclose(det_M, 1.0), "行列式が体積倍率 1.0 と一致しません"

    M_mirror = make_translation(1.0, 0.0, 0.0) @ make_rotation_y(45.0) @ make_scale(-1.0, 1.0, 1.0)
    det_mirror = float(np.linalg.det(M_mirror[:3, :3]))
    is_flipped = det_mirror < 0.0
    print(f"    det(M_mirror[:3, :3]) = {det_mirror:+.6f} -> 裏返り検知: {is_flipped}")
    assert det_mirror < 0.0 and np.isclose(det_mirror, -1.0), "負のスケールで det < 0 が検知できません"

    print("-> 課題 3 検証 OK!\n")


def main() -> None:
    run_task1()
    run_task2()
    run_task3()
    print("すべての課題の検証に成功しました！")


if __name__ == "__main__":
    main()
