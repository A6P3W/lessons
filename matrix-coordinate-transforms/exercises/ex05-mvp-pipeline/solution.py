"""演習05: MVPパイプラインとカメラ投影の実装（模範解答）

右手系・列ベクトル流儀（OpenGL / GLM スタイル）で以下を実装・検証する。
- 課題1: look_at(eye, target, up) / perspective(fov_y_deg, aspect, near, far)
- 課題2: project_point(point_local, mvp, width, height) による World-to-Screen 変換と遠近法検証
- 課題3: screen_to_world_ray(sx, sy, width, height, view, proj) による逆投影レイ生成の検証
"""

import numpy as np


def normalize(v: np.ndarray) -> np.ndarray:
    """ベクトルを単位ベクトルに正規化する。"""
    v = np.asarray(v, dtype=np.float64)
    norm = float(np.linalg.norm(v))
    if norm < 1e-8:
        raise ValueError("ゼロベクトル（または極めて小さいベクトル）は正規化できません。")
    return v / norm


# =============================================================================
# 課題1: LookAt 行列と透視投影行列
# =============================================================================
def look_at(eye: np.ndarray, target: np.ndarray, up: np.ndarray) -> np.ndarray:
    """右手系（OpenGL / GLM スタイル）の View 行列を生成する。

    ビュー空間ではカメラが原点 (0, 0, 0) に位置し、
    前方が -Z、右が +X、上が +Y となる。
    """
    eye = np.asarray(eye, dtype=np.float64)
    target = np.asarray(target, dtype=np.float64)
    up = np.asarray(up, dtype=np.float64)

    # 1. カメラの正規直交基底を構築
    f = normalize(target - eye)          # 前方（視線方向）。ビュー空間では -Z 向き
    r = normalize(np.cross(f, up))       # 右方向（+X 軸）
    u = np.cross(r, f)                   # 正確な上方向（+Y 軸、r と f は直交単位ベクトル）

    # 2. V = R_cam^T @ T(-eye) を直接組み立てる
    view = np.eye(4, dtype=np.float64)
    view[0, :3] = r
    view[1, :3] = u
    view[2, :3] = -f
    view[0, 3] = -float(np.dot(r, eye))
    view[1, 3] = -float(np.dot(u, eye))
    view[2, 3] = float(np.dot(f, eye))
    return view


def perspective(fov_y_deg: float, aspect: float, near: float, far: float) -> np.ndarray:
    """右手系・NDC Z ∈ [-1, 1]（OpenGL / GLM スタイル）の透視投影行列を生成する。"""
    if near <= 0.0 or far <= near:
        raise ValueError("near > 0 かつ far > near である必要があります。")
    if aspect <= 0.0:
        raise ValueError("aspect は正の値である必要があります。")

    f_scale = 1.0 / np.tan(np.radians(fov_y_deg) / 2.0)

    proj = np.zeros((4, 4), dtype=np.float64)
    proj[0, 0] = f_scale / aspect
    proj[1, 1] = f_scale
    proj[2, 2] = -(far + near) / (far - near)
    proj[2, 3] = -(2.0 * far * near) / (far - near)
    proj[3, 2] = -1.0  # ビュー空間の -z を w_clip にコピーする
    return proj


# =============================================================================
# 課題2: MVP パイプライン & World-to-Screen
# =============================================================================
def project_point(
    point_local: np.ndarray,
    mvp: np.ndarray,
    width: int,
    height: int,
) -> tuple[float, float, float, np.ndarray]:
    """ローカル座標の3D点をスクリーン座標 (sx, sy) と深度 [0, 1]、NDC に変換する。

    スクリーン座標は左上 (0, 0)、右下 (width, height) とする。
    """
    p = np.asarray(point_local, dtype=np.float64)
    p_local_h = np.array([p[0], p[1], p[2], 1.0], dtype=np.float64)

    # 1. ローカル → クリップ空間
    p_clip = mvp @ p_local_h
    w_clip = float(p_clip[3])
    if w_clip <= 1e-8:
        raise ValueError(f"点がカメラの背後またはカメラ平面上にあります (w_clip={w_clip:.6f})。")

    # 2. 透視除算（クリップ空間 → NDC [-1, 1]^3）
    ndc = p_clip[:3] / w_clip

    # 3. Viewport 変換（NDC → 左上原点のピクセル座標）
    sx = float((ndc[0] + 1.0) * 0.5 * width)
    sy = float((1.0 - ndc[1]) * 0.5 * height)  # Y軸を上下反転
    depth = float((ndc[2] + 1.0) * 0.5)        # [-1, 1] → [0, 1]

    return sx, sy, depth, ndc


# =============================================================================
# 課題3: Screen-to-World レイ（逆投影）
# =============================================================================
def screen_to_world_ray(
    sx: float,
    sy: float,
    width: int,
    height: int,
    view: np.ndarray,
    proj: np.ndarray,
) -> tuple[np.ndarray, np.ndarray]:
    """スクリーン座標 (sx, sy) からワールド空間の3Dレイ (origin, direction) を生成する。"""
    # 1. スクリーン座標 → NDC
    x_ndc = (2.0 * sx / width) - 1.0
    y_ndc = 1.0 - (2.0 * sy / height)  # Y軸の上下反転を元に戻す

    # 2. NDC 上の Near 面 (z = -1) と Far 面 (z = +1) の同次座標
    p_near_ndc = np.array([x_ndc, y_ndc, -1.0, 1.0], dtype=np.float64)
    p_far_ndc = np.array([x_ndc, y_ndc, 1.0, 1.0], dtype=np.float64)

    # 3. (P @ V)^-1 でワールド空間へ逆変換し、w で割る
    inv_vp = np.linalg.inv(proj @ view)
    p_near_h = inv_vp @ p_near_ndc
    p_far_h = inv_vp @ p_far_ndc

    p_near_world = p_near_h[:3] / p_near_h[3]
    p_far_world = p_far_h[:3] / p_far_h[3]

    # 4. レイの原点と正規化された方向ベクトル
    ray_origin = p_near_world
    ray_dir = normalize(p_far_world - p_near_world)
    return ray_origin, ray_dir


# =============================================================================
# 動作確認・自動検証
# =============================================================================
def main() -> None:
    width, height = 1280, 720
    aspect = width / height
    fov_y_deg = 60.0
    near, far = 0.1, 100.0

    eye = np.array([0.0, 2.0, 5.0])
    target = np.array([0.0, 0.0, 0.0])
    up = np.array([0.0, 1.0, 0.0])

    # -------------------------------------------------------------------------
    # 課題1の検証
    # -------------------------------------------------------------------------
    print("=== 課題1: look_at と perspective の検証 ===")
    V = look_at(eye, target, up)
    P = perspective(fov_y_deg, aspect, near, far)

    # eye はビュー空間の原点 (0, 0, 0, 1) に写る
    eye_view = V @ np.array([*eye, 1.0])
    assert np.allclose(eye_view, [0.0, 0.0, 0.0, 1.0]), f"eye_view mismatch: {eye_view}"

    # target はビュー空間の (0, 0, -distance, 1) に写る
    dist = float(np.linalg.norm(target - eye))
    target_view = V @ np.array([*target, 1.0])
    assert np.allclose(target_view, [0.0, 0.0, -dist, 1.0]), f"target_view mismatch: {target_view}"

    # View 行列の回転パートは直交行列 (R @ R^T = I, det(R) = +1)
    R_view = V[:3, :3]
    assert np.allclose(R_view @ R_view.T, np.eye(3)), "R_view is not orthogonal"
    assert np.isclose(np.linalg.det(R_view), 1.0), "det(R_view) != 1"

    # Near 面と Far 面が NDC の z = -1 と z = +1 に写る
    p_near_clip = P @ np.array([0.0, 0.0, -near, 1.0])
    p_far_clip = P @ np.array([0.0, 0.0, -far, 1.0])
    p_near_ndc = p_near_clip[:3] / p_near_clip[3]
    p_far_ndc = p_far_clip[:3] / p_far_clip[3]
    assert np.allclose(p_near_ndc, [0.0, 0.0, -1.0]), f"near NDC mismatch: {p_near_ndc}"
    assert np.allclose(p_far_ndc, [0.0, 0.0, 1.0]), f"far NDC mismatch: {p_far_ndc}"

    print(f"eye    (view space): {np.round(eye_view[:3], 4)}")
    print(f"target (view space): {np.round(target_view[:3], 4)}  (distance = {dist:.4f})")
    print(f"near   (NDC)       : {np.round(p_near_ndc, 4)}")
    print(f"far    (NDC)       : {np.round(p_far_ndc, 4)}")
    print("-> 課題1 OK!\n")

    # -------------------------------------------------------------------------
    # 課題2の検証
    # -------------------------------------------------------------------------
    print("=== 課題2: MVP パイプライン & World-to-Screen の検証 ===")
    M = np.eye(4, dtype=np.float64)
    MVP = P @ V @ M

    # ワールド原点 (= カメラ真正面の注視点) は画面中央 (640, 360) に投影される
    sx_c, sy_c, depth_c, ndc_c = project_point(target, MVP, width, height)
    assert np.allclose([sx_c, sy_c], [640.0, 360.0]), f"center mismatch: ({sx_c}, {sy_c})"
    print(f"注視点 (0, 0, 0) -> Screen=({sx_c:.2f}, {sy_c:.2f}), depth={depth_c:.4f}")

    # 立方体の8頂点 (辺の長さ 2.0、中心は原点) を投影し、遠近法を確認
    # 手前の面 (z = +1) と 奥の面 (z = -1) を比較する
    front_face = [
        np.array([-1.0,  1.0,  1.0]),  # 手前・左上
        np.array([ 1.0,  1.0,  1.0]),  # 手前・右上
        np.array([-1.0, -1.0,  1.0]),  # 手前・左下
        np.array([ 1.0, -1.0,  1.0]),  # 手前・右下
    ]
    back_face = [
        np.array([-1.0,  1.0, -1.0]),  # 奥・左上
        np.array([ 1.0,  1.0, -1.0]),  # 奥・右上
        np.array([-1.0, -1.0, -1.0]),  # 奥・左下
        np.array([ 1.0, -1.0, -1.0]),  # 奥・右下
    ]

    front_projected = [project_point(v, MVP, width, height) for v in front_face]
    back_projected = [project_point(v, MVP, width, height) for v in back_face]

    print("\n[立方体 手前の面 (z = +1) のスクリーン座標]")
    for v, (sx, sy, depth, _) in zip(front_face, front_projected):
        print(f"  local={v} -> Screen=({sx:7.2f}, {sy:7.2f}), depth={depth:.4f}")

    print("\n[立方体 奥の面 (z = -1) のスクリーン座標]")
    for v, (sx, sy, depth, _) in zip(back_face, back_projected):
        print(f"  local={v} -> Screen=({sx:7.2f}, {sy:7.2f}), depth={depth:.4f}")

    # 上辺のスクリーン幅と深度を比較（奥の面の方が幅が小さく、深度が大きい）
    front_top_width = front_projected[1][0] - front_projected[0][0]
    back_top_width = back_projected[1][0] - back_projected[0][0]
    front_avg_depth = float(np.mean([p[2] for p in front_projected]))
    back_avg_depth = float(np.mean([p[2] for p in back_projected]))

    print(f"\n手前の面 上辺の幅: {front_top_width:.2f} px (平均深度 {front_avg_depth:.4f})")
    print(f"奥の面   上辺の幅: {back_top_width:.2f} px (平均深度 {back_avg_depth:.4f})")
    assert back_top_width < front_top_width, "遠近法が効いていません（奥の面が小さくなっていない）"
    assert back_avg_depth > front_avg_depth, "奥の面の方が深度が大きいはずです"
    print("-> 課題2 OK!（遠い面ほど画面中央寄りに小さく投影された）\n")

    # -------------------------------------------------------------------------
    # 課題3の検証
    # -------------------------------------------------------------------------
    print("=== 課題3: Screen-to-World レイ（逆投影）の検証 ===")
    ray_origin, ray_dir = screen_to_world_ray(640.0, 360.0, width, height, V, P)
    expected_forward = normalize(target - eye)

    print(f"画面中央 (640, 360) からのレイ原点: {np.round(ray_origin, 4)}")
    print(f"画面中央 (640, 360) からのレイ方向: {np.round(ray_dir, 6)}")
    print(f"カメラの視線方向 normalize(t - e) : {np.round(expected_forward, 6)}")
    assert np.allclose(ray_dir, expected_forward), "画面中央のレイ方向が視線方向と一致しません"

    # 任意のスクリーン座標 (960, 180) で往復検証（Screen -> World Ray -> Screen）
    test_sx, test_sy = 960.0, 180.0
    r_orig, r_dir = screen_to_world_ray(test_sx, test_sy, width, height, V, P)
    point_on_ray = r_orig + 5.0 * r_dir
    reproj_sx, reproj_sy, _, _ = project_point(point_on_ray, MVP, width, height)

    print(f"\n往復検証: クリック ({test_sx:.1f}, {test_sy:.1f}) -> レイ上の点 {np.round(point_on_ray, 3)}")
    print(f"          再投影結果 -> ({reproj_sx:.2f}, {reproj_sy:.2f})")
    assert np.allclose([reproj_sx, reproj_sy], [test_sx, test_sy]), "往復投影が一致しません"
    print("-> 課題3 OK!\n")

    print("すべての検証テストが正常に通過しました！")


if __name__ == "__main__":
    main()
