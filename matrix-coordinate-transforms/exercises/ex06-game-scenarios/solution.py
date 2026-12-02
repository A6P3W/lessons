"""
演習06: 実戦ゲームシナリオ総合演習 — 解答コード

右手系・列ベクトル流儀（OpenGL / GLM スタイル）:
- 変換の適用: v_out = M @ v
- 変換の合成: 右から左へ適用（例: T @ R @ S）
- クリップ空間 / NDC: x, y, z in [-1, 1]（OpenGL 標準）
"""

import numpy as np


# =============================================================================
# 共通ヘルパー関数（変換行列・カメラ行列）
# =============================================================================

def rotation_z_3x3(rad: float) -> np.ndarray:
    """Z軸まわりの 3x3 回転行列を作成する。"""
    c = np.cos(rad)
    s = np.sin(rad)
    return np.array([
        [c, -s, 0.0],
        [s,  c, 0.0],
        [0.0, 0.0, 1.0],
    ], dtype=float)


def translation_4x4(tx: float, ty: float, tz: float) -> np.ndarray:
    """4x4 平行移動行列を作成する。"""
    return np.array([
        [1.0, 0.0, 0.0, tx],
        [0.0, 1.0, 0.0, ty],
        [0.0, 0.0, 1.0, tz],
        [0.0, 0.0, 0.0, 1.0],
    ], dtype=float)


def rotation_z_4x4(rad: float) -> np.ndarray:
    """Z軸まわりの 4x4 回転行列を作成する。"""
    M = np.eye(4, dtype=float)
    M[:3, :3] = rotation_z_3x3(rad)
    return M


def look_at(eye: np.ndarray, target: np.ndarray, up: np.ndarray) -> np.ndarray:
    """右手系 OpenGL スタイルのビュー行列（LookAt）を作成する。"""
    forward = target - eye
    forward = forward / np.linalg.norm(forward)

    # カメラの +Z 軸は視線と逆向き（手前方向）
    z_axis = -forward
    x_axis = np.cross(up, z_axis)
    x_axis = x_axis / np.linalg.norm(x_axis)
    y_axis = np.cross(z_axis, x_axis)

    V = np.eye(4, dtype=float)
    V[0, :3] = x_axis
    V[1, :3] = y_axis
    V[2, :3] = z_axis
    V[0, 3] = -np.dot(x_axis, eye)
    V[1, 3] = -np.dot(y_axis, eye)
    V[2, 3] = -np.dot(z_axis, eye)
    return V


def perspective(fov_y_rad: float, aspect: float, near: float, far: float) -> np.ndarray:
    """右手系 OpenGL スタイル（NDC z in [-1, 1]）の透視射影行列を作成する。"""
    f = 1.0 / np.tan(fov_y_rad / 2.0)
    P = np.zeros((4, 4), dtype=float)
    P[0, 0] = f / aspect
    P[1, 1] = f
    P[2, 2] = -(far + near) / (far - near)
    P[2, 3] = -(2.0 * far * near) / (far - near)
    P[3, 2] = -1.0
    return P


# =============================================================================
# 課題1: 行列の線形補間（Lerp）が破綻する実験
# =============================================================================

def task1_matrix_lerp_breakdown() -> None:
    print("=" * 60)
    print("課題1: 行列の線形補間（Lerp）が破綻する実験")
    print("=" * 60)

    R0 = rotation_z_3x3(np.deg2rad(0.0))
    R1 = rotation_z_3x3(np.deg2rad(180.0))

    t = 0.5
    R_mid = (1.0 - t) * R0 + t * R1
    det_mid = np.linalg.det(R_mid)

    v = np.array([1.0, 0.0, 0.0], dtype=float)
    v_mid = R_mid @ v
    len_mid = np.linalg.norm(v_mid)

    # 比較用: 角度を正しく補間した 90 度回転
    R_proper = rotation_z_3x3(np.deg2rad(90.0))
    det_proper = np.linalg.det(R_proper)
    v_proper = R_proper @ v
    len_proper = np.linalg.norm(v_proper)

    print("R_mid (0.5 * R0 + 0.5 * R1):")
    print(np.round(R_mid, 6))
    print(f"  det(R_mid)   = {det_mid:.6f}  (回転行列のはずなのに 0 に潰れた！)")
    print(f"  R_mid @ v    = {np.round(v_mid, 6)}")
    print(f"  ||R_mid @ v|| = {len_mid:.6f}  (ベクトルの長さが 0 になった！)")
    print()
    print("[比較] 角度を正しく補間した R_z(90 deg):")
    print(f"  det(R_proper)   = {det_proper:.6f}")
    print(f"  R_proper @ v    = {np.round(v_proper, 6)}")
    print(f"  ||R_proper @ v|| = {len_proper:.6f}")

    # 自動検証
    assert np.allclose(det_mid, 0.0, atol=1e-9), "線形補間の中間行列は特異行列(det=0)になるはず"
    assert np.allclose(v_mid, np.array([0.0, 0.0, 0.0]), atol=1e-9), "変換後のベクトルはゼロになるはず"
    assert np.allclose(len_mid, 0.0, atol=1e-9), "変換後の長さは 0 になるはず"
    assert np.allclose(det_proper, 1.0, atol=1e-9), "正しい回転行列の行列式は 1.0"
    assert np.allclose(v_proper, np.array([0.0, 1.0, 0.0]), atol=1e-9), "90度回転後は (0, 1, 0)"
    assert np.allclose(len_proper, 1.0, atol=1e-9), "回転しても長さは 1.0 のまま"
    print("-> 課題1 検証OK!\n")


# =============================================================================
# 課題2: 2ボーンによる Linear Blend Skinning（LBS）
# =============================================================================

def task2_linear_blend_skinning() -> None:
    print("=" * 60)
    print("課題2: 2ボーンによる Linear Blend Skinning（LBS）")
    print("=" * 60)

    # バインドポーズ（Tポーズ）のボーン行列
    M_bind_0 = np.eye(4, dtype=float)                 # Bone 0（上腕）: 原点
    M_bind_1 = translation_4x4(2.0, 0.0, 0.0)         # Bone 1（前腕）: 肘 (2, 0, 0)

    # オフセット行列（バインドポーズ逆行列）
    M_inv_bind_0 = np.linalg.inv(M_bind_0)
    M_inv_bind_1 = np.linalg.inv(M_bind_1)

    # アニメーション後のボーン行列（肘を Z 軸まわりに +90 度曲げる）
    M_pose_0 = np.eye(4, dtype=float)
    M_pose_1 = M_pose_0 @ translation_4x4(2.0, 0.0, 0.0) @ rotation_z_4x4(np.deg2rad(90.0))

    # スキニング行列（ボーンパレット行列）
    S0 = M_pose_0 @ M_inv_bind_0
    S1 = M_pose_1 @ M_inv_bind_1

    # 肘付近の頂点とウェイト
    v = np.array([2.4, 0.2, 0.0, 1.0], dtype=float)
    w0 = 0.5
    w1 = 0.5

    # 各ボーンに 100% 追従した場合の位置
    v0 = S0 @ v
    v1 = S1 @ v

    # Linear Blend Skinning（頂点ブレンド方式 & 行列ブレンド方式）
    v_skinned = w0 * v0 + w1 * v1
    S_blend = w0 * S0 + w1 * S1
    v_skinned_from_matrix = S_blend @ v

    print(f"元の頂点 (バインドポーズ): {v[:3]}")
    print(f"Bone 0（上腕）100% 追従 : {np.round(v0[:3], 6)}")
    print(f"Bone 1（前腕）100% 追従 : {np.round(v1[:3], 6)}")
    print(f"LBS スキニング結果 (50/50): {np.round(v_skinned[:3], 6)}")

    # 期待値の検証
    # v0 = (2.4, 0.2, 0.0)
    # v1: 肘ローカル (0.4, 0.2, 0) -> 90度回転 (-0.2, 0.4, 0) -> 肘位置加算 (1.8, 0.4, 0)
    # LBS(50/50) = (2.1, 0.3, 0.0)
    expected_v0 = np.array([2.4, 0.2, 0.0, 1.0])
    expected_v1 = np.array([1.8, 0.4, 0.0, 1.0])
    expected_skinned = np.array([2.1, 0.3, 0.0, 1.0])

    assert np.allclose(v0, expected_v0, atol=1e-9), "Bone 0 追従位置が不一致"
    assert np.allclose(v1, expected_v1, atol=1e-9), "Bone 1 追従位置が不一致"
    assert np.allclose(v_skinned, expected_skinned, atol=1e-9), "LBS 結果が期待値と不一致"
    assert np.allclose(v_skinned, v_skinned_from_matrix, atol=1e-9), "行列ブレンド方式と結果が一致するはず"
    print("-> 課題2 検証OK!\n")


# =============================================================================
# 課題3: 頭上HPバーの画面投影＋視錐台内外判定
# =============================================================================

def is_inside_frustum(clip: np.ndarray) -> bool:
    """
    OpenGL クリップ空間（NDC x, y, z in [-1, 1]）での視錐台内外判定。
    カメラ背後の誤判定を防ぐため、必ず w > 0 をチェックする。
    """
    x, y, z, w = clip
    if w <= 0.0:
        return False
    return (-w <= x <= w) and (-w <= y <= w) and (-w <= z <= w)


def clip_to_screen(clip: np.ndarray, width: int, height: int) -> tuple[float, float]:
    """クリップ空間座標を透視除算し、左上原点・Y下向きの 2D スクリーン座標へ変換する。"""
    ndc = clip[:3] / clip[3]
    screen_x = (ndc[0] + 1.0) * 0.5 * width
    screen_y = (1.0 - ndc[1]) * 0.5 * height
    return float(screen_x), float(screen_y)


def task3_hp_bar_projection() -> None:
    print("=" * 60)
    print("課題3: 頭上HPバーの画面投影＋視錐台内外判定")
    print("=" * 60)

    width, height = 1920, 1080
    aspect = width / height
    fov_y = np.deg2rad(60.0)
    near, far = 0.5, 100.0

    eye = np.array([0.0, 2.0, 10.0], dtype=float)
    target = np.array([0.0, 2.0, 0.0], dtype=float)
    up = np.array([0.0, 1.0, 0.0], dtype=float)

    V = look_at(eye, target, up)
    P = perspective(fov_y, aspect, near, far)
    VP = P @ V

    enemies = [
        ("Enemy A (正面)",       np.array([2.0, 3.0, 0.0, 1.0], dtype=float)),
        ("Enemy B (画面外左)",   np.array([-15.0, 2.0, 0.0, 1.0], dtype=float)),
        ("Enemy C (カメラ後方)", np.array([0.0, 2.0, 15.0, 1.0], dtype=float)),
    ]

    visible_enemies: list[str] = []
    screen_coords: dict[str, tuple[float, float]] = {}

    for name, world_pos in enemies:
        clip = VP @ world_pos
        visible = is_inside_frustum(clip)
        print(f"[{name}]")
        print(f"  world = {world_pos[:3]}")
        print(f"  clip  = {np.round(clip, 4)}")
        print(f"  in_frustum = {visible}")

        if visible:
            visible_enemies.append(name)
            sx, sy = clip_to_screen(clip, width, height)
            screen_coords[name] = (sx, sy)
            print(f"  -> HPバー表示座標: ({sx:.2f}, {sy:.2f}) px")
        else:
            if clip[3] <= 0.0:
                # 参考: w <= 0 の敵に誤って透視除算をすると画面中央に誤投影される
                buggy_sx, buggy_sy = clip_to_screen(clip, width, height)
                print(f"  -> スキップ（カメラ後方: w={clip[3]:.2f} <= 0。"
                      f"もし判定を忘れると ({buggy_sx:.1f}, {buggy_sy:.1f}) px に誤表示！）")
            else:
                print("  -> スキップ（視錐台の外）")

    # 自動検証
    assert visible_enemies == ["Enemy A (正面)"], f"画面内の敵は Enemy A のみのはず: {visible_enemies}"

    # Enemy A の理論スクリーン座標を検証
    # カメラ空間で (2, 1, -10)、f = 1 / tan(30 deg) = sqrt(3)
    # ndc_x = (2 * sqrt(3) / (16/9)) / 10 = (9 * sqrt(3)) / 80
    # ndc_y = (1 * sqrt(3)) / 10 = sqrt(3) / 10
    expected_ndc_x = (2.0 * np.sqrt(3.0) / aspect) / 10.0
    expected_ndc_y = (1.0 * np.sqrt(3.0)) / 10.0
    expected_sx = (expected_ndc_x + 1.0) * 0.5 * width
    expected_sy = (1.0 - expected_ndc_y) * 0.5 * height

    actual_sx, actual_sy = screen_coords["Enemy A (正面)"]
    assert np.allclose(actual_sx, expected_sx, atol=1e-6), "Enemy A の screen_x が不一致"
    assert np.allclose(actual_sy, expected_sy, atol=1e-6), "Enemy A の screen_y が不一致"
    assert 0.0 <= actual_sx <= width and 0.0 <= actual_sy <= height, "スクリーン座標が画面範囲外"
    print("-> 課題3 検証OK!\n")


def main() -> None:
    task1_matrix_lerp_breakdown()
    task2_linear_blend_skinning()
    task3_hp_bar_projection()
    print("すべての課題の検証に合格しました！")


if __name__ == "__main__":
    main()
