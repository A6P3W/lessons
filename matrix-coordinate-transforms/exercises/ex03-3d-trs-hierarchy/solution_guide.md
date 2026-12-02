[← 問題文に戻る](./problem.md) | [演習一覧](../README.md) | [第4章へ →](../../04-inverse-det-and-normals.md)

# 演習03 解答解説: 3D座標変換・TRS・親子階層・ジンバルロック

完全な実行可能コードは [solution.py](./solution.py) を参照してください。

---

## 1. 解法の着眼点・アプローチ

この演習では、3Dゲームエンジンの `Transform` コンポーネントとボーン階層（シーングラフ）のコア部分を、外部の3D数学ライブラリに頼らず NumPy だけで組み上げることが狙いです。

- **課題1（基本行列と TRS）**:
  右手系・列ベクトル流儀（`v' = M @ v`）を徹底し、個別の基本変換 `T`, `R`, `S` を独立した `4×4` 行列関数として作ります。合成時は「右から左へ適用される」ことを意識して `T @ R @ S` の順に掛けます。
- **課題2（ロボット腕の親子階層）**:
  各関節のローカル行列は「親から見た自分の相対位置・相対回転」だけで定義します。ワールド行列はルート（胴体）から葉（手先）に向かって **`M_world_child = M_world_parent @ M_local_child`** を順に伝播させるだけで、すべての関節の連動が自動的に成立します。
- **課題3（ジンバルロック）**:
  `R = Ry(yaw) @ Rx(pitch) @ Rz(roll)` に `pitch = 90°` を入れると、行列の積が `yaw - roll` にしか依存しなくなることを、`np.allclose` による一致検証と `pitch = 30°`（非ロック状態）との対比で証明します。

---

## 2. コードのステップ解説

### ステップ1: 3D回転行列と TRS 合成（課題1）

```python
def rotate_y(deg: float) -> np.ndarray:
    rad = np.deg2rad(deg)
    c, s = np.cos(rad), np.sin(rad)
    return np.array(
        [
            [c, 0.0, s, 0.0],
            [0.0, 1.0, 0.0, 0.0],
            [-s, 0.0, c, 0.0],
            [0.0, 0.0, 0.0, 1.0],
        ],
        dtype=np.float64,
    )
```

- `np.deg2rad` で度数法をラジアンへ変換しています。
- `rotate_y` だけ `(0, 2)` 成分が `+s`、`(2, 0)` 成分が `-s` です。`+Z` ベクトル `(0, 0, 1, 1)` に `rotate_y(90)` を掛けると `(1, 0, 0, 1)`（`+X` 方向）へ移ることで、右手系として正しいことを確認できます。
- `trs_matrix` では `R = rotate_z(rz) @ rotate_y(ry) @ rotate_x(rx)` を作ったうえで **`T @ R @ S`** を返します。点 `(1, 0, 0)` に対して `scale=(2, 1, 1)` → `rz=90°` → `translation=(10, 20, 30)` を掛けると、`(1,0,0) → (2,0,0) → (0,2,0) → (10,22,30)` となります。

### ステップ2: シーングラフのワールド行列伝播（課題2）

```python
M_world_body = M_local_body
M_world_shoulder = M_world_body @ M_local_shoulder
M_world_elbow = M_world_shoulder @ M_local_elbow
M_world_hand = M_world_elbow @ M_local_hand
```

- 各関節のワールド位置は、ローカル原点 `(0, 0, 0, 1)` にワールド行列を掛ける（`extract_world_position`）ことで得られます。実はこれは `M_world[:3, 3]`（4列目の平行移動成分）を取り出すことと数学的に同じです。
- **パターンB**（`shoulder_z = +90°`, `elbow_z = 0°`）では、肩の位置 `(1.5, 3.0, 0.0)` は動かず、肩から `+X` 方向に伸びていた上腕（長さ `1.0`）と前腕（長さ `0.8`）がそのまま真上 `+Y` 方向を向くため、肘が `(1.5, 4.0, 0.0)`、手先が `(1.5, 4.8, 0.0)` に移動します。
- **パターンC**（`shoulder_z = +90°`, `elbow_z = -90°`）では、肘で `-90°`（時計回り）に曲がるため、肩の `+90°` と打ち消し合って前腕だけが再び `+X`（右）方向を向き、手先が `(1.5 + 0.8, 4.0, 0.0) = (2.3, 4.0, 0.0)` になります。

### ステップ3: ジンバルロックの検証（課題3）

```python
R_case1 = euler_yxz_matrix(yaw_deg=30.0, pitch_deg=90.0, roll_deg=0.0)
R_case2 = euler_yxz_matrix(yaw_deg=0.0, pitch_deg=90.0, roll_deg=-30.0)
R_case3 = euler_yxz_matrix(yaw_deg=45.0, pitch_deg=90.0, roll_deg=15.0)
assert np.allclose(R_case1, R_case2)
assert np.allclose(R_case1, R_case3)
```

`R = Ry(yaw) @ Rx(90°) @ Rz(roll)` を展開すると、上 `3×3` は次の形になります。

```text
[  cos(yaw - roll)   sin(yaw - roll)   0 ]
[         0                 0         -1 ]
[ -sin(yaw - roll)   cos(yaw - roll)   0 ]
```

3つのケースはいずれも `yaw - roll = 30°` であるため、出力される行列は小数点以下まで完全に一致します。一方、`pitch = 30°` では `yaw` 軸と `roll` 軸が重ならないため、`R_normal1` と `R_normal2` は異なる行列になります。

---

## 3. よくある間違い・注意点（Gotchas）

### ❌ Gotcha 1: Y軸回転の `sin` の符号を `Rx` / `Rz` と同じにしてしまう

`rotate_y` を `[[c, 0, -s, 0], [0, 1, 0, 0], [s, 0, c, 0], [0, 0, 0, 1]]` と書いてしまうと、**Y軸まわりだけ回転方向が逆（左手系）** になります。

- **対策**: 必ず単位ベクトルへの適用テスト（`rotate_y(90) @ [0, 0, 1, 1] == [1, 0, 0, 1]`）をアサーションに入れて検証する癖をつけましょう。

### ❌ Gotcha 2: TRS の掛け算順序を `S @ R @ T` にしてしまう

「Scale → Rotate → Translate の順だから左から `S @ R @ T`」と書いてしまうのは最も多いミスです。
列ベクトル流儀（`M @ v`）では右側から先に掛かるため、`S @ R @ T @ v` だと **先に平行移動してから回転・スケール** が起きてしまいます（実際、`solution.py` の課題1で `(1, 0, 0)` に `S @ R @ T` を掛けると、`[10, 22, 30]` ではなく `[-40, 11, 30]` という全く別世界の座標に飛んでしまいます）。

- **対策**: 「**右が先、左が後**」なので、必ず **`T @ R @ S`** と書くこと。

### ❌ Gotcha 3: 親子階層の掛け算を左右逆にしてしまう（`M_local_child @ M_world_parent`）

親子の掛け算を `M_local_child @ M_world_parent` と逆にすると、親の回転が子のローカル位置に効かなくなり、「肩を回しても肘が肩のまわりを回らず、ワールド原点まわりにおかしく動く」といったバグが発生します。

- **対策**: 頂点 `v_child` に近い側（右側）に `M_local_child`、ワールドに近い側（左側）に `M_world_parent` を置くと覚えましょう（`M_world_parent @ M_local_child @ v_child`）。

### ❌ Gotcha 4: `pitch = 90°` でジンバルロックの符号を `+30°` にしてしまう

`Ry(yaw) @ Rx(+90°) @ Rz(roll)` の場合は **`yaw - roll`** が一定になるため、`(yaw=30, roll=0)` と一致するのは `(yaw=0, roll=-30)` です（`+30` ではありません）。なお、`pitch = -90°` の場合は逆に **`yaw + roll`** が一定になります。

---

[← 問題文に戻る](./problem.md) | [演習一覧](../README.md) | [第4章へ →](../../04-inverse-det-and-normals.md)
