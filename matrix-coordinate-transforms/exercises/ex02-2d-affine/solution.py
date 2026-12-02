"""
演習02: 2D同次座標・ピボット回転・親子階層（解答コード）

右手系・列ベクトル流儀（OpenGL / GLM スタイル）:
  - 変換は v' = M @ v
  - 合成は右から左（例: T @ R @ S）
  - 回転の正方向は反時計回り
"""

import numpy as np


# ============================================================
# 課題1: 2Dアフィン変換の基本3行列（3x3）
# ============================================================


def translate_2d(tx: float, ty: float) -> np.ndarray:
    """(tx, ty) だけ平行移動する 3x3 同次変換行列を返す。"""
    return np.array(
        [
            [1.0, 0.0, tx],
            [0.0, 1.0, ty],
            [0.0, 0.0, 1.0],
        ],
        dtype=float,
    )


def rotate_2d(deg: float) -> np.ndarray:
    """原点を中心に反時計回りに deg 度回転する 3x3 同次変換行列を返す。"""
    rad = np.radians(deg)
    c = float(np.cos(rad))
    s = float(np.sin(rad))
    return np.array(
        [
            [c, -s, 0.0],
            [s, c, 0.0],
            [0.0, 0.0, 1.0],
        ],
        dtype=float,
    )


def scale_2d(sx: float, sy: float) -> np.ndarray:
    """原点を中心に (sx, sy) 倍する 3x3 同次変換行列を返す。"""
    return np.array(
        [
            [sx, 0.0, 0.0],
            [0.0, sy, 0.0],
            [0.0, 0.0, 1.0],
        ],
        dtype=float,
    )


# ============================================================
# 課題2: ピボット回転行列
# ============================================================


def rotate_around_pivot(pivot: tuple[float, float], deg: float) -> np.ndarray:
    """任意のピボット点 pivot=(px, py) を中心に deg 度回転する 3x3 行列を返す。

    右から左に適用されるため:
      1. T(-P): ピボットを原点へ移動
      2. R(deg): 原点中心に回転
      3. T(P): 元の位置へ戻す
    """
    px, py = pivot
    return translate_2d(px, py) @ rotate_2d(deg) @ translate_2d(-px, -py)


def main() -> None:
    print("=== 課題1: 2Dアフィン変換の基本3行列 ===")
    p = np.array([2.0, 0.0, 1.0])
    m_tr = translate_2d(10.0, 5.0) @ rotate_2d(90.0)
    p_transformed = m_tr @ p
    print(f"点 (2, 0) を 90度回転 -> (10, 5) 平行移動: {np.round(p_transformed, 6)}")
    assert np.allclose(p_transformed, [10.0, 7.0, 1.0])

    p_scale = scale_2d(3.0, 2.0) @ np.array([2.0, 3.0, 1.0])
    print(f"点 (2, 3) を (3, 2) 倍スケール: {np.round(p_scale, 6)}")
    assert np.allclose(p_scale, [6.0, 6.0, 1.0])
    print("課題1: OK\n")

    print("=== 課題2: ピボット回転の検証 ===")
    pivot = (5.0, 3.0)
    rect_vertices = [
        np.array([3.0, 2.0, 1.0]),  # 左下
        np.array([7.0, 2.0, 1.0]),  # 右下
        np.array([7.0, 4.0, 1.0]),  # 右上
        np.array([3.0, 4.0, 1.0]),  # 左上
    ]
    expected_vertices = [
        np.array([6.0, 1.0, 1.0]),
        np.array([6.0, 5.0, 1.0]),
        np.array([4.0, 5.0, 1.0]),
        np.array([4.0, 1.0, 1.0]),
    ]

    m_pivot = rotate_around_pivot(pivot, 90.0)
    for i, (v, exp) in enumerate(zip(rect_vertices, expected_vertices)):
        v_rot = m_pivot @ v
        print(f"頂点{i}: {v[:2]} -> {np.round(v_rot[:2], 6)} (期待値: {exp[:2]})")
        assert np.allclose(v_rot, exp)

    # ピボット点自身は不動点であることを確認
    pivot_vec = np.array([pivot[0], pivot[1], 1.0])
    pivot_after = m_pivot @ pivot_vec
    print(f"ピボット点自身: {pivot_vec[:2]} -> {np.round(pivot_after[:2], 6)}")
    assert np.allclose(pivot_after, pivot_vec)
    print("課題2: OK\n")

    print("=== 課題3: 2D親子階層 & w=1 vs w=0 の検証 ===")
    # 親: プレイヤー（位置 (10, 5)、向き 90度）
    m_player = translate_2d(10.0, 5.0) @ rotate_2d(90.0)

    # 子: 剣（ローカル位置 (2, 0)、ローカル回転 0度）
    m_sword_local = translate_2d(2.0, 0.0) @ rotate_2d(0.0)

    # 剣のワールド行列 = 親のワールド行列 @ 子のローカル行列
    m_sword_world = m_player @ m_sword_local

    # 剣先のローカル座標 (3, 0) は「点」なので w = 1
    sword_tip_local = np.array([3.0, 0.0, 1.0])
    sword_tip_world = m_sword_world @ sword_tip_local
    print(f"剣先のワールド座標 (w=1): {np.round(sword_tip_world, 6)}")
    assert np.allclose(sword_tip_world, [10.0, 10.0, 1.0])

    # 剣の振り向き方向ベクトル (1, 0) は「方向」なので w = 0
    sword_dir_local = np.array([1.0, 0.0, 0.0])
    sword_dir_world = m_sword_world @ sword_dir_local
    print(f"剣の振り向き方向 (w=0):   {np.round(sword_dir_world, 6)}")
    assert np.allclose(sword_dir_world, [0.0, 1.0, 0.0])

    # 比較実験: 方向ベクトルに誤って w = 1 を入れてしまった場合
    wrong_dir_as_point = m_sword_world @ np.array([1.0, 0.0, 1.0])
    print(
        f"[NG例] 方向ベクトルを誤って w=1 で変換した場合: {np.round(wrong_dir_as_point, 6)}"
        " (平行移動成分 (10, 7) が混入してしまい、もはや単位方向ベクトルではない！)"
    )
    assert np.allclose(wrong_dir_as_point, [10.0, 8.0, 1.0])

    print("課題3: OK\n")
    print("すべての検証に合格しました！")


if __name__ == "__main__":
    main()
