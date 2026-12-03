"""
演習06: 実戦ゲームシナリオ総合演習（スターター）

実行:
    python ./exercises/ex06-game-scenarios/starter.py
"""

import numpy as np


def _todo():
    raise NotImplementedError


def task1():
    print("=== 課題 1: 行列の線形補間（Lerp）が破綻する実験 ===")
    R0 = np.array([[ 1.0,  0.0, 0.0], [0.0,  1.0, 0.0], [0.0, 0.0, 1.0]])
    R1 = np.array([[-1.0,  0.0, 0.0], [0.0, -1.0, 0.0], [0.0, 0.0, 1.0]])
    t = 0.5
    v = np.array([1.0, 0.0, 0.0])

    # TODO: 線形補間行列 R_mid = (1 - t) * R0 + t * R1 を計算する
    R_mid = _todo()

    # TODO: 行列式 det(R_mid) と、変換後のベクトルの長さ ||R_mid @ v|| を求める
    det_mid = _todo()
    length_after = _todo()

    print(f"det(R_mid):       {det_mid:.6f}")
    print(f"||R_mid @ v||:    {length_after:.6f}")


def task2():
    print("=== 課題 2: 2ボーンによる Linear Blend Skinning（LBS） ===")
    M_bind_0 = np.eye(4)
    M_bind_1 = np.array([
        [1.0, 0.0, 0.0, 2.0],
        [0.0, 1.0, 0.0, 0.0],
        [0.0, 0.0, 1.0, 0.0],
        [0.0, 0.0, 0.0, 1.0],
    ])
    M_pose_0 = np.eye(4)
    M_pose_1 = np.array([
        [0.0, -1.0, 0.0, 2.0],
        [1.0,  0.0, 0.0, 0.0],
        [0.0,  0.0, 1.0, 0.0],
        [0.0,  0.0, 0.0, 1.0],
    ])
    v_elbow = np.array([2.4, 0.2, 0.0, 1.0])
    w0, w1 = 0.5, 0.5

    # TODO: 各スキニング行列 S0, S1 と、Bone0追従 v0・Bone1追従 v1・LBSブレンド v_skinned を求める
    S0 = _todo()
    S1 = _todo()
    v0 = _todo()
    v1 = _todo()
    v_skinned = _todo()

    print("Bone 0 のみ追従:", np.round(v0[:3], 6) + 0.0)
    print("Bone 1 のみ追従:", np.round(v1[:3], 6) + 0.0)
    print("LBS ブレンド:   ", np.round(v_skinned[:3], 6) + 0.0)


def task3():
    print("=== 課題 3: 頭上HPバーの画面投影＋視錐台内外判定 ===")
    width, height = 1920, 1080
    fov_y_deg = 60.0
    near, far = 0.5, 100.0
    eye = np.array([0.0, 2.0, 10.0])
    target = np.array([0.0, 2.0, 0.0])
    up = np.array([0.0, 1.0, 0.0])

    # カメラの View 行列 V と透視投影行列 P（用意済み）
    f = (target - eye) / np.linalg.norm(target - eye)
    r = np.cross(f, up)
    r = r / np.linalg.norm(r)
    u = np.cross(r, f)
    V = np.eye(4)
    V[0, :3], V[1, :3], V[2, :3] = r, u, -f
    V[0, 3], V[1, 3], V[2, 3] = -np.dot(r, eye), -np.dot(u, eye), np.dot(f, eye)

    f_scale = 1.0 / np.tan(np.deg2rad(fov_y_deg) / 2.0)
    P = np.zeros((4, 4))
    P[0, 0] = f_scale / (width / height)
    P[1, 1] = f_scale
    P[2, 2] = -(far + near) / (far - near)
    P[2, 3] = -(2.0 * far * near) / (far - near)
    P[3, 2] = -1.0

    enemies = [
        ("敵1 (正面)      ", np.array([  2.0, 3.0,  0.0, 1.0])),
        ("敵2 (画面外左)  ", np.array([-15.0, 2.0,  0.0, 1.0])),
        ("敵3 (カメラ後方)", np.array([  0.0, 2.0, 15.0, 1.0])),
    ]

    # TODO: VP 行列を作る
    VP = _todo()

    for label, pos in enemies:
        # TODO: クリップ空間座標 clip を求め、視錐台内判定 inside (True/False) を行う
        clip = _todo()
        inside = _todo()

        if inside:
            # TODO: 視錐台内の敵について、2Dスクリーン座標 (sx, sy) を計算する
            sx, sy = _todo()
            print(f"{label}: 視錐台内={inside} | スクリーン=({sx:.2f}, {sy:.2f})")
        else:
            print(f"{label}: 視錐台内={inside}")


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
