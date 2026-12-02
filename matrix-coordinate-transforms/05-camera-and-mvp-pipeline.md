[← 第4章へ](./04-inverse-det-and-normals.md) | [目次に戻る](./README.md) | [第6章へ →](./06-game-dev-bridge.md)

# 第5章: カメラと投影（View / Projection）— 3D世界を2D画面に映し出すMVPパイプライン

## 学習目標

この章を終えると、以下ができるようになります。

- **MVP（Model-View-Projection）パイプライン**の全体像と、各空間（ローカル → ワールド → ビュー → クリップ → NDC → スクリーン）の役割を説明できる
- `eye`, `target`, `up` から外積（Cross Product）を使って **View行列（LookAt）** を自力で導出・実装できる
- **平行投影（Orthographic）** と **透視投影（Perspective）** の仕組みの違い、特に透視投影で「`-z` を `w` にコピーする」仕掛けを理解できる
- **透視除算（`/ w`）** によって遠近法が生まれる理由と、Zバッファの非線形な深度精度（Zファイティングの原因）を説明できる
- **Viewport変換（World-to-Screen）** と **逆投影（Screen-to-World レイ）** を実装し、UI追従やマウスピッキングに応用できる

---

## 🎮 ゲーム開発のどこで使う？

3Dゲームの世界はすべて3次元座標でシミュレーションされますが、プレイヤーが見るのは**2次元のディスプレイ**です。この「3D世界を2D画面へ写像する架け橋」こそが、本章で扱う **View行列・Projection行列・Viewport変換** です。

- **FPS / TPS カメラ（LookAt）**：プレイヤーの背後や一人称視点からターゲットを追いかけるカメラ制御
- **ミニマップ・2Dゲーム・アイソメトリック（平行投影）**：遠近感をつけずに、距離に関わらず一定の大きさで描画したいシーン
- **頭上HPバー・マーカー表示（World-to-Screen）**：3D空間の敵の頭上座標を2Dピクセル座標へ変換し、画面上のUIをピタリと追従させる
- **マウスクリックによるオブジェクト選択（Screen-to-World / ピッキング）**：画面上の2Dクリック位置から3D空間へレイ（光線）を飛ばし、当たった敵やユニットを選択する
- **フラスタムカリング（Frustum Culling）**：カメラの視錐台（クリップ空間の `[-w, w]`）の外にあるメッシュを描画前に弾き、GPU負荷を劇的に削減する

> **本講座の標準流儀（おさらい）**
> 本講座では **右手系・列ベクトル流儀（OpenGL / GLM スタイル）** を採用します。変換は `v' = M @ v`、合成は右から左（`P @ V @ M @ v`）、NDCのZ範囲は OpenGL 標準の `[-1, 1]` です。

---

## 1. MVPパイプラインの全体像

1つの3D頂点（ローカル座標）が、最終的にモニター上の1ピクセル（2Dスクリーン座標）になるまでには、次の **5つのステップ** を通過します。

```text
  [ローカル空間 (Local / Object Space)]
     │  ※ メッシュ自身の原点基準（例: キャラの足元が (0, 0, 0)）
     │
     ▼  × Model行列 (M)        … 配置・回転・スケール
  [ワールド空間 (World Space)]
     │  ※ ゲーム世界全体で共通の座標系
     │
     ▼  × View行列 (V)         … カメラを原点に据え、世界全体を逆変換
  [ビュー空間 (View / Camera Space)]
     │  ※ カメラが原点 (0,0,0)、前方が -Z、右が +X、上が +Y
     │
     ▼  × Projection行列 (P)   … 視錐台を歪めて -z を w にコピー
  [クリップ空間 (Clip Space)]
     │  ※ 同次座標 (x_c, y_c, z_c, w_c)。クリッピング判定 (-w <= x,y,z <= w) を実施
     │
     ▼  ÷ w_c（透視除算: Perspective Divide） … GPUが自動実行！
  [NDC (Normalized Device Coordinates)]
     │  ※ 正規化デバイス座標。x, y, z がすべて [-1, 1] の立方体に収まる
     │
     ▼  Viewport変換            … 画面解像度 (width × height) にスケーリング＆Y反転
  [スクリーン空間 (Screen / Pixel Space)]
        ※ ウィンドウ左上が (0, 0)、右下が (width, height) のピクセル座標
```

頂点シェーダーでよく書く `gl_Position = uProjection * uView * uModel * vec4(aPos, 1.0);` は、**ローカル空間 → クリップ空間** までを一気に実行しています。その後の **透視除算（`/ w`）** と **Viewport変換** は、通常 GPU の固定機能パイプラインが自動的にやってくれます。

しかし、CPU側で「敵の頭上にHPバーを出す」「マウスで3Dオブジェクトを選ぶ」といった処理を書くときは、**このパイプラインの後半（透視除算とViewport変換、さらにその逆変換）を自前で書く必要**があります。

---

## 2. View行列（LookAt）の仕組み

### カメラを動かすのではなく「世界を逆向きに動かす」

3Dグラフィックスには物理的なカメラは存在しません。カメラをワールド空間の `eye` に置いて回転させる代わりに、**「カメラが常に原点 `(0, 0, 0)` にいて `-Z` 方向を向いている」状態になるように、世界全体のオブジェクトをカメラの逆向きに移動・回転させます**。

第4章で学んだ「逆変換」そのものです。カメラ自身のワールド変換行列を $M_{\text{cam}} = T(\text{eye}) R_{\text{cam}}$ とすると、View行列 $V$ はその逆行列になります。

$$V = M_{\text{cam}}^{-1} = \left(T(\text{eye}) R_{\text{cam}}\right)^{-1} = R_{\text{cam}}^{-1} T(\text{eye})^{-1} = R_{\text{cam}}^{T} T(-\text{eye})$$

回転行列は直交行列なので、逆行列は単なる **転置 $R\_{\text{cam}}^T$** で求まります！

### 外積でカメラの正規直交基底を作る

ゲーム開発で最もよく使う `look_at(eye, target, up)` は、以下の3つからカメラの3つの軸（正規直交基底）を構築します。

- `eye`：カメラの位置
- `target`：カメラが見つめる注視点
- `up`：カメラの上方向の目安（通常はワールドの真上 `(0, 1, 0)`）

OpenGL（右手系）のビュー空間では、**カメラの前方が `-Z`、右が `+X`、上が `+Y`** です。

```text
         +Y (u: カメラの上)
          ▲
          │   -Z (f: 視線方向 = target - eye)
          │  ↗
          │ ╱
         eye ────────▶ +X (r: カメラの右)
        ╱
       ↙
     +Z (-f: カメラの後ろ)
```

手順は次の3ステップです。

1. **視線方向ベクトル `f`（Forward）** を正規化する：
   $$\mathbf{f} = \text{normalize}(\text{target} - \text{eye})$$
   （※カメラの `+Z` 軸は後ろ向きなので $-\mathbf{f}$ になります）
2. **右方向ベクトル `r`（Right / `+X` 軸）** を外積で作る：
   $$\mathbf{r} = \text{normalize}(\mathbf{f} \times \mathbf{up})$$
   右手系なので、人差し指を前方 `f`、中指を仮の上方向 `up` に向けると、親指が右方向 `r` を指します。
3. **正確な上方向ベクトル `u`（Up / `+Y` 軸）** を外積で作り直す：
   $$\mathbf{u} = \mathbf{r} \times \mathbf{f}$$
   最初に渡された `up`（例: `(0, 1, 0)`）は、カメラが見上げたり見下ろしたりすると `f` と直交していません。`r` と `f` の外積を取り直すことで、完全に直交した単位ベクトル `u` が得られます（`r` と `f` は直交する単位ベクトルなので、再正規化は不要です）。

### View行列の完成形

カメラの姿勢行列 $R_{\text{cam}}$ は、列ベクトルにカメラの3軸 $(\mathbf{r}, \mathbf{u}, -\mathbf{f})$ を並べたものです。したがって、その転置 $R_{\text{cam}}^T$ は **行ベクトル** に $(\mathbf{r}, \mathbf{u}, -\mathbf{f})$ が並びます。

$$ V = R_{\text{cam}}^T T(-\text{eye}) =
\begin{pmatrix}
r_x & r_y & r_z & 0 \\
u_x & u_y & u_z & 0 \\
-f_x & -f_y & -f_z & 0 \\
0 & 0 & 0 & 1
\end{pmatrix}
\begin{pmatrix}
1 & 0 & 0 & -\text{eye}_x \\
0 & 1 & 0 & -\text{eye}_y \\
0 & 0 & 1 & -\text{eye}_z \\
0 & 0 & 0 & 1
\end{pmatrix}
=
\begin{pmatrix}
r_x & r_y & r_z & -(\mathbf{r} \cdot \text{eye}) \\
u_x & u_y & u_z & -(\mathbf{u} \cdot \text{eye}) \\
-f_x & -f_y & -f_z & \mathbf{f} \cdot \text{eye} \\
0 & 0 & 0 & 1
\end{pmatrix}$$

実際にワールド空間の `eye` を掛けてみると、第4列の打ち消しによって綺麗に `(0, 0, 0, 1)` になり、`target`（距離 $d$ 先の点）を掛けると `(0, 0, -d, 1)` に写ります。

```python
import numpy as np


def normalize(v: np.ndarray) -> np.ndarray:
    norm = np.linalg.norm(v)
    if norm < 1e-8:
        raise ValueError("ゼロベクトルは正規化できません")
    return v / norm


def look_at(eye: np.ndarray, target: np.ndarray, up: np.ndarray) -> np.ndarray:
    """右手系（OpenGL / GLM スタイル）の View 行列を生成する"""
    eye = np.asarray(eye, dtype=np.float64)
    target = np.asarray(target, dtype=np.float64)
    up = np.asarray(up, dtype=np.float64)

    f = normalize(target - eye)      # 前方（ビュー空間では -Z 方向）
    r = normalize(np.cross(f, up))   # 右方向（ビュー空間の +X 軸）
    u = np.cross(r, f)               # 上方向（ビュー空間の +Y 軸）

    view = np.eye(4, dtype=np.float64)
    view[0, :3] = r
    view[1, :3] = u
    view[2, :3] = -f
    view[0, 3] = -np.dot(r, eye)
    view[1, 3] = -np.dot(u, eye)
    view[2, 3] = np.dot(f, eye)
    return view
```

---

## 3. Projection行列（平行投影 vs 透視投影）

ビュー空間まで来たら、次は「カメラから見える範囲（視体積）」を **NDC の立方体 `[-1, 1]³`** に押し込みます。この役割を担うのが **Projection（投影）行列** です。

### 3.1 平行投影（Orthographic Projection）

平行投影は、直方体（箱）の領域 `[left, right] × [bottom, top] × [-far, -near]` を、そのまま `[-1, 1]³` にスケーリング＆平行移動するだけです。奥行き `z` によって大きさが変わらないため、2Dゲーム、ミニマップ、UI、ディレクショナルライトのシャドウマップなどで使われます。

```text
  ビュー空間（直方体）                 NDC（立方体 [-1, 1]³）
   ┌──────────┐                        ┌──────┐
   │          │   平行移動＋スケール     │      │
   │  [l, r]  │  ─────────────────▶    │[-1,1]│
   │  [b, t]  │                        │      │
   └──────────┘                        └──────┘
```

OpenGL（右手系・ビュー空間は `-Z` 向き、`near > 0, far > 0`）の平行投影行列は次の通りです。

$$P_{\text{ortho}} =
\begin{pmatrix}
\dfrac{2}{r - l} & 0 & 0 & -\dfrac{r + l}{r - l} \\[10pt]
0 & \dfrac{2}{t - b} & 0 & -\dfrac{t + b}{t - b} \\[10pt]
0 & 0 & -\dfrac{2}{f - n} & -\dfrac{f + n}{f - n} \\[10pt]
0 & 0 & 0 & 1
\end{pmatrix}$$

`z = -near` を代入すると `z_ndc = -1`、`z = -far` を代入すると `z_ndc = +1` になります（カメラに近いほど Z 値が小さく、遠いほど大きくなります）。

### 3.2 透視投影（Perspective Projection）

3Dゲームで最もよく使われるのが、人間の目や現実のカメラと同じように「遠くのものほど小さく見える」**透視投影**です。

透視投影で見える空間は、ピラミッドの先端を切り落とした **視錐台（Frustum）** の形をしています。

```text
                               Far 面 (z = -far)
                            ╱  │
                          ╱    │
             Near 面    ╱      │
            (z = -near)        │
                     ╱         │
                   ╱ │         │
                 ╱   │         │
       eye ● ───┼────┼─────────┼──▶ -Z (視線方向)
                 ╲   │         │
                   ╲ │         │   fov_y: 垂直視野角
                     ╲         │   aspect: width / height
                       ╲       │
                         ╲     │
                           ╲   │
                             ╲ │
```

透視投影を指定する4つのパラメータ：
- `fov_y`：垂直視野角（Field of View Y）。FPSでは `60°〜90°` が一般的
- `aspect`：画面のアスペクト比（`width / height`、例：`16 / 9`）
- `near`：ニアクリップ面までの距離（`> 0`、例：`0.1`）
- `far`：ファークリップ面までの距離（`> near`、例：`1000.0`）

#### 透視投影行列の仕組みと「`-z` を `w` にコピーする」仕掛け

三角形の相似を思い出してください。距離 $d = -z$ にある高さ $y$ の物体を、スクリーンに投影したときの高さ $y'$ は **$-z$ に反比例** します。

$$y' \propto \frac{y}{-z}, \qquad x' \propto \frac{x}{-z}$$

しかし、4×4行列の掛け算は線形結合（足し算と掛け算）しかできないため、**行列単体では「座標を `-z` で割る」ことができません**。

そこで登場するのが、同次座標の第4成分 **`w`** を使ったトリックです！

1. Projection行列の第4行を `(0, 0, -1, 0)` にしておき、**ビュー空間の `-z` をそのままクリップ空間の `w_clip` にコピーする**。
2. その後、GPUの固定機能（またはCPUの後処理）で **`(x_clip, y_clip, z_clip)` を `w_clip`（つまり `-z`）で割る**！

この仕掛けを組み込んだ OpenGL スタイルの透視投影行列がこちらです（$s = \frac{1}{\tan(\text{fov}_y / 2)}$ と置きます）。

$$P_{\text{persp}} =
\begin{pmatrix}
\dfrac{s}{\text{aspect}} & 0 & 0 & 0 \\[10pt]
0 & s & 0 & 0 \\[10pt]
0 & 0 & -\dfrac{\text{far} + \text{near}}{\text{far} - \text{near}} & -\dfrac{2 \cdot \text{far} \cdot \text{near}}{\text{far} - \text{near}} \\[10pt]
0 & 0 & -1 & 0
\end{pmatrix}$$

```python
def perspective(fov_y_deg: float, aspect: float, near: float, far: float) -> np.ndarray:
    """右手系・NDC Z ∈ [-1, 1]（OpenGL / GLM スタイル）の透視投影行列"""
    f = 1.0 / np.tan(np.radians(fov_y_deg) / 2.0)

    proj = np.zeros((4, 4), dtype=np.float64)
    proj[0, 0] = f / aspect
    proj[1, 1] = f
    proj[2, 2] = -(far + near) / (far - near)
    proj[2, 3] = -(2.0 * far * near) / (far - near)
    proj[3, 2] = -1.0  # これが -z を w_clip にコピーする仕掛け！
    return proj
```

---

## 4. 透視除算（Perspective Divide）の魔法と Zファイティング

ビュー空間の点 $\mathbf{v}_{\text{view}} = (x, y, z, 1)^T$ に透視投影行列 $P_{\text{persp}}$ を掛けると、クリップ空間の座標は次のようになります。

$$\mathbf{v}_{\text{clip}} = P_{\text{persp}} \mathbf{v}_{\text{view}} =
\begin{pmatrix}
\frac{s}{\text{aspect}} x \\
s y \\
-\frac{f+n}{f-n} z - \frac{2fn}{f-n} \\
-z
\end{pmatrix}$$

ここで **`w_clip = -z` で全成分を割る（透視除算）** と、NDC 座標が得られます。

$$\mathbf{v}_{\text{ndc}} = \frac{\mathbf{v}_{\text{clip}}}{w_{\text{clip}}} =
\begin{pmatrix}
\frac{s}{\text{aspect}} \cdot \frac{x}{-z} \\[6pt]
s \cdot \frac{y}{-z} \\[6pt]
\frac{f+n}{f-n} + \frac{2fn}{(f-n) z} \\[6pt]
1
\end{pmatrix}$$

### 1. 遠近法が生まれる瞬間
$x_{\text{ndc}}$ と $y_{\text{ndc}}$ を見てください。見事に **$-z$（カメラからの距離）で割られています**！距離が2倍になれば画面上の座標は半分になり、遠くのものほど画面中央に向かって小さく縮みます。これが透視除算の魔法です。

### 2. 非線形な深度（Z値）と Zファイティングの原因
次に $z_{\text{ndc}}$ に注目してください。

$$z_{\text{ndc}} = \frac{f+n}{f-n} + \frac{2fn}{(f-n) z}$$

$z$ が分母にあるため、$z_{\text{ndc}}$ は距離 $z$ に対して **線形ではなく $1/z$ の双曲線** で変化します。
実際に `near = 0.1`, `far = 1000.0` で数値を計算してみると衝撃的です。

| カメラからの距離 (`-z`) | `z_ndc` (`[-1, 1]`) | 深度バッファ値 (`[0, 1]`) |
|---:|---:|---:|
| `0.1`（Near面） | `-1.0000` | `0.0000` |
| `0.2`（たった20cm先） | `0.0001` | **`0.5000`（すでに半分を消費！）** |
| `1.0`（1m先） | `0.8002` | `0.9001` |
| `10.0`（10m先） | `0.9802` | `0.9901` |
| `100.0`（100m先） | `0.9982` | `0.9991` |
| `1000.0`（Far面） | `1.0000` | `1.0000` |

なんと、**Near面からわずか2倍の距離（0.1m → 0.2m）のあいだで、Zバッファの精度の半分を使い切っています**！
そのため、100m〜1000m先の遠景では浮動小数点の丸め誤差で前後の区別がつかなくなり、ポリゴン同士がチラつく **Zファイティング（Z-Fighting）** が発生します。

> **実務の鉄則**：`near` をむやみに小さくしないこと（`0.001` ではなく `0.1` や `0.5` にする）。`near` を10倍にするだけで、遠景のZ精度はほぼ10倍改善します。

---

## 5. Viewport変換（World-to-Screen）と 逆投影（Screen-to-World）

### 5.1 Viewport変換（NDC → ピクセル座標）

NDC の範囲は $x \in [-1, 1]$（左→右）、$y \in [-1, 1]$（下→上）です。
一方、多くのGUIフレームワークやスクリーン座標は **左上が `(0, 0)`、右下が `(width, height)`** であり、**Y軸が下向き** です。

したがって、NDC `(x_ndc, y_ndc)` からスクリーン座標 `(sx, sy)` への変換は次の式になります。

$$s_x = \frac{x_{\text{ndc}} + 1}{2} \times \text{width}$$
$$s_y = \frac{1 - y_{\text{ndc}}}{2} \times \text{height} \quad \text{（※Y軸の上下反転！）}$$

- NDC `(0, 0)`（画面中央） → `(width / 2, height / 2)`
- NDC `(-1, 1)`（左上） → `(0, 0)`
- NDC `(1, -1)`（右下） → `(width, height)`

> **注意**：オブジェクトがカメラの**背後**にある場合、`w_clip = -z_view < 0` になります。背後にあるのにそのまま `w_clip` で割ると、符号が反転して「画面上に幽霊HPバーが映り込む」バグが起きます。World-to-Screen 実装時は必ず `w_clip > 0`（またはクリップ空間の `-w <= x, y, z <= w`）をチェックしましょう。

### 5.2 逆投影（Screen-to-World レイ）

マウスでクリックした2D座標 `(sx, sy)` から3D空間へレイ（光線）を飛ばすには、パイプラインを **完全に逆再生** します。

1. **スクリーン座標 → NDC**：
   $$x_{\text{ndc}} = \frac{2 s_x}{\text{width}} - 1, \qquad y_{\text{ndc}} = 1 - \frac{2 s_y}{\text{height}}$$
2. **Near面とFar面の2点を作る**：
   2Dの1点は、3D空間では「カメラから真っ直ぐ奥へ伸びる1本の線（レイ）」に対応します。そこで、NDC上の Near面（`z_ndc = -1`）と Far面（`z_ndc = +1`）の2点を用意します。
   $$\mathbf{p}_{\text{near,ndc}} = (x_{\text{ndc}}, y_{\text{ndc}}, -1, 1)^T, \qquad \mathbf{p}_{\text{far,ndc}} = (x_{\text{ndc}}, y_{\text{ndc}}, +1, 1)^T$$
3. **逆行列 $(PV)^{-1}$ を掛けて、`w` で割る**：
   $$\mathbf{p}_{\text{near,h}} = (P V)^{-1} \mathbf{p}_{\text{near,ndc}}, \qquad \mathbf{p}_{\text{near,world}} = \frac{\mathbf{p}_{\text{near,h}}[0:3]}{\mathbf{p}_{\text{near,h}}[3]}$$
   $$\mathbf{p}_{\text{far,h}} = (P V)^{-1} \mathbf{p}_{\text{far,ndc}}, \qquad \mathbf{p}_{\text{far,world}} = \frac{\mathbf{p}_{\text{far,h}}[0:3]}{\mathbf{p}_{\text{far,h}}[3]}$$
4. **レイの原点と方向を求める**：
   $$\text{ray\_origin} = \mathbf{p}_{\text{near,world}}, \qquad \text{ray\_dir} = \text{normalize}(\mathbf{p}_{\text{far,world}} - \mathbf{p}_{\text{near,world}})$$

これで、マウスカーソルが指す3D空間の正確なレイが得られました。あとはこのレイと敵のバウンディングボックスや球の交差判定を行えば、マウスピッキングの完成です！

---

## 🛠️ C++ゲーム開発（GLM / DirectXMath）対比コラム

実際のC++ゲーム開発では、グラフィックスAPIやエンジンによって **座標系の左右** と **NDCのZ範囲** が異なります。ここは移植バグの温床なので、一覧で頭に入れておきましょう。

| 項目 | OpenGL / GLM（本講座） | DirectX 11/12 / DirectXMath (LH) | Vulkan / Unreal Engine |
|---|---|---|---|
| **座標系** | 右手系（前方 `-Z`） | 左手系（前方 `+Z`） | 左手系 / 右手系（Y反転あり） |
| **View行列生成** | `glm::lookAt(eye, target, up)` | `XMMatrixLookAtLH(eye, target, up)` | エンジン固有 |
| **透視投影生成** | `glm::perspective(fov, aspect, n, f)` | `XMMatrixPerspectiveFovLH(fov, aspect, n, f)` | `glm::perspectiveRH_ZO` 等 |
| **NDC の Z 範囲** | **`[-1, 1]`** | **`[0, 1]`** | **`[0, 1]`** |
| **行列の乗算順** | `P * V * M * v`（列ベクトル） | `v * M * V * P`（行ベクトル） | エンジンによる |

### GLM での記述例（本講座の Python コードと完全対応）

```cpp
#include <glm/glm.hpp>
#include <glm/gtc/matrix_transform.hpp>

glm::mat4 V = glm::lookAt(
    glm::vec3(0.0f, 2.0f, 5.0f),  // eye
    glm::vec3(0.0f, 0.0f, 0.0f),  // target
    glm::vec3(0.0f, 1.0f, 0.0f)   // up
);
glm::mat4 P = glm::perspective(glm::radians(60.0f), 1280.0f / 720.0f, 0.1f, 100.0f);
glm::mat4 MVP = P * V * M;
```

### ワンポイント：なぜ DirectX 12 / Vulkan / Unreal Engine は「Reverse-Z」を使うのか？

第4節で見た通り、通常の透視投影では `z` が遠くなるほど `z_ndc` が `1.0` 付近に密集します。
一方、IEEE 754 の浮動小数点数（`float`）は、**`0.0` に近いほど指数部のステップが細かく、圧倒的に高い精度を持ちます**（`1.0` 付近は精度が粗い）。

そこで考え出されたのが **Reverse-Z（リバースZ）** です。
- **Near面を `1.0`、Far面を `0.0`** にマッピングする（通常の `[0, 1]` を逆転させる）。
- すると、$1/z$ の粗くなる遠景側が、ちょうど `float` の精度が極端に細かい **`0.0` 付近** に配置されます！
- 2つの非線形性が奇跡的に打ち消し合い、Near〜Far の全域でほぼ均等な深度精度が得られ、**Far面を無限遠（`far = ∞`）にしてもZファイティングがほぼ起きなくなります**。

現代のAAAエンジン（Unreal Engine、Unity HDRP、モダンなDX12/Vulkanエンジン）では、この Reverse-Z が事実上の標準になっています。

---

## 📝 ハンズオン演習に挑戦しよう

理論が頭に入ったら、実際に NumPy だけで **LookAt行列・透視投影行列・World-to-Screen・Screen-to-World レイ** をゼロから実装して動かしてみましょう！

👉 **[演習05: MVPパイプラインとカメラ投影の実装](./exercises/ex05-mvp-pipeline/problem.md)**

---

## まとめ

- **MVPパイプライン** は「ローカル →（M）→ ワールド →（V）→ ビュー →（P）→ クリップ →（`/ w`）→ NDC →（Viewport）→ スクリーン」の順に座標を変換する。
- **View行列（LookAt）** はカメラの逆変換 $R_{\text{cam}}^T T(-\text{eye})$ であり、外積で正規直交基底 `f, r, u` を構築する。
- **透視投影行列** は `-z` を `w` にコピーし、続く **透視除算（`/ w`）** によって遠近法（`1 / (-z)` のスケーリング）を実現する。
- 透視投影の深度は $1/z$ で非線形に分布するため、遠景で **Zファイティング** が起きやすい（`near` を大きく保つ、または Reverse-Z で解決する）。
- **Viewport変換** ではY軸の上下反転を忘れずに。逆に `(P @ V)⁻¹` で Near/Far の2点を戻せば、マウスピッキング用の **3Dレイ** が手に入る。

次はいよいよ最終章、**[第6章: ゲーム開発の実践とライブラリへの橋渡し](./06-game-dev-bridge.md)** です。これまでに学んだすべての行列知識を、クォータニオン、スキニング、GLM / DirectXMath / Unity / Unreal といった実戦のコードに結びつけて総仕上げを行いましょう！

[← 第4章へ](./04-inverse-det-and-normals.md) | [目次に戻る](./README.md) | [第6章へ →](./06-game-dev-bridge.md)
$$
