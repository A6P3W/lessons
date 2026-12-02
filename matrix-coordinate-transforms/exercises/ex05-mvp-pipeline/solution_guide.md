[← 問題文に戻る](./problem.md) | [演習一覧](../README.md) | [第6章へ →](../../06-game-dev-bridge.md)

# 演習05 解答解説: MVPパイプラインとカメラ投影の実装

完全な模範解答コードは [solution.py](./solution.py) を参照してください。

---

## 1. 解法の着眼点・アプローチ

3D空間と2D画面の相互変換は、**「今どの座標空間にいるのか」** を常に意識すれば迷わずに実装できます。

| 課題                             | 変換の方向                    | 核となる数式・考え方                                                                       |
| -------------------------------- | ----------------------------- | ------------------------------------------------------------------------------------------ |
| **課題1a: `look_at`**            | ワールド → ビュー             | カメラの3軸 `r, u, -f` を外積で作り、$V = R_{\text{cam}}^T T(-\text{eye})$ を構成          |
| **課題1b: `perspective`**        | ビュー → クリップ             | 視野角からスケール $s = 1 / \tan(\text{fov}_y / 2)$ を求め、第4行に `(0, 0, -1, 0)` を置く |
| **課題2: `project_point`**       | ローカル → スクリーン         | `p_clip = MVP @ p` → **透視除算 `p_clip[:3] / p_clip[3]`** → Viewport（Y反転）             |
| **課題3: `screen_to_world_ray`** | スクリーン → ワールド（レイ） | スクリーン → NDC（Near/Farの2点） → `(P @ V)⁻¹` → **`w` で割る** → 差分で方向ベクトル      |

---

## 2. コードのステップ解説

### 課題1: `look_at` と `perspective`

#### `look_at(eye, target, up)`

```python
f = normalize(target - eye)          # 前方（視線方向）。ビュー空間では -Z 向き
r = normalize(np.cross(f, up))       # 右方向（+X 軸）
u = np.cross(r, f)                   # 正確な上方向（+Y 軸）

view = np.eye(4, dtype=np.float64)
view[0, :3] = r
view[1, :3] = u
view[2, :3] = -f
view[0, 3] = -float(np.dot(r, eye))
view[1, 3] = -float(np.dot(u, eye))
view[2, 3] = float(np.dot(f, eye))
```

- **なぜ `u = np.cross(r, f)` を再計算するのか？**
  呼び出し側が渡す `up` は通常ワールドの真上 `(0, 1, 0)` であり、カメラが斜め下を見ている今回の設定（`eye=(0,2,5) -> target=(0,0,0)`）では `f` と直交していません。`r = normalize(f × up)` で水平な右軸を作ってから `u = r × f` を計算し直すことで、完全な正規直交基底が完成します。
- **第4列の符号**：
  平行移動 $T(-\text{eye})$ を先に行い、その後に回転 $R_{\text{cam}}^T$ を掛けるため、平行移動成分は $R_{\text{cam}}^T (-\text{eye})$ となります。3行目は `-f` なので、`(-f) · (-eye) = +(f · eye)` とプラス符号になります。

#### `perspective(fov_y_deg, aspect, near, far)`

```python
f_scale = 1.0 / np.tan(np.radians(fov_y_deg) / 2.0)

proj = np.zeros((4, 4), dtype=np.float64)
proj[0, 0] = f_scale / aspect
proj[1, 1] = f_scale
proj[2, 2] = -(far + near) / (far - near)
proj[2, 3] = -(2.0 * far * near) / (far - near)
proj[3, 2] = -1.0
```

- `proj[3, 3]` は **`0.0`**（`np.zeros` で初期化済み）である点に注意してください。単位行列から作り始めて `proj[3, 3] = 1.0` が残ってしまうと、$w_{\text{clip}} = -z + 1$ となり遠近法が狂います。

---

### 課題2: `project_point`（World-to-Screen）と実行結果の読み解き

```python
p_clip = mvp @ p_local_h
w_clip = float(p_clip[3])
if w_clip <= 1e-8:
    raise ValueError(f"点がカメラの背後またはカメラ平面上にあります (w_clip={w_clip:.6f})。")

ndc = p_clip[:3] / w_clip
sx = float((ndc[0] + 1.0) * 0.5 * width)
sy = float((1.0 - ndc[1]) * 0.5 * height)
depth = float((ndc[2] + 1.0) * 0.5)
```

実行結果を見ると、遠近法と非線形深度の両方がくっきり表れています。

- 注視点 `(0, 0, 0)` → **`(640.00, 360.00)`**（画面ど真ん中）
- 立方体の手前の面（`z = +1`）の上辺の幅：**`305.26 px`**（平均深度 `0.9784`）
- 立方体の奥の面（`z = -1`）の上辺の幅：**`209.87 px`**（平均深度 `0.9851`）
  → 遠い面ほど画面中央 `(640, 360)` 寄りに小さく投影されています。
- また、カメラから距離 `5.385` しか離れていないのに、すでに深度値が **`0.9824`**（`[0, 1]` の98%以上！）になっている点にも注目してください。これが第5章で解説した「透視投影の非線形深度（$1/z$）」の実測値です。

---

### 課題3: `screen_to_world_ray`（Screen-to-World レイ）

```python
x_ndc = (2.0 * sx / width) - 1.0
y_ndc = 1.0 - (2.0 * sy / height)

p_near_ndc = np.array([x_ndc, y_ndc, -1.0, 1.0], dtype=np.float64)
p_far_ndc = np.array([x_ndc, y_ndc, 1.0, 1.0], dtype=np.float64)

inv_vp = np.linalg.inv(proj @ view)
p_near_h = inv_vp @ p_near_ndc
p_far_h = inv_vp @ p_far_ndc

p_near_world = p_near_h[:3] / p_near_h[3]
p_far_world = p_far_h[:3] / p_far_h[3]

ray_origin = p_near_world
ray_dir = normalize(p_far_world - p_near_world)
```

- 画面中央 `(640, 360)` を与えると、`ray_dir` は `[0.0, -0.371391, -0.928477]` となり、`normalize(target - eye)` と小数点以下まで完全一致します。
- 画面右上 `(960, 180)` から飛ばしたレイ上の任意の点（距離 `5.0` 先）を `project_point` に通すと、再び `(960.00, 180.00)` に戻ります。**「逆変換した結果を順変換して元に戻るか（ラウンドトリップテスト）」** は、3D数学のバグを潰す最強の単体テスト手法です。

---

## 3. よくある間違い・注意点（Gotchas）

実務のゲーム開発や演習で特につまずきやすい落とし穴をまとめました。

### Gotcha 1: 透視除算（`/ w`）の忘れ

- **順変換（World-to-Screen）**：`p_clip = MVP @ p` の結果をそのまま Viewport 変換してしまうと、座標がカメラ距離に応じて拡大されて画面外へ吹っ飛び、遠近法も効きません。
- **逆変換（Screen-to-World）**：`(P @ V)⁻¹ @ p_ndc` の結果も、**`w` 成分は `1.0` になりません**。`p_world = p_h[:3] / p_h[3]` を忘れると、レイの原点がカメラからかけ離れた場所になったり、方向ベクトルが歪んだりします。

### Gotcha 2: Viewport 変換での Y軸上下反転忘れ

- OpenGL の NDC は **上が `+1`、下が `-1`** ですが、ウィンドウ座標（マウスカーソルやUI配置）は **上が `0`、下が `height`** です。
- `sy = (ndc[1] + 1.0) * 0.5 * height` と書いてしまうと、画面の上下が真っ逆さまになり、頭上HPバーが足元の下に飛んでいきます。正しくは `sy = (1.0 - ndc[1]) * 0.5 * height` です。

### Gotcha 3: `eye` と `target` が一致・近すぎる、または真上／真下を向いて外積がゼロになる

- **`eye == target`**：`target - eye` がゼロベクトルになり、`normalize` でゼロ除算（`NaN`）が発生します。
- **カメラが真上 `(0, 1, 0)` または真下 `(0, -1, 0)` を向いたとき**：視線 `f` と `up = (0, 1, 0)` が平行になるため、外積 `np.cross(f, up)` が **ゼロベクトル** になり、カメラが一瞬で消滅（`NaN`）します！
- **実務での対策**：
  - FPS/TPSカメラではピッチ角（見上げ・見下げ角）を **`[-89°, +89°]` にクランプ** するのが定番です。
  - ツール用カメラなど真上を向く必要がある場合は、`|dot(f, up)| > 0.999` のときだけ代替の `up`（例：`(0, 0, 1)`）に切り替えます。

### Gotcha 4: カメラの背後にある点をそのまま画面に投影してしまう

- 敵がカメラの後ろにいるとき、ビュー空間の `z` は正（`z > 0`）になり、`w_clip = -z < 0` になります。
- そのまま `p_clip[:3] / w_clip` を計算すると、符号が反転して **画面の前方に偽の座標が出現** します。
- 頭上HPバーやマーカーを実装するときは、必ず **`w_clip > 0`（かつ画面内 `-1 <= x_ndc, y_ndc, z_ndc <= 1`）** をチェックして、背後のオブジェクトは非表示にしましょう。

### Gotcha 5: `aspect` の整数除算や `fov_y` のラジアン変換忘れ

- C++ で `int width = 1280, height = 720;` をそのまま `width / height` と書くと整数除算で `1` になり、画面が横に引き伸ばされます（必ず `static_cast<float>(width) / height` とする）。
- `np.tan()` や C++ の `std::tan()` は **ラジアン** を受け取るため、度数法（`60.0`）をそのまま渡さないよう注意しましょう。

---

お疲れさまでした！これで3Dグラフィックスの心臓部である MVP パイプラインを完全にマスターしました。次は最終章 **[第6章: ゲーム開発の実践とライブラリへの橋渡し](../../06-game-dev-bridge.md)** へ進みましょう！

[← 問題文に戻る](./problem.md) | [演習一覧](../README.md) | [第6章へ →](../../06-game-dev-bridge.md)
