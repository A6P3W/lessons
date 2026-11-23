# 演習 ex02: GoogleTest アサーション実践

[第2章に戻る](../../02-googletest-basics.md) | [解答解説へ](./solution_guide.md)

---

## 課題の目的

1. CMake `FetchContent` で導入された GoogleTest を使ってテストを実行する。
2. `EXPECT_*` と `ASSERT_*` の適切な使い分けを習得する。
3. `EXPECT_THROW` を使った例外テストの書き方に慣れる。

---

## 課題内容

`src/string_utils.h` および `src/string_utils.cpp` に定義されている以下の4つの関数に対して、`tests/test_string_utils.cpp` に単体テストを作成してください：

1. `string_utils::trim`
2. `string_utils::split`
3. `string_utils::to_upper`
4. `string_utils::parse_int`

### 要件

- `tests/test_string_utils.cpp` の各 `TEST` マクロ内の TODO に従ってアサーションを実装してください。
- `split` のテストでは、配列要素アクセスの安全性を考慮して `ASSERT_EQ` と `EXPECT_EQ` を適切に使い分けてください。
- `parse_int` の異常系（空文字、不正文字列、範囲外）は `EXPECT_THROW` で検証してください。

---

## ビルド & 実行方法

本ディレクトリ（`exercises/ex02-googletest-assertions`）で以下を実行します：

```bash
# 1. ビルド設定（初回は GoogleTest のダウンロードが行われます）
cmake -B build -G Ninja

# 2. ビルド
cmake --build build

# 3. CTest でテスト実行
ctest --test-dir build --output-on-failure
```

`gtest_discover_tests` により、4つのテストケースが個別に認識され、すべて PASS すれば完了です！

実装に迷った場合は、`solution.cpp` および [解答解説 (solution_guide.md)](./solution_guide.md) を参照してください。
