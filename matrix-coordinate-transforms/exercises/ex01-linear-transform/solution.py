"""
演習01: 2D線形変換と非可換性の検証（模範解答）

座標系・流儀:
- 右手系・列ベクトル流儀（OpenGL / GLM スタイル）
- 変換の適用: v' = M @ v
- 変換の合成: 右から左へ適用（B @ A @ v は A を適用してから B を適用）
"""

from __future__ import annotations

import numpy as np


def matrix_from_basis(i_hat: np.ndarray, j_hat: np.ndarray) -> np.ndarray:
    """変換後の基底ベクトル i_hat, j_hat を列に並べた 2x2 変換行列を返す。"""
    i_vec = np.asarray(i_hat, dtype=float)
    j_vec = np.asarray(j_hat, dtype=float)
    if i_vec.shape != (2,) or j_vec.shape != (2,):
        raise ValueError("i_hat と j_hat は長さ2の1次元ベクトルである必要があります。")
    return np.column_stack([i_vec, j_vec])


def scale_2d(sx: float, sy: float) -> np.ndarray:
    """X方向に sx 倍、Y方向に sy 倍する 2x2 拡大縮小行列を返す。"""
    return np.array(
        [
            [sx, 0.0],
            [0.0, sy],
        ],
        dtype=float,
    )


def rotate_2d(deg: float) -> np.ndarray:
    """原点を中心に反時計回りに deg 度回転させる 2x2 回転行列を返す。"""
    rad = np.deg2rad(deg)
    c = float(np.cos(rad))
    s = float(np.sin(rad))
    return np.array(
        [
            [c, -s],
            [s, c],
        ],
        dtype=float,
    )


def main() -> None:
    print("=== 課題1: 基底ベクトルから変換行列を組み立てる ===")
    i_hat = np.array([2.0, 1.0], dtype=float)
    j_hat = np.array([-1.0, 3.0], dtype=float)
    M = matrix_from_basis(i_hat, j_hat)

    v1 = np.array([3.0, 2.0], dtype=float)
    v1_transformed = M @ v1
    v1_expected = v1[0] * i_hat + v1[1] * j_hat  # [4.0, 9.0]

    print("i_hat =", i_hat)
    print("j_hat =", j_hat)
    print("構築した行列 M:\n", M)
    print("v1          =", v1)
    print("M @ v1      =", v1_transformed)
    print("期待値      =", v1_expected)

    assert M.shape == (2, 2) and M.dtype == np.float64
    assert np.allclose(v1_transformed, np.array([4.0, 9.0]))
    assert np.allclose(v1_transformed, v1_expected)
    print("-> 課題1 OK!\n")

    print("=== 課題2: 2D拡大縮小行列と2D回転行列 ===")
    S_test = scale_2d(2.0, 3.0)
    v_scaled = S_test @ np.array([1.0, 2.0], dtype=float)
    print("scale_2d(2, 3) @ [1, 2] =", v_scaled)
    assert np.allclose(v_scaled, np.array([2.0, 6.0]))

    R90 = rotate_2d(90.0)
    i_rot90 = R90 @ np.array([1.0, 0.0], dtype=float)
    j_rot90 = R90 @ np.array([0.0, 1.0], dtype=float)
    print("rotate_2d(90) @ [1, 0]  =", np.round(i_rot90, 6))
    print("rotate_2d(90) @ [0, 1]  =", np.round(j_rot90, 6))
    assert np.allclose(i_rot90, np.array([0.0, 1.0]))
    assert np.allclose(j_rot90, np.array([-1.0, 0.0]))

    R45 = rotate_2d(45.0)
    i_rot45 = R45 @ np.array([1.0, 0.0], dtype=float)
    expected_rot45 = np.array([np.sqrt(2.0) / 2.0, np.sqrt(2.0) / 2.0], dtype=float)
    print("rotate_2d(45) @ [1, 0]  =", np.round(i_rot45, 6))
    assert np.allclose(i_rot45, expected_rot45)
    print("-> 課題2 OK!\n")

    print("=== 課題3: 行列積の非可換性の検証 ===")
    v = np.array([2.0, 0.0], dtype=float)
    S = scale_2d(2.0, 1.0)  # X方向に2倍
    R = rotate_2d(90.0)     # 反時計回りに90度回転

    # 順序A: 先にX方向2倍 (S)、あとで90度回転 (R) -> R @ S @ v
    M_rs = R @ S
    v_rs = M_rs @ v

    # 順序B: 先に90度回転 (R)、あとでX方向2倍 (S) -> S @ R @ v
    M_sr = S @ R
    v_sr = M_sr @ v

    print("元の点 v =", v)
    print("\n[順序A: 拡大 → 回転] M_rs = R @ S:\n", np.round(M_rs, 6))
    print("v_rs = (R @ S) @ v =", np.round(v_rs, 6))

    print("\n[順序B: 回転 → 拡大] M_sr = S @ R:\n", np.round(M_sr, 6))
    print("v_sr = (S @ R) @ v =", np.round(v_sr, 6))

    assert np.allclose(v_rs, np.array([0.0, 4.0]))
    assert np.allclose(v_sr, np.array([0.0, 2.0]))
    assert not np.allclose(v_rs, v_sr)
    assert not np.allclose(M_rs, M_sr)
    print("\n-> 課題3 OK! (R @ S != S @ R が数値で確認できました)")


if __name__ == "__main__":
    main()
