"""
演習03: 3D座標変換・TRS・親子階層・ジンバルロック（スターター）

実行:
    python ./exercises/ex03-3d-trs-hierarchy/starter.py
"""

import numpy as np


def _todo():
    raise NotImplementedError


def task1():
    print("=== 課題 1: 3D基本変換行列と TRS 合成 ===")
    v_x = np.array([1.0, 0.0, 0.0, 1.0])
    v_y = np.array([0.0, 1.0, 0.0, 1.0])
    v_z = np.array([0.0, 0.0, 1.0, 1.0])
    p = np.array([1.0, 0.0, 0.0, 1.0])

    # TODO: X軸・Y軸・Z軸まわりに +90度 回転する 4x4 行列を作る
    Rx90 = _todo()
    print("Rx(90°) @ +Y:", np.round((Rx90 @ v_y)[:3], 6) + 0.0)

    Ry90 = _todo()
    print("Ry(90°) @ +Z:", np.round((Ry90 @ v_z)[:3], 6) + 0.0)

    Rz90 = _todo()
    print("Rz(90°) @ +X:", np.round((Rz90 @ v_x)[:3], 6) + 0.0)

    # TODO: 平行移動(10, 20, 30)、回転(0, 0, 90)、スケール(2, 1, 1) の TRS 行列を作る
    T = _todo()
    S = _todo()
    M_trs = _todo()
    print("TRS @ [1, 0, 0]:", np.round((M_trs @ p)[:3], 6) + 0.0)


def task2():
    print("=== 課題 2: ロボット腕の親子階層（シーングラフ） ===")
    origin = np.array([0.0, 0.0, 0.0, 1.0])
    angle_patterns = [(0.0, 0.0), (90.0, 0.0), (90.0, -90.0)]

    for shoulder_z, elbow_z in angle_patterns:
        # TODO: Body -> Shoulder -> Elbow -> Hand のワールド行列を順に計算する
        M_body = _todo()
        M_shoulder = _todo()
        M_elbow = _todo()
        M_hand = _todo()

        print(f"--- パターン: shoulder={shoulder_z:g}°, elbow={elbow_z:g}° ---")
        print("  Body:    ", np.round((M_body @ origin)[:3], 6) + 0.0)
        print("  Shoulder:", np.round((M_shoulder @ origin)[:3], 6) + 0.0)
        print("  Elbow:   ", np.round((M_elbow @ origin)[:3], 6) + 0.0)
        print("  Hand:    ", np.round((M_hand @ origin)[:3], 6) + 0.0)


def task3():
    print("=== 課題 3: ジンバルロックの数値再現 ===")
    cases = [(30.0, 90.0, 0.0), (0.0, 90.0, -30.0)]  # (yaw, pitch, roll)

    for yaw, pitch, roll in cases:
        # TODO: R = Ry(yaw) @ Rx(pitch) @ Rz(roll) を計算する
        Ry = _todo()
        Rx = _todo()
        Rz = _todo()
        R_yxz = _todo()

        print(f"--- yaw={yaw:g}°, pitch={pitch:g}°, roll={roll:g}° ---")
        print(np.round(R_yxz[:3, :3], 6) + 0.0)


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
