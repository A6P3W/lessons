# 第5章: 実践運用: テスト効率化・カバレッジ・CI

[← 第4章へ](./04-googlemock-and-di.md) | [目次に戻る](./README.md)

---

## 1. CTest の実務運用テクニック

これまでの章で CTest を使ってテストを実行してきましたが、実務の現場では何百〜何千ものテストケースが存在します。  
ここでは、開発を高速化するための CTest コマンドテクニックを紹介します。

### よく使うコマンドライン引数

```bash
# 1. 失敗したテストの詳細だけを表示する（普段の開発では常時推奨）
ctest --test-dir build --output-on-failure

# 2. 特定のテストだけを絞り込んで実行する (-R 正規表現)
# 例: "WeatherStation" を含むテストだけを実行
ctest --test-dir build -R WeatherStation --output-on-failure

# 3. 特定のテストを除外して実行する (-E 正規表現)
# 例: 時間のかかる "Slow" テストを除外
ctest --test-dir build -E Slow --output-on-failure

# 4. 並列実行でテスト時間を劇的に短縮する (-j プロセス数)
ctest --test-dir build -j 8

# 5. 不安定なテスト (Flaky Test) の炙り出し (--repeat-until-fail 回数)
# 競合状態やタイミングバグがないか、テストを10回連続で繰り返し実行する
ctest --test-dir build --repeat-until-fail 10
```

---

## 2. コードカバレッジ（網羅率）の基礎

テストコードが増えてくると、「自分たちが書いたテストはプロダクトコードのどれくらいを網羅できているのか？」を可視化したくなります。この指標を **コードカバレッジ (Code Coverage)** と呼びます。

### 主なカバレッジの種類

1. **行カバレッジ (Line / Statement Coverage)**:
   ソースコードの各行が少なくとも1回実行されたかの割合。
2. **分岐カバレッジ (Branch Coverage)**:
   `if (x > 0 && y > 0)` などの条件分岐において、真（True）と偽（False）の両方の経路が実行されたかの割合。

> [!WARNING]
> **「カバレッジ 100%」の落とし穴**:
> カバレッジは「その行が通過したか」を測るだけであり、「適切なアサーションが書かれているか」「意図した値が検証されているか」は保証しません。  
> カバレッジの数値自体を目的にするのではなく、「テストされていない未考慮の境界分岐を見つけるための健康診断ツール」として使うのが健全な運用です。

### CMake でのカバレッジビルド設定 (GCC / Clang)

GCC や Clang では、コンパイル・リンクオプションに `--coverage` を付与することで、テスト実行時に `.gcda` / `.gcno` プロファイルを出力できます。

```cmake
# カバレッジ測定用のビルドオプション
if(CMAKE_CXX_COMPILER_ID MATCHES "GNU|Clang")
    set(CMAKE_CXX_FLAGS_DEBUG "${CMAKE_CXX_FLAGS_DEBUG} -O0 -g --coverage")
    set(CMAKE_EXE_LINKER_FLAGS_DEBUG "${CMAKE_EXE_LINKER_FLAGS_DEBUG} --coverage")
endif()
```

テスト実行後、`gcov` や `lcov`、`genhtml` などのツールを用いることで、ブラウザで見られるHTMLレポートを生成できます。

---

## 3. CI/CD (GitHub Actions) での自動テスト化

テストコードの真価は、**「プルリクエスト（PR）を作成した瞬間にクラウド上で自動実行され、バグがあればマージを阻止する」** という自動化ライン（CI: Continuous Integration）に組み込んで初めて100%発揮されます。

以下は、CMake + GoogleTest を自動実行する標準的な GitHub Actions のワークフロー例です：

```yaml
name: C++ CMake CI

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  build-and-test:
    runs-on: ubuntu-latest # または windows-latest

    steps:
      - uses: actions/checkout@v4

      - name: Configure CMake
        run: cmake -B build -DCMAKE_BUILD_TYPE=Release

      - name: Build
        run: cmake --build build --config Release

      - name: Run CTest
        run: ctest --test-dir build -C Release --output-on-failure
```

このワークフローをリポジトリの `.github/workflows/ci.yml` に置いておくだけで、チームメンバー全員が安全にコードを変更できるようになります。

---

## 4. 総合演習 (ex05): 銀行口座 & 送金管理システム

これまでに学んだすべての知識を統合する総仕上げの演習です！

- **対象ドメイン**: 銀行口座（`BankAccount`）と送金・監査サービス（`BankService`）
- **活用する技術**:
  - CMake + GTest + gMock + CTest の完全なプロジェクト構成
  - クラス内部状態と不変条件のテスト
  - 例外テスト（残高不足、不正金額）
  - Test Fixture による口座の共通初期化
  - モック（監査ロガー `IAuditLogger`）を使った送金履歴の記録検証

👉 **[総合演習 ex05: 銀行口座 & 送金管理システムのテスト](./exercises/ex05-comprehensive-project/problem.md)**

---

[← 第4章へ](./04-googlemock-and-di.md) | [目次に戻る](./README.md)
