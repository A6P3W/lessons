# 第3章: テストしやすいCMake設計 & フィクスチャ

[← 第2章へ](./02-googletest-basics.md) | [目次に戻る](./README.md) | [第4章へ →](./04-googlemock-and-di.md)

---

## 1. テストしやすい CMake プロジェクト設計

テストコードを導入しようとしたとき、初心者が最も最初につまずくのが **「CMakeのターゲット設計」** です。

### よくあるアンチパターン: `main()` を含む実行ファイルにテストを書こうとする

```cmake
# ❌ アンチパターン: アプリ本体に main() があるため、テストバイナリとシンボル重複でリンクエラーになる
add_executable(my_app src/main.cpp src/core_logic.cpp)
add_executable(my_tests tests/test.cpp src/core_logic.cpp) # ソースの二重コンパイルが発生
```

### ベストプラクティス: コアロジックのライブラリ化

実務における最も標準的でクリーンな構造は、**ビジネスロジックを静的ライブラリ (`STATIC`) に切り出し、アプリ本体とテストの両方からリンクする構成** です。

```
my_project/
├── CMakeLists.txt              # ルートCMake
├── src/
│   ├── CMakeLists.txt          # ライブラリと本体アプリの定義
│   ├── main.cpp                # 最小限のエントリポイント（引数解析とライブラリ呼び出しのみ）
│   ├── core/
│   │   ├── engine.h
│   │   └── engine.cpp
├── tests/
│   ├── CMakeLists.txt          # テスト専用の定義
│   └── test_engine.cpp
```

#### ルート `CMakeLists.txt`

```cmake
cmake_minimum_required(VERSION 3.20)
project(MyAwesomeProject LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# プロジェクト本体
add_subdirectory(src)

# テストを有効化するかどうか（オプション化しておくと外部から利用された時に軽量）
option(BUILD_TESTING "Build the testing tree." ON)
if(BUILD_TESTING)
    enable_testing()
    add_subdirectory(tests)
endif()
```

#### `src/CMakeLists.txt`

```cmake
# 1. コアロジックをライブラリ化
add_library(app_core STATIC
    core/engine.cpp
    core/engine.h
)
target_include_directories(app_core PUBLIC ${CMAKE_CURRENT_SOURCE_DIR})

# 2. アプリケーション本体はライブラリをリンクするだけ
add_executable(my_app main.cpp)
target_link_libraries(my_app PRIVATE app_core)
```

#### `tests/CMakeLists.txt`

```cmake
include(FetchContent)
FetchContent_Declare(
    googletest
    GIT_REPOSITORY https://github.com/google/googletest.git
    GIT_TAG        v1.14.0
)
FetchContent_MakeAvailable(googletest)

add_executable(unit_tests test_engine.cpp)
target_link_libraries(unit_tests PRIVATE
    app_core            # コアライブラリをリンク
    GTest::gtest_main
)

include(GoogleTest)
gtest_discover_tests(unit_tests)
```

この構成にすることで、コードの二重コンパイルを防ぎつつ、ビルド時間を短縮し、テストコードからプロダクトコードの全機能を安全に利用できます。

---

## 2. テストの構造化: Test Fixtures（`TEST_F`）

テスト対象がクラスや複雑なデータ構造になると、「テストを実行する前に必ずインスタンスを生成し、初期データをロードし、終わったら解放する」といった共通の前処理・後処理が発生します。

これを各テストケースに毎回コピペしていると、テストコード自体のメンテナンス性が著しく低下します。

そこで使用するのが **Test Fixtures（テストフィクスチャ）** です。

### フィクスチャクラスの書き方

`::testing::Test` を継承したクラスを作成し、`SetUp()` や `TearDown()` をオーバーライドします。

```cpp
#include <gtest/gtest.h>
#include "database.h"

class DatabaseTest : public ::testing::Test {
protected:
    // 各テストケースの実行直前に自動的に呼ばれる
    void SetUp() override {
        db_ = std::make_unique<Database>();
        db_->connect("memory://test");
        db_->execute("CREATE TABLE users (id INT, name TEXT);");
    }

    // 各テストケースの実行直後に自動的に呼ばれる
    void TearDown() override {
        db_->disconnect();
    }

    std::unique_ptr<Database> db_; // テストからアクセスできるメンバ
};
```

### `TEST_F` マクロの使い方

フィクスチャを使用する場合は、`TEST` の代わりに **`TEST_F`**（FはFixtureの頭文字）を使います。第1引数には**定義したクラス名**を指定します。

```cpp
// TEST_F(フィクスチャクラス名, テスト名)
TEST_F(DatabaseTest, InsertAndRetrieve) {
    db_->execute("INSERT INTO users VALUES (1, 'Alice');");
    auto user = db_->find_user(1);

    ASSERT_TRUE(user.has_value());
    EXPECT_EQ(user->name, "Alice");
}

TEST_F(DatabaseTest, ReturnsNullForNonExistentUser) {
    auto user = db_->find_user(999);
    EXPECT_FALSE(user.has_value());
}
```

> [!IMPORTANT]
> **テストの完全な独立性**:
> GoogleTest は各 `TEST_F` を実行するたびに、**フィクスチャオブジェクトを新しく `new` し、`SetUp()` を呼び、テストを実行し、`TearDown()` を呼び、最後に破棄** します。  
> したがって、あるテストでメンバ変数を書き換えても、次のテストには一切影響を与えません（テスト間の状態汚染が起きない設計）。

---

## 3. パラメータ化テスト: `TEST_P`（Parameterized Tests）

「入力値と期待値のペアが10通りある」といった場合、`EXPECT_EQ` を10行並べるか、ループで回すのは好ましくありません（どこで落ちたか分かりにくく、1箇所で止まるため）。

GoogleTest の **パラメータ化テスト** を使えば、テストロジックは1つだけ書き、テストデータだけを外部から配列のように注入してCTestに10個の独立したテストとして実行させることができます。

### パラメータ化テストの書き方

```cpp
#include <gtest/gtest.h>

// テストパラメータ用の構造体
struct PrimeTestData {
    int input;
    bool expected;
};

// ::testing::TestWithParam<T> を継承する
class PrimeParamTest : public ::testing::TestWithParam<PrimeTestData> {};

// TEST_P マクロを使用
TEST_P(PrimeParamTest, CheckPrime) {
    const PrimeTestData& param = GetParam(); // パラメータを取得
    EXPECT_EQ(math_utils::is_prime(param.input), param.expected)
        << "Failed for input: " << param.input;
}

// テストデータをバインドして展開
INSTANTIATE_TEST_SUITE_P(
    PrimeBatchTests, // 任意のインスタンス名
    PrimeParamTest,  // フィクスチャ名
    ::testing::Values(
        PrimeTestData{0, false},
        PrimeTestData{1, false},
        PrimeTestData{2, true},
        PrimeTestData{3, true},
        PrimeTestData{4, false},
        PrimeTestData{17, true},
        PrimeTestData{20, false}
    )
);
```

---

## 4. ハンズオン演習 (ex03)

Test Fixtures と Parameterized Tests を使って、容量制限付き LRU (Least Recently Used) キャッシュのテストを構造化しましょう！

👉 **[演習 ex03: フィクスチャとパラメータ化テストの実装](./exercises/ex03-fixtures-and-param-tests/problem.md)**

---

[← 第2章へ](./02-googletest-basics.md) | [目次に戻る](./README.md) | [第4章へ進む →](./04-googlemock-and-di.md)
