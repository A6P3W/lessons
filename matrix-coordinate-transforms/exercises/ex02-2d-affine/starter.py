"""
演習02: 2D同次座標・ピボット回転・親子階層（スターター）

実行:
    python ./exercises/ex02-2d-affine/starter.py
"""

import numpy as np


def _todo():
    raise NotImplementedError


def task1():
    print("=== 課題 1: 2Dアフィン変換の基本3行列（3x3） ===")
    p1 = np.array([2.0, 0.0, 1.0])
    p2 = np.array([2.0, 3.0, 1.0])

    # TODO: 平行移動 (10, 5) の行列 T、反時計回り90度回転の行列 R を作り、
    #       p1 を「90度回転 -> (10, 5) 平行移動」した座標を求める
    T = _todo()
    R = _todo()
    p1_after = _todo()
    print("回転 -> 平行移動 (p1):", np.round(p1_after, 6))

    # TODO: 拡大縮小 (sx=3, sy=2) の行列 S を作り、p2 を変換する
    S = _todo()
    p2_after = _todo()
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

    # TODO: ピボット (px, py) を中心に deg 度回転する 3x3 行列 M_pivot を作る
    M_pivot = _todo()

    for i, v in enumerate(rect_vertices, start=1):
        print(f"頂点{i} {v[:2]} ->", np.round((M_pivot @ v)[:2], 6))
    print(f"ピボット {pivot_point[:2]} ->", np.round((M_pivot @ pivot_point)[:2], 6))


def task3():
    print("=== 課題 3: 2D親子階層と w = 1 vs w = 0 ===")
    sword_tip_local = np.array([3.0, 0.0, 1.0])  # 点 (w=1)
    sword_dir_local = np.array([1.0, 0.0, 0.0])  # 方向 (w=0)
    wrong_dir_local = np.array([1.0, 0.0, 1.0])  # 誤って w=1 にした例

    # TODO: プレイヤー(親: 位置(10, 5), 回転90度) のワールド行列 M_player、
    #       剣(子: ローカル位置(2, 0), ローカル回転0度) のローカル行列 M_sword_local を作り、
    #       剣のワールド行列 M_sword_world を合成する
    M_player = _todo()
    M_sword_local = _todo()
    M_sword_world = _todo()

    print("剣先 (点 w=1):      ", np.round(M_sword_world @ sword_tip_local, 6))
    print("剣の向き (方向 w=0):", np.round(M_sword_world @ sword_dir_local, 6))
    print("誤った向き (w=1):   ", np.round(M_sword_world @ wrong_dir_local, 6))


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
