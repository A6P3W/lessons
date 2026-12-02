[← 第5章に戻る](../../05-camera-and-mvp-pipeline.md) | [演習一覧](../README.md) | [解答解説へ →](./solution_guide.md)

# 演習05: MVPパイプラインとカメラ投影の実装

## 演習の目的

第5章で学んだ **View行列（LookAt）**、**Projection行列（透視投影）**、**透視除算 + Viewport変換（World-to-Screen）**、そして **逆投影（Screen-to-World レイ）** を、外部の3D数学ライブラリに頼らず `numpy` だけでゼロから実装します。

3D頂点が画面のピクセルに投影される瞬間と、画面のクリック位置から3D空間へレイが飛ぶ瞬間の両方を、数値レベルで完全に腹落ちさせましょう。

### 前提条件・流儀

- **右手系・列ベクトル流儀（OpenGL / GLM スタイル）**
  - 変換は `v' = M @ v`、合成は `MVP = P @ V @ M`
  - ビュー空間のカメラ前方は `-Z`、右は `+X`、上は `+Y`
  - NDC の範囲は `x, y, z ∈ [-1, 1]`
- **スクリーン座標**：解像度 `width × height`（例：`1280 × 720`）、**左上が `(0, 0)`**、右下が `(width, height)`（Y軸は下向き）
- 使用ライブラリ：`numpy` と Python 標準ライブラリのみ

---

## 課題一覧

### 課題1: LookAt 行列と透視投影行列の実装

以下の2つの関数を実装してください。

1. `look_at(eye, target, up) -> np.ndarray`（4×4行列）
   - `eye`（カメラ位置）、`target`（注視点）、`up`（上方向ベクトル）から右手系 OpenGL スタイルの View 行列を作成する。
   - **検証ポイント**：
     - `eye` を View 行列で変換すると `(0, 0, 0, 1)` になること
     - `target`（距離 $d$ 先の点）を View 行列で変換すると `(0, 0, -d, 1)` になること

2. `perspective(fov_y_deg, aspect, near, far) -> np.ndarray`（4×4行列）
   - 垂直視野角 `fov_y_deg`（度数法）、アスペクト比 `aspect`、ニア面距離 `near`、ファー面距離 `far` から、OpenGL スタイル（NDC Z ∈ `[-1, 1]`）の透視投影行列を作成する。
   - **検証ポイント**：
     - ビュー空間の `(0, 0, -near, 1)` を変換して透視除算すると NDC `(0, 0, -1)` になること
     - ビュー空間の `(0, 0, -far, 1)` を変換して透視除算すると NDC `(0, 0, +1)` になること

---

### 課題2: MVPパイプライン & World-to-Screen（投影と遠近法の検証）

以下の関数を実装してください。

- `project_point(point_local, mvp, width, height) -> tuple[float, float, float, np.ndarray]`
  - ローカル座標 `point_local`（3要素）に `mvp`（4×4行列）を掛けてクリップ空間へ変換し、透視除算（`/ w`）で NDC を求め、さらに Viewport 変換でスクリーン座標 `(sx, sy)` と深度 `depth = (z_ndc + 1) / 2` を計算して返す（戻り値は `(sx, sy, depth, ndc)` など分かりやすい形にしてください）。
  - カメラの背後（`w_clip <= 0`）にある場合は例外を送出するか、適切に検出できるようにしてください。

**検証シナリオ**（解像度 `1280 × 720`）：

1. カメラを `eye = (0, 2, 5)`, `target = (0, 0, 0)`, `up = (0, 1, 0)` に配置し、`fov_y = 60°`, `aspect = 1280 / 720`, `near = 0.1`, `far = 100.0` の透視投影行列を作る。
2. ワールド原点 `(0, 0, 0)`（＝カメラ真正面の注視点）を投影すると、スクリーン座標が画面中央 **`(640.0, 360.0)`** になることを確認する。
3. 辺の長さ `2.0` の立方体（ローカル頂点 `(±1, ±1, ±1)` の8頂点）を原点に配置（`M = I`）し、全8頂点をスクリーン座標へ投影する。
   - 手前の4頂点（カメラに近い面）が作る画面上の幅・高さよりも、**奥の4頂点（カメラから遠い面）が作る画面上の幅・高さの方が小さく、画面中央寄りに収縮していること**（遠近法！）を数値で確認する。

---

### 課題3: Screen-to-World レイの基礎（逆投影の検証）

以下の関数を実装してください。

- `screen_to_world_ray(sx, sy, width, height, view, proj) -> tuple[np.ndarray, np.ndarray]`
  - スクリーン座標 `(sx, sy)` から NDC に戻し、Near面 (`z_ndc = -1`) と Far面 (`z_ndc = +1`) の2点を `(P @ V)⁻¹` でワールド空間へ逆投影し、それぞれの `w` で割って正規化する。
  - レイの原点 `ray_origin`（Near面上のワールド点）と、正規化された方向ベクトル `ray_dir` を返す。

**検証シナリオ**：

1. 課題2と同じカメラ・投影設定で、**画面中央 `(640.0, 360.0)`** から3Dレイを生成する。
2. 得られた `ray_dir` が、カメラの視線方向 **`normalize(target - eye)`** と完全に一致することを確認する。
3. さらに、画面右上（例：`(960.0, 180.0)`）から飛ばしたレイ上の任意の点（例：`ray_origin + 5.0 * ray_dir`）を課題2の `project_point` で画面に再投影すると、元のスクリーン座標 `(960.0, 180.0)` にピタリと戻ること（往復一致）を確認する。

---

## スターターコード

以下のテンプレートを `my_solution.py` などの名前で保存し、`# TODO` の部分を実装してみてください。

```python
import numpy as np


def normalize(v: np.ndarray) -> np.ndarray:
    norm = np.linalg.norm(v)
    if norm < 1e-8:
        raise ValueError("ゼロベクトルは正規化できません")
    return v / norm


def look_at(eye: np.ndarray, target: np.ndarray, up: np.ndarray) -> np.ndarray:
    # TODO: 課題1 — 右手系 OpenGL スタイルの View 行列を実装する
    raise NotImplementedError


def perspective(fov_y_deg: float, aspect: float, near: float, far: float) -> np.ndarray:
    # TODO: 課題1 — 右手系・NDC Z ∈ [-1, 1] の透視投影行列を実装する
    raise NotImplementedError


def project_point(
    point_local: np.ndarray,
    mvp: np.ndarray,
    width: int,
    height: int,
) -> tuple[float, float, float, np.ndarray]:
    # TODO: 課題2 — MVP変換 → 透視除算 → Viewport変換を実装する
    raise NotImplementedError


def screen_to_world_ray(
    sx: float,
    sy: float,
    width: int,
    height: int,
    view: np.ndarray,
    proj: np.ndarray,
) -> tuple[np.ndarray, np.ndarray]:
    # TODO: 課題3 — (P @ V)^-1 を使った逆投影レイ生成を実装する
    raise NotImplementedError


if __name__ == "__main__":
    width, height = 1280, 720
    eye = np.array([0.0, 2.0, 5.0])
    target = np.array([0.0, 0.0, 0.0])
    up = np.array([0.0, 1.0, 0.0])

    V = look_at(eye, target, up)
    P = perspective(60.0, width / height, 0.1, 100.0)
    M = np.eye(4)
    MVP = P @ V @ M

    sx, sy, depth, ndc = project_point(np.array([0.0, 0.0, 0.0]), MVP, width, height)
    print(f"画面中央の投影結果: ({sx:.2f}, {sy:.2f}), depth={depth:.4f}")

    ray_origin, ray_dir = screen_to_world_ray(width / 2, height / 2, width, height, V, P)
    print(f"画面中央レイ方向: {ray_dir}")
```

---

## ヒント

<details>
<summary>ヒント1: View行列の符号に迷ったら</summary>

`target` はカメラの「前方」にあります。OpenGL のビュー空間では前方が **`-Z`** なので、`f = normalize(target - eye)` としたとき、View 行列の3行目（Z行）は `-f` になります。また、平行移動成分は `-(r・eye)`, `-(u・eye)`, `+ (f・eye)` です。実際に `V @ [eye_x, eye_y, eye_z, 1]` を計算して `(0, 0, 0, 1)` になるか確かめましょう。

</details>

<details>
<summary>ヒント2: Viewport変換のY座標</summary>

NDC の `+1` が画面の「上端 (`sy = 0`)」、`-1` が画面の「下端 (`sy = height`)」に対応します。つまり `sy = (1.0 - y_ndc) * 0.5 * height` です。

</details>

<details>
<summary>ヒント3: 逆投影の同次座標正規化</summary>

`inv_vp = np.linalg.inv(P @ V)` を掛けた直後のベクトルは4成分の同次座標 `(x, y, z, w)` であり、`w` は `1.0` ではありません！必ず `p_world = p_h[:3] / p_h[3]` と **`w` で割ってから** 3D座標として使ってください。

</details>

実装できたら、模範解答 [solution.py](./solution.py) と [解答解説](./solution_guide.md) で答え合わせをしましょう！

[← 第5章に戻る](../../05-camera-and-mvp-pipeline.md) | [演習一覧](../README.md) | [解答解説へ →](./solution_guide.md)
