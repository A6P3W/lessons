[← 問題文に戻る](./problem.md) | [演習一覧](../README.md) | [第2章へ →](../../02-2d-homogeneous-coords.md)

# 演習01 解答解説: 2D線形変換と非可換性の検証

完全な実行可能コードは [`solution.py`](./solution.py) にあります。ここでは、各課題の着眼点・ステップ解説・よくある落とし穴（Gotchas）を詳しく解説します。

---

## 🔍 解法の着眼点・アプローチ

この演習の核心は、すべて **「2×2行列の1列目＝$\mathbf{i}$ の行き先、2列目＝$\mathbf{j}$ の行き先」** という1点に集約されます。

- **課題1**: 渡された2本のベクトルを **縦（列）に並べる** だけで変換行列が完成する。
- **課題2**: 拡大縮小も回転も、「$\mathbf{i}=[1,0]^T$ と $\mathbf{j}=[0,1]^T$ が変換後にどこへ移るか」をそのまま列に配置すればよい。
- **課題3**: 列ベクトル流儀では **右から左** に適用されるため、「拡大 → 回転」は `R @ S`、「回転 → 拡大」は `S @ R` になる。

---

## 📝 コードのステップ解説

### 課題 1: `matrix_from_basis(i_hat, j_hat)`

```python
def matrix_from_basis(i_hat: np.ndarray, j_hat: np.ndarray) -> np.ndarray:
    i_vec = np.asarray(i_hat, dtype=float)
    j_vec = np.asarray(j_hat, dtype=float)
    if i_vec.shape != (2,) or j_vec.shape != (2,):
        raise ValueError("i_hat と j_hat は長さ2の1次元ベクトルである必要があります。")
    return np.column_stack([i_vec, j_vec])
```

- `np.asarray(..., dtype=float)` を使うことで、呼び出し側が Python のリスト `[2, 1]` や整数配列を渡しても安全に `float64` の NumPy 配列へ統一できます。
- `np.column_stack([i_vec, j_vec])` は、長さ 2 の 1D 配列2本をそれぞれ **列** として横に並べ、shape `(2, 2)` の行列を作ります。
  - `i_hat = [2, 1]`, `j_hat = [-1, 3]` の場合、構築される行列は次のようになります。
    $$
    M = \begin{bmatrix} 2 & -1 \\ 1 & 3 \end{bmatrix}
    $$
- これに `v = [3, 2]` を掛けると、$3\begin{bmatrix}2\\1\end{bmatrix} + 2\begin{bmatrix}-1\\3\end{bmatrix} = \begin{bmatrix}4\\9\end{bmatrix}$ となり、基底の線形結合と完全に一致します。

---

### 課題 2: `scale_2d(sx, sy)` と `rotate_2d(deg)`

```python
def scale_2d(sx: float, sy: float) -> np.ndarray:
    return np.array(
        [
            [sx, 0.0],
            [0.0, sy],
        ],
        dtype=float,
    )


def rotate_2d(deg: float) -> np.ndarray:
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
```

- **`scale_2d`**: 対角成分に倍率を置くだけです。$\mathbf{i} \to [s_x, 0]^T$、$\mathbf{j} \to [0, s_y]^T$ なので、`[[sx, 0], [0, sy]]` になります。
- **`rotate_2d`**:
  1. `np.deg2rad(deg)` で度数法をラジアンへ変換します。
  2. 反時計回りに $\theta$ 回転すると、$\mathbf{i} \to [\cos\theta, \sin\theta]^T$、$\mathbf{j} \to [-\sin\theta, \cos\theta]^T$ となるため、これらを1列目・2列目に並べます。
  3. 実際、`deg = 90.0` のとき `c ≈ 0, s = 1` となり、$\begin{bmatrix}0 & -1\\1 & 0\end{bmatrix}$ となって `[1, 0] → [0, 1]`、`[0, 1] → [-1, 0]` が得られます。

---

### 課題 3: 非可換性の検証（`R @ S @ v` vs `S @ R @ v`）

点 `v = [2, 0]` に対して、`S = scale_2d(2.0, 1.0)` と `R = rotate_2d(90.0)` の適用順序を変えたときの動きを追ってみましょう。

1. **順序A: 拡大 → 回転（`R @ S @ v`）**
   - まず `S` で X座標が 2 倍になる：`[2, 0] → [4, 0]`
   - 次に `R` で反時計回りに 90 度回転する：`[4, 0] → [0, 4]`
   - 合成行列 `R @ S` は次のようになります。
     $$
     R S = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix} \begin{bmatrix} 2 & 0 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} 0 & -1 \\ 2 & 0 \end{bmatrix}
     $$
     1列目が `[0, 2]`（元のX軸が長さ2のまま上を向いた）になっていることがわかります。

2. **順序B: 回転 → 拡大（`S @ R @ v`）**
   - まず `R` で反時計回りに 90 度回転する：`[2, 0] → [0, 2]`
   - 次に `S` で X座標を 2 倍にするが、この時点で X座標は `0` なので変わらず **`[0, 2]`** のまま！
   - 合成行列 `S @ R` は次のようになります。
     $$
     S R = \begin{bmatrix} 2 & 0 \\ 0 & 1 \end{bmatrix} \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix} = \begin{bmatrix} 0 & -2 \\ 1 & 0 \end{bmatrix}
     $$
     2列目が `[-2, 0]`（元のY軸が左を向いたあとにX方向に2倍された）になっています。

ゲーム開発で「キャラクターを先に非均一スケール（横長に伸ばす等）してから回転させる」のと、「先に回転させてからワールドX軸方向に引き伸ばす」のでは見た目がまったく別物（せん断のような歪みが発生する）になる原因が、まさにこの非可換性です。

---

## ⚠️ よくある間違い・注意点（Gotchas）

### 1. `*` と `@` の取り違え

NumPy で `M * v` や `R * S` と書くと、**行列積ではなく要素ごとの掛け算（ブロードキャスト込み）** になってしまいます。エラーが出ずにそれっぽい配列が返ってきてしまうため、気づきにくいバグの温床になります。

- **対策**: 行列積・行列×ベクトルには **必ず `@`** を使う。

### 2. ラジアンと度数の混同

`np.cos(90.0)` は「90度」ではなく **「90ラジアン（約5156度）」** のコサインを計算してしまい、`-0.448...` という謎の値が返ります。

- **対策**: 関数の引数名に `deg` や `rad` と単位を明記し、三角関数に渡す直前で必ず `np.deg2rad(deg)` を挟む。

### 3. 列と行の並べ間違い（`np.array([i_hat, j_hat])` の罠）

`np.array([i_hat, j_hat])` と書くと、`i_hat` が **第1行**、`j_hat` が **第2行** になってしまいます（転置された行列になる）。

- **対策**: 列ベクトル流儀で基底を並べるときは **`np.column_stack([i_hat, j_hat])`** を使う（または `np.array([i_hat, j_hat], dtype=float).T` と明示的に転置する）。

### 4. 浮動小数点誤差による `6.12e-17` 表示

`np.cos(np.deg2rad(90.0))` は厳密な `0.0` ではなく `6.123233995736766e-17` になります。そのため `R90 @ v == [0, 1]` のような厳密比較は偽になり、そのまま `print` すると `6.12e-17` のように見えます。

- **対策**: 出力を見やすくしたいときは **`np.round(x, 6)`** を通し、コード上で数値比較を行う場合は `==` ではなく誤差許容付きの **`np.allclose(a, b)`** を使う。

---

## 🚀 発展チャレンジ（任意）

余裕があれば、次のことも試してみてください。

1. `rotate_2d(30.0) @ rotate_2d(60.0)` の結果と `rotate_2d(90.0)` を出力して一致することを確認してみる（**2D回転同士は可換**であり、角度の足し算になる！）。
2. `rotate_2d(theta) @ rotate_2d(-theta)` が単位行列 `np.eye(2)` になることを確認してみる（逆回転＝逆行列であり、回転行列では転置 `R.T` と一致する）。

[← 問題文に戻る](./problem.md) | [演習一覧](../README.md) | [第2章へ →](../../02-2d-homogeneous-coords.md)
