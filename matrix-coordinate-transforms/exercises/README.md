[← コース目次に戻る](../README.md) | [環境セットアップ](../environment.md)

# ハンズオン演習ガイド

各章で学んだ行列の概念を、実際に Python（NumPy）でコードを書いて体感するための演習一覧です。

---

## 📋 演習一覧

|   演習   |                    対応章                     | テーマ                                             |                       問題                       |                     解答コード                     |                              解説                              |
| :------: | :-------------------------------------------: | :------------------------------------------------- | :----------------------------------------------: | :------------------------------------------------: | :------------------------------------------------------------: |
| **ex01** | [第1章](../01-matrix-and-linear-transform.md) | 基底ベクトルから変換行列を構築・積の順序検証       | [problem.md](./ex01-linear-transform/problem.md) | [solution.py](./ex01-linear-transform/solution.py) | [solution_guide.md](./ex01-linear-transform/solution_guide.md) |
| **ex02** |    [第2章](../02-2d-homogeneous-coords.md)    | 2D同次座標によるピボット回転と親子階層変換         |    [problem.md](./ex02-2d-affine/problem.md)     |    [solution.py](./ex02-2d-affine/solution.py)     |    [solution_guide.md](./ex02-2d-affine/solution_guide.md)     |
| **ex03** |    [第3章](../03-3d-trs-and-hierarchy.md)     | 3Dロボット腕のボーン階層計算とジンバルロック再現   | [problem.md](./ex03-3d-trs-hierarchy/problem.md) | [solution.py](./ex03-3d-trs-hierarchy/solution.py) | [solution_guide.md](./ex03-3d-trs-hierarchy/solution_guide.md) |
| **ex04** |   [第4章](../04-inverse-det-and-normals.md)   | 逆変換による前方視野判定と非一様スケールの法線変換 |  [problem.md](./ex04-inverse-normal/problem.md)  |  [solution.py](./ex04-inverse-normal/solution.py)  |  [solution_guide.md](./ex04-inverse-normal/solution_guide.md)  |
| **ex05** |   [第5章](../05-camera-and-mvp-pipeline.md)   | LookAt・透視投影・MVPパイプラインとWorld-to-Screen |   [problem.md](./ex05-mvp-pipeline/problem.md)   |   [solution.py](./ex05-mvp-pipeline/solution.py)   |   [solution_guide.md](./ex05-mvp-pipeline/solution_guide.md)   |
| **ex06** |       [第6章](../06-game-dev-bridge.md)       | 総合演習：スキニング・頭上UI投影・フラスタム判定   |  [problem.md](./ex06-game-scenarios/problem.md)  |  [solution.py](./ex06-game-scenarios/solution.py)  |  [solution_guide.md](./ex06-game-scenarios/solution_guide.md)  |

---

## 💻 取り組み方

1. 各章を読み終えたら、対応する `problem.md` を開きます。
2. 自分の作業用スクリプト（例: `my_ex01.py`）を作成し、問題文の要件・テストケースを満たすように実装します。
3. 実行して結果を確認します。浮動小数点の比較には `np.allclose(a, b, atol=1e-6)` を使うと便利です。
4. 完了後（または詰まったとき）に `solution_guide.md` と `solution.py` を確認し、アプローチや「よくある間違い（Gotchas）」を振り返りましょう。

```bash
# 解答コードの実行例（教材ルートディレクトリから）
python ./exercises/ex01-linear-transform/solution.py
python ./exercises/ex02-2d-affine/solution.py
python ./exercises/ex03-3d-trs-hierarchy/solution.py
python ./exercises/ex04-inverse-normal/solution.py
python ./exercises/ex05-mvp-pipeline/solution.py
python ./exercises/ex06-game-scenarios/solution.py
```

---

[← コース目次に戻る](../README.md)
