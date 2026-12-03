"""
演習05: MVPパイプラインとカメラ投影の実装（スターター）

実行:
    python ./exercises/ex05-mvp-pipeline/starter.py
"""

import numpy as np


def _todo():
    raise NotImplementedError


# 全課題で共通のカメラ・画面設定
WIDTH, HEIGHT = 1280, 720
FOV_Y_DEG = 60.0
NEAR, FAR = 0.1, 100.0
EYE = np.array([0.0, 2.0, 5.0])
TARGET = np.array([0.0, 0.0, 0.0])
UP = np.array([0.0, 1.0, 0.0])


def task1():
    print("=== 課題 1: LookAt 行列と透視投影行列 ===")

    # TODO: LookAt（ビュー）行列 V を組み立てる
    V = _todo()
    print("eye    のビュー座標:", np.round((V @ np.array([*EYE, 1.0]))[:3], 4) + 0.0)
    print("target のビュー座標:", np.round((V @ np.array([*TARGET, 1.0]))[:3], 4) + 0.0)

    # TODO: 透視投影行列 P を組み立てる（aspect = WIDTH / HEIGHT）
    P = _todo()
    p_near_clip = P @ np.array([0.0, 0.0, -NEAR, 1.0])
    p_far_clip = P @ np.array([0.0, 0.0, -FAR, 1.0])
    print("Near 面中央の NDC:  ", np.round(p_near_clip[:3] / p_near_clip[3], 4) + 0.0)
    print("Far  面中央の NDC:  ", np.round(p_far_clip[:3] / p_far_clip[3], 4) + 0.0)

    return V, P


def task2(V, P):
    print("=== 課題 2: MVP パイプライン & World-to-Screen ===")
    if V is None or P is None:
        raise NotImplementedError

    front_left = np.array([-1.0, 1.0, 1.0])
    front_right = np.array([1.0, 1.0, 1.0])
    back_left = np.array([-1.0, 1.0, -1.0])
    back_right = np.array([1.0, 1.0, -1.0])

    # TODO: M = np.eye(4) として MVP 行列を作る
    MVP = _todo()

    points = [TARGET, front_left, front_right, back_left, back_right]
    screen_pts = []
    for pt in points:
        # TODO: クリップ空間 -> 透視除算 (NDC) -> スクリーン座標 (sx, sy) を計算する
        p_clip = _todo()
        ndc = _todo()
        sx, sy = _todo()
        screen_pts.append((sx, sy))

    sx_c, sy_c = screen_pts[0]
    fl, fr, bl, br = screen_pts[1:]
    print(f"注視点のスクリーン座標: ({sx_c:.2f}, {sy_c:.2f})")
    print(f"手前の面の上辺幅 (px):  {fr[0] - fl[0]:.2f}")
    print(f"奥の面の上辺幅   (px):  {br[0] - bl[0]:.2f}")


def task3(V, P):
    print("=== 課題 3: Screen-to-World レイ（逆投影） ===")
    if V is None or P is None:
        raise NotImplementedError

    center_px = (640.0, 360.0)
    click_px = (960.0, 180.0)

    # TODO: (P @ V) の逆行列 inv_vp を求める
    inv_vp = _todo()

    rays = []
    for sx, sy in (center_px, click_px):
        # TODO: スクリーン座標 (sx, sy) を NDC に戻し、Near (z=-1) と Far (z=+1) の2点を
        #       inv_vp でワールド座標へ逆投影（w で割る）して、レイ原点と正規化方向を求める
        ray_origin = _todo()
        ray_dir = _todo()
        rays.append((ray_origin, ray_dir))

    _, center_dir = rays[0]
    cam_forward = (TARGET - EYE) / np.linalg.norm(TARGET - EYE)
    print("画面中央レイの方向:", np.round(center_dir, 6) + 0.0)
    print("カメラの視線方向:  ", np.round(cam_forward, 6) + 0.0)

    # TODO: クリック位置のレイ上の点（距離 5.0）を再びスクリーンへ投影した (reproj_sx, reproj_sy) を求める
    click_origin, click_dir = rays[1]
    p_on_ray = click_origin + 5.0 * click_dir
    reproj_sx, reproj_sy = _todo()
    print(f"レイ上の点を再投影: ({reproj_sx:.2f}, {reproj_sy:.2f})")


if __name__ == "__main__":
    V = P = None
    try:
        V, P = task1()
    except NotImplementedError:
        print("(未実装)")
    except Exception as e:
        print(f"(エラー: {type(e).__name__}: {e})")
    print()

    # 取り組み中の課題だけ表示したい場合は、他をコメントアウトしてください
    for task in (task2, task3):
        try:
            task(V, P)
        except NotImplementedError:
            print("(未実装)")
        except Exception as e:
            print(f"(エラー: {type(e).__name__}: {e})")
        print()
