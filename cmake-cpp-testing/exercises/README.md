# ハンズオン演習一覧 (Exercises)

[コース目次に戻る](../README.md)

本ディレクトリには、各章に対応したハンズオン演習課題が含まれています。  
各演習ディレクトリは独立した CMake プロジェクトとなっており、それぞれ単体でビルド・テストを実行できます。

---

## 演習一覧

| ディレクトリ                                                                    | タイトル                               | 主な学習テーマ                                                                   |
| :------------------------------------------------------------------------------ | :------------------------------------- | :------------------------------------------------------------------------------- |
| **[ex01-ctest-basics](./ex01-ctest-basics/problem.md)**                         | CTest による基本テストの作成           | 終了コード判定、`enable_testing()`, `add_test()`, 境界値・例外テスト             |
| **[ex02-googletest-assertions](./ex02-googletest-assertions/problem.md)**       | GoogleTest アサーション実践            | `FetchContent`, `EXPECT_*` vs `ASSERT_*`, `EXPECT_THROW`, `gtest_discover_tests` |
| **[ex03-fixtures-and-param-tests](./ex03-fixtures-and-param-tests/problem.md)** | フィクスチャとパラメータ化テストの実装 | ライブラリ分離設計, `TEST_F` (SetUp/TearDown), `TEST_P` (テーブル駆動テスト)     |
| **[ex04-mocking-dependencies](./ex04-mocking-dependencies/problem.md)**         | モックによる外部依存の切り離し         | 依存性注入(DI), `MOCK_METHOD`, `EXPECT_CALL`, `Times(0)`, 例外シミュレーション   |
| **[ex05-comprehensive-project](./ex05-comprehensive-project/problem.md)**       | 銀行口座 & 送金管理システムのテスト    | 総合ミニプロジェクト（状態検証、振る舞い検証、モック、不変条件の保護）           |

---

## 各演習のディレクトリ構成

各演習フォルダは以下のように統一された構成になっています：

```text
exXX-<title>/
├── CMakeLists.txt          # CMake ビルド定義
├── problem.md              # 演習課題の問題文・要件
├── solution.cpp            # 完全な解答コード
├── solution_guide.md       # 解法の着眼点・解説・注意点 (Gotchas)
├── src/                    # テスト対象のプロダクトコード
└── tests/                  # 受講者が編集するテストコード
```

各演習の詳しい進め方については、それぞれの `problem.md` を参照してください。
