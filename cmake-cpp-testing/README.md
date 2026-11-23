# CMake + C++ テストコード実践入門コース

C++とCMakeの実務経験者を対象とした、テストコードの思想・設計手法・自動化の本格網羅コースです。  
「なぜテストを書くのか」という根本思想から、CMake標準の **CTest**、業界標準の **GoogleTest (GTest)** / **GoogleMock (gMock)**、テスト容易性を高めるアーキテクチャ設計、CI自動化・カバレッジまでを動くコードで体系的に習得します。

---

## 🎯 本コースのゴール

1. **テストコードの価値を理解し、日常の開発でテスト駆動・テストファーストの恩恵を受けられるようになる**
2. **CMakeプロジェクトにおける標準的なテスト構成（FetchContent, CTest, GTest）を自力で構築できるようになる**
3. **正常系だけでなく、境界値・異常系・状態変化・外部依存（モック）を考慮した高品質なテストコードを設計・実装できるようになる**

---

## 📚 カリキュラム構成

| 章                                                     | タイトル                                      | 概要                                                                                          | 演習課題                                                                       |
| :----------------------------------------------------- | :-------------------------------------------- | :-------------------------------------------------------------------------------------------- | :----------------------------------------------------------------------------- |
| **[第1章](./01-why-testing-and-ctest.md)**             | **テストコードの思想 & CMake/CTest 最小構成** | テストの本質的価値（リグレッション防止・仕様化・心理的安全性）、終了コード判定、CTest最小構成 | [ex01: CTest基礎](./exercises/ex01-ctest-basics/problem.md)                    |
| **[第2章](./02-googletest-basics.md)**                 | **GoogleTest (GTest) 入門とCMake統合**        | GTestの導入（FetchContent）、`EXPECT_*` と `ASSERT_*`、正常系・境界値・異常系テスト           | [ex02: GTestアサーション](./exercises/ex02-googletest-assertions/problem.md)   |
| **[第3章](./03-testable-design-and-fixtures.md)**      | **テストしやすいCMake設計 & フィクスチャ**    | ライブラリ分離設計、`TEST_F`（SetUp/TearDown）、パラメータ化テスト（`TEST_P`）                | [ex03: フィクスチャ演習](./exercises/ex03-fixtures-and-param-tests/problem.md) |
| **[第4章](./04-googlemock-and-di.md)**                 | **GoogleMock (gMock) による外部依存の分離**   | 依存性注入（DI）、インターフェース設計、`MOCK_METHOD` と `EXPECT_CALL` による振る舞い検証     | [ex04: モック演習](./exercises/ex04-mocking-dependencies/problem.md)           |
| **[第5章](./05-practical-operations-and-coverage.md)** | **実践運用: テスト効率化・カバレッジ・CI**    | CTestコマンド実践、コードカバレッジ（gcov/lcov）、CI自動テスト設計、総合ミニプロジェクト      | [ex05: 総合課題](./exercises/ex05-comprehensive-project/problem.md)            |

---

## 🛠️ 環境の準備

受講前に [環境手順書 (environment.md)](./environment.md) を確認してください。  
CMake、C++コンパイラ（GCC/Clang/MSVC）、Ninja または Make がインストールされていれば、追加のツールインストールなしですぐに始められます。

---

## 🚀 学習の進め方

1. **各章の解説を読む**: 概念・思想・CMake設定の書き方を理解します。
2. **コード例を実行する**: 付属のコード例をビルド・実行して動作を確かめます。
3. **演習課題（exercises）に挑戦する**: 各章に対応する演習ディレクトリで問題を解きます。
4. **解答・解説を確認する**: `solution.cpp` および `solution_guide.md` と照らし合わせ、テスト設計の着眼点を学びます。

それでは、**[第1章: テストコードの思想 & CMake/CTest 最小構成](./01-why-testing-and-ctest.md)** からスタートしましょう！
