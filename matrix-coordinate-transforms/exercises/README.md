[← コース目次に戻る](../README.md) | [環境セットアップ](../environment.md)

# ハンズオン演習ガイド

各章で学んだ行列の概念を、実際に Python（NumPy）で計算・実行しながら体感するための演習一覧です。

> [!TIP]
> **行列の計算だけに集中して、試しながら学べる形式になっています！**
> 各演習の **`starter.py`** には `task1()`〜`task3()` の枠組みと、見出し・ラベル付きの `print` があらかじめ用意されています。`_todo()` を自分の計算式に書き換えて実行し、`problem.md` の **出力例** と比べて確認してください。
> 未実装の箇所があっても `(未実装)` と表示されて他の課題を実行でき、特定の課題だけ見たい場合はファイル末尾の `tasks` リストで不要な課題をコメントアウトできます。

---

## 📋 演習一覧

|   演習   |                    対応章                     | テーマ                                             |                       問題                       |                    スターター                    |                     解答コード                     |                              解説                              |
| :------: | :-------------------------------------------: | :------------------------------------------------- | :----------------------------------------------: | :----------------------------------------------: | :------------------------------------------------: | :------------------------------------------------------------: |
| **ex01** | [第1章](../01-matrix-and-linear-transform.md) | 基底ベクトルから変換行列を構築・積の順序検証       | [problem.md](./ex01-linear-transform/problem.md) | [starter.py](./ex01-linear-transform/starter.py) | [solution.py](./ex01-linear-transform/solution.py) | [solution_guide.md](./ex01-linear-transform/solution_guide.md) |
| **ex02** |    [第2章](../02-2d-homogeneous-coords.md)    | 2D同次座標によるピボット回転と親子階層変換         |    [problem.md](./ex02-2d-affine/problem.md)     |    [starter.py](./ex02-2d-affine/starter.py)     |    [solution.py](./ex02-2d-affine/solution.py)     |    [solution_guide.md](./ex02-2d-affine/solution_guide.md)     |
| **ex03** |    [第3章](../03-3d-trs-and-hierarchy.md)     | 3Dロボット腕のボーン階層計算とジンバルロック再現   | [problem.md](./ex03-3d-trs-hierarchy/problem.md) | [starter.py](./ex03-3d-trs-hierarchy/starter.py) | [solution.py](./ex03-3d-trs-hierarchy/solution.py) | [solution_guide.md](./ex03-3d-trs-hierarchy/solution_guide.md) |
| **ex04** |   [第4章](../04-inverse-det-and-normals.md)   | 逆変換による前方視野判定と非一様スケールの法線変換 |  [problem.md](./ex04-inverse-normal/problem.md)  |  [starter.py](./ex04-inverse-normal/starter.py)  |  [solution.py](./ex04-inverse-normal/solution.py)  |  [solution_guide.md](./ex04-inverse-normal/solution_guide.md)  |
| **ex05** |   [第5章](../05-camera-and-mvp-pipeline.md)   | LookAt・透視投影・MVPパイプラインとWorld-to-Screen |   [problem.md](./ex05-mvp-pipeline/problem.md)   |   [starter.py](./ex05-mvp-pipeline/starter.py)   |   [solution.py](./ex05-mvp-pipeline/solution.py)   |   [solution_guide.md](./ex05-mvp-pipeline/solution_guide.md)   |
| **ex06** |       [第6章](../06-game-dev-bridge.md)       | 総合演習：スキニング・頭上UI投影・フラスタム判定   |  [problem.md](./ex06-game-scenarios/problem.md)  |  [starter.py](./ex06-game-scenarios/starter.py)  |  [solution.py](./ex06-game-scenarios/solution.py)  |  [solution_guide.md](./ex06-game-scenarios/solution_guide.md)  |

---

## 🧰 この講座で使う NumPy 記法（5つだけ早見表）

本講座の演習で使う NumPy 記法は、実質この5つだけです（各 `problem.md` にも必要なものだけ抜粋してあります）。

| やりたいこと                | 書き方                                                  | C++（GLM）感覚での対応                                 |
| :-------------------------- | :------------------------------------------------------ | :----------------------------------------------------- |
| **1. 行列・ベクトルを作る** | `np.array([[a, b], [c, d]])`                            | `glm::mat2` / `glm::vec2`                              |
| **2. 行列の掛け算**         | `A @ B` / `M @ v`                                       | `A * B` / `M * v`（Python では `*` ではなく **`@`**）  |
| **3. 転置・逆行列・行列式** | `M.T` / `np.linalg.inv(M)` / `np.linalg.det(M)`         | `glm::transpose` / `glm::inverse` / `glm::determinant` |
| **4. 角度変換・三角関数**   | `rad = np.deg2rad(deg)` / `np.cos(rad)`, `np.sin(rad)`  | `glm::radians` / `std::cos`, `std::sin`                |
| **5. 内積・外積・長さ**     | `np.dot(a, b)` / `np.cross(a, b)` / `np.linalg.norm(v)` | `glm::dot` / `glm::cross` / `glm::length`              |

---

## 💻 取り組み方

1. 各章を読み終えたら、対応する `problem.md` を開きます。
2. 同じフォルダの **`starter.py`** を開き、`task1()`〜`task3()` の `_todo()` を自分の計算式に書き換えます。
3. 実行して、`problem.md` の **出力例** と一致するか確認します（角度やベクトルを自由に書き換えて挙動を試すこともできます）。
4. 完了後（または詰まったとき）に `solution_guide.md` と `solution.py` を確認しましょう。

```bash
# 実行例（教材ルートディレクトリから）
python ./exercises/ex01-linear-transform/starter.py
python ./exercises/ex01-linear-transform/solution.py
```

---

[← コース目次に戻る](../README.md)
