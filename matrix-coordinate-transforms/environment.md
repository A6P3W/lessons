[← 目次に戻る](./README.md) | [第1章へ →](./01-matrix-and-linear-transform.md)

# 環境セットアップガイド（environment.md）

本講座のコード例およびハンズオン演習を実行するための環境構築・動作確認手順です。

---

## 1. 必要な環境・バージョン

| ツール / ライブラリ | 推奨バージョン        | 動作確認済み環境 | 用途                             |
| :------------------ | :-------------------- | :--------------- | :------------------------------- |
| **Python**          | 3.10 以上             | Python 3.12.10   | ハンズオン・演習スクリプトの実行 |
| **NumPy**           | 1.24 以上（2.x 推奨） | NumPy 2.3.5      | ベクトル・行列計算               |

> [!NOTE]
> 追加の描画ライブラリ（Matplotlib 等）や C++ コンパイラは不要です。標準ライブラリと NumPy だけで完結するため、OS（Windows / macOS / Linux）を問わず軽量に動作します。

---

## 2. セットアップ手順

### ステップ 1: Python の確認

ターミナル（Windows は PowerShell、macOS/Linux は Terminal）を開き、Python のバージョンを確認します。

```bash
python --version
```

`Python 3.10.x` 以上（例: `Python 3.12.10`）が表示されればOKです。  
未インストールの場合は、[Python 公式サイト](https://www.python.org/downloads/) または OS のパッケージマネージャ（Windows: `winget install Python.Python.3.12`、macOS: `brew install python@3.12`）でインストールしてください。

### ステップ 2: NumPy のインストール確認

次のコマンドで NumPy がインストールされているか確認します。

```bash
python -c "import numpy as np; print('NumPy:', np.__version__)"
```

`ModuleNotFoundError: No module named 'numpy'` と表示された場合は、以下でインストールしてください（仮想環境 `venv` の利用もおすすめです）。

```bash
# （任意）仮想環境を作成して有効化する場合
python -m venv .venv
# Windows (PowerShell):
.\.venv\Scripts\Activate.ps1
# macOS / Linux:
# source .venv/bin/activate

# NumPy のインストール
pip install numpy
```

---

## 3. 疎通・動作確認テスト

以下のワンライナーを実行して、行列積（`@` 演算子）と逆行列計算が正しく動くことを確認します。

```bash
python -c "import numpy as np; A = np.array([[0, -1], [1, 0]], dtype=float); v = np.array([1.0, 0.0]); print('90度回転:', A @ v)"
```

次のように出力されれば準備完了です！

```text
90度回転: [0. 1.]
```

---

## 4. 演習コードの実行方法

各演習ディレクトリには、問題文（`problem.md`）、解答コード（`solution.py`）、解答解説（`solution_guide.md`）が格納されています。

教材ルートディレクトリ（この `environment.md` があるフォルダ）から、以下のように実行できます。

```bash
# 例: 第1章の演習の解答を実行する
python ./exercises/ex01-linear-transform/solution.py
```

詳しい演習の進め方は [演習ガイド（exercises/README.md）](./exercises/README.md) を参照してください。

---

[← 目次に戻る](./README.md) | [第1章へ →](./01-matrix-and-linear-transform.md)
