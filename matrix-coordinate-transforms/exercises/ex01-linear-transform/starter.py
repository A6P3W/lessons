"""
演習01: 2D線形変換と非可換性の検証（スターター）

実行:
    python ./exercises/ex01-linear-transform/starter.py
"""

import numpy as np


def _todo():
    raise NotImplementedError


def task1():
    print("=== 課題 1: 基底ベクトルから変換行列を組み立てる ===")
    i_hat = np.array([2.0, 1.0])
    j_hat = np.array([-1.0, 3.0])
    v1 = np.array([3.0, 2.0])

    # TODO: i_hat を第1列、j_hat を第2列とする 2x2 行列 M を作る
    M = _todo()
    print("変換行列 M:")
    print(np.round(M, 6))

    # TODO: 行列 M で v1 を変換したベクトルを求める
    v1_after = _todo()
    print("変換後 M @ v1:", np.round(v1_after, 6))


def task2():
    print("=== 課題 2: 2D拡大縮小行列と2D回転行列 ===")
    v_scale = np.array([1.0, 2.0])
    v_i = np.array([1.0, 0.0])
    v_j = np.array([0.0, 1.0])

    # TODO: 拡大縮小行列 S(sx=2, sy=3) を作る
    S = _todo()
    print("拡大 S(2, 3) @ [1, 2]:    ", np.round(S @ v_scale, 6))

    # TODO: 反時計回り 90度 の回転行列 R90 を作る
    R90 = _todo()
    print("90度回転 R(90°) @ [1, 0]: ", np.round(R90 @ v_i, 6))
    print("90度回転 R(90°) @ [0, 1]: ", np.round(R90 @ v_j, 6))

    # TODO: 反時計回り 45度 の回転行列 R45 を作る
    R45 = _todo()
    print("45度回転 R(45°) @ [1, 0]: ", np.round(R45 @ v_i, 6))


def task3():
    print("=== 課題 3: 行列積の非可換性の検証 ===")
    v3 = np.array([2.0, 0.0])

    # TODO: 拡大行列 S(sx=2, sy=1) と反時計回り90度の回転行列 R を作る
    S = _todo()
    R = _todo()

    # TODO: 先に拡大 S、あとで回転 R を適用した結果
    scale_then_rotate = _todo()
    print("拡大 -> 回転:", np.round(scale_then_rotate, 6))

    # TODO: 先に回転 R、あとで拡大 S を適用した結果
    rotate_then_scale = _todo()
    print("回転 -> 拡大:", np.round(rotate_then_scale, 6))


if __name__ == "__main__":
    # 取り組み中の課題だけ表示したい場合は、他をコメントアウトしてください
    tasks = [
        task1,
        task2,
        task3,
    ]
    for task in tasks:
        try:
            task()
        except NotImplementedError:
            print("(未実装)")
        except Exception as e:
            print(f"(エラー: {type(e).__name__}: {e})")
        print()
