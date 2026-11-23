# 第2章: GoogleTest (GTest) 入門とCMake統合

[← 第1章へ](./01-why-testing-and-ctest.md) | [目次に戻る](./README.md) | [第3章へ →](./03-testable-design-and-fixtures.md)

---

## 1. GoogleTest (GTest) とは？

**GoogleTest** は、Google 社が開発しオープンソースとして公開されている、C++ 向けテストフレームワークの事実上の世界標準です。

### 自作テストや assert() に対する圧倒的なメリット

1. **詳細な失敗情報の自動出力**:
   テストが失敗した際、「期待値（Expected）」「実際値（Actual）」、ファイル名、行番号を人間が読みやすい形式で自動整形して出力します。
2. **テストの独立性**:
   1つのテストケースが失敗しても、プロセス全体を落とさずに残りのテストケースをすべて実行し、最終レポートを集計します。
3. **豊富なアサーションマクロ**:
   等値比較、浮動小数点の許容誤差比較、文字列比較、例外スローの検証などがマクロ1行で記述できます。
4. **テストスイートの自動検出**:
   テストケースを登録するテーブルを手書きする必要がなく、マクロを書くだけで実行エンジンが自動認識します。

---

## 2. CMake への導入: `FetchContent` による自動ダウンロード

C++ で外部ライブラリを導入する方法にはいくつかありますが、モダン CMake (3.11+) では **`FetchContent`** を使うのが最も移植性が高くおすすめです。  
PCにGoogleTestをあらかじめインストールしておく必要がなく、CMakeの構成時（Configure時）にGitHubから指定バージョンを自動取得して自プロジェクトの一部としてビルドします。

### `CMakeLists.txt` での書き方

```cmake
cmake_minimum_required(VERSION 3.20)
project(GoogleTestExample LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# 1. CTest を有効化
enable_testing()

# 2. FetchContent モジュールの読み込み
include(FetchContent)

# 3. GoogleTest のリポジトリとコミットタグを指定
FetchContent_Declare(
    googletest
    GIT_REPOSITORY https://github.com/google/googletest.git
    GIT_TAG        v1.14.0 # 安定板のタグを指定
)

# Windows環境でランタイムライブラリ (/MD vs /MT) の競合を防ぐオプション設定
set(gtest_force_shared_crt ON CACHE BOOL "" FORCE)

# 4. ダウンロードとプロジェクトへの取り込み
FetchContent_MakeAvailable(googletest)

# 5. テスト対象ライブラリ
add_library(my_library STATIC src/my_library.cpp)
target_include_directories(my_library PUBLIC src)

# 6. テスト実行バイナリの定義
add_executable(my_tests tests/test_main.cpp)
target_link_libraries(my_tests PRIVATE
    my_library
    GTest::gtest_main # main() 関数を内包したGTestターゲット
)

# 7. CTest と GoogleTest を連携させる（最重要！）
include(GoogleTest)
gtest_discover_tests(my_tests)
```

> [!TIP]
> **`GTest::gtest` vs `GTest::gtest_main`**
>
> - `GTest::gtest`: テスト実行用の `main()` 関数を自分で書きたい場合（設定のカスタマイズ等）。
> - `GTest::gtest_main`: 標準の `main()` が自動提供されるため、テストコード側で `int main()` を書く必要がありません。通常はこちらを使用します。

---

## 3. `gtest_discover_tests()` の威力

第1章では `add_test(NAME ... COMMAND ...)` を使いましたが、GoogleTestを使う場合は **`gtest_discover_tests(my_tests)`** を使うのが鉄則です。

- **`add_test` の場合**: テストバイナリ全体で「1個のテスト」としてCTestに登録されます。どれか1つのアサーションが落ちるとバイナリ全体が FAIL になります。
- **`gtest_discover_tests` の場合**: CMakeがビルド後にテストバイナリを精査し、コード内に書かれた `TEST(...)` を1つずつ個別のCTest項目として自動登録します！

これにより、CTestのサマリーで「どのテストケースが通って、どのテストケースが落ちたのか」が一目瞭然になります。

---

## 4. GoogleTest の基本文法とアサーション

### テストの書き方: `TEST(SuiteName, TestName)`

テストコードは `TEST` マクロを使って定義します：

```cpp
#include <gtest/gtest.h>
#include "my_math.h"

// TEST(テストスイート名, 個別テスト名)
TEST(MathTest, AddsZero) {
    EXPECT_EQ(my_math::add(5, 0), 5);
}

TEST(MathTest, AddsNegativeNumbers) {
    EXPECT_EQ(my_math::add(-3, -7), -10);
}
```

### EXPECT_* と ASSERT_* の決定的な違い

GoogleTest のアサーションにはすべて `EXPECT_` で始まるものと `ASSERT_` で始まるものの2系統が存在します。

| マクロ系統                    | 失敗時の挙動                                                                         | 使い分けの指針                                                                                            |
| :---------------------------- | :----------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------- |
| **`EXPECT_*`**<br>(Non-fatal) | 失敗を記録するが、**そのテスト関数の次の行以降の処理を続行する**。                   | **原則としてこちらを優先**。1回のテスト実行で「何と何が失敗しているか」をできるだけ多く確認できるため。   |
| **`ASSERT_*`**<br>(Fatal)     | 失敗した瞬間に**そのテスト関数から即座に `return` する**（以降の行は実行されない）。 | ポインタの `nullptr` チェックなど、**失敗したら後続の処理でクラッシュ（セグフォ等）を起こす場合**に使用。 |

```cpp
TEST(PointerTest, ValidateData) {
    int* ptr = get_resource();

    // ptr が nullptr の場合、後続の *ptr 参照でセグフォを起こすため ASSERT を使う
    ASSERT_NE(ptr, nullptr);

    // ここに到達した時点で ptr は非ヌルが保証されるので安全に EXPECT を使える
    EXPECT_EQ(*ptr, 42);
}
```

### よく使うアサーション一覧

#### 1. 等値・比較

- `EXPECT_EQ(val1, val2)` / `EXPECT_NE(val1, val2)`: `val1 == val2`, `val1 != val2`
- `EXPECT_LT(val1, val2)` / `EXPECT_LE(val1, val2)`: `<`, `<=`
- `EXPECT_GT(val1, val2)` / `EXPECT_GE(val1, val2)`: `>`, `>=`

#### 2. 真偽値

- `EXPECT_TRUE(condition)` / `EXPECT_FALSE(condition)`

#### 3. 浮動小数点数（重要！）

浮動小数点数は丸め誤差が発生するため、`EXPECT_EQ` で比較してはいけません。

- `EXPECT_FLOAT_EQ(val1, val2)` / `EXPECT_DOUBLE_EQ(val1, val2)`: ほぼ等しい（4 ULP以内）
- `EXPECT_NEAR(val1, val2, abs_error)`: 指定した絶対誤差 `abs_error` 以内

```cpp
// 0.1 + 0.2 は 0.30000000000000004 になるため EXPECT_EQ では落ちる
EXPECT_NEAR(0.1 + 0.2, 0.3, 1e-9); // 合格する
```

#### 4. 文字列比較 (C文字列: `const char*`)

`std::string` は `EXPECT_EQ` で比較できますが、`const char*` はポインタアドレスの比較になってしまうため専用マクロを使います。

- `EXPECT_STREQ(str1, str2)` / `EXPECT_STRNE(str1, str2)`: 大小文字を区別
- `EXPECT_STRCASEEQ(str1, str2)`: 大小文字を区別しない

#### 5. 例外スローの検証

第1章のように自前で `try-catch` を書く必要はありません。

- `EXPECT_THROW(statement, exception_type)`: 指定した例外が投げられること
- `EXPECT_NO_THROW(statement)`: いかなる例外も投げられないこと

```cpp
EXPECT_THROW(math_utils::factorial(-1), std::invalid_argument);
EXPECT_NO_THROW(math_utils::factorial(5));
```

#### 6. カスタム失敗メッセージ

すべてのアサーションは `<<` 演算子でメッセージを追加できます：

```cpp
EXPECT_EQ(result, expected) << "Failed when input value was: " << input_val;
```

---

## 5. ハンズオン演習 (ex02)

GoogleTestの各種アサーションを活用し、文字列ユーティリティクラスの包括的な単体テストを作成しましょう！

👉 **[演習 ex02: GoogleTest アサーション実践](./exercises/ex02-googletest-assertions/problem.md)**

---

[← 第1章へ](./01-why-testing-and-ctest.md) | [目次に戻る](./README.md) | [第3章へ進む →](./03-testable-design-and-fixtures.md)
