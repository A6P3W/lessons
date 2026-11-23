#include <gtest/gtest.h>
#include <stdexcept>
#include "string_utils.h"

// TODO 1: trim 関数のテスト
// - 正常系: 空白を含む文字列 "  hello world  " -> "hello world"
// - 境界値: 空文字列 "", 空白のみの文字列 "   \t\n  " -> ""
// - 境界値: 空白を含まない文字列 "hello" -> "hello"
TEST(StringUtilsTest, Trim) {
    // ここに EXPECT_* を使ってテストを実装してください
}

// TODO 2: split 関数のテスト
// - 正常系: "apple,banana,cherry" (区切り ',') -> 3要素
// - 境界値: 空文字列 "" -> 空の vector (size == 0)
// - 境界値: 区切り文字を含まない "hello" (区切り ',') -> 要素数1 ("hello")
// - 境界値: 連続する区切り文字 "a,,b" (区切り ',') -> 3要素 ("a", "", "b")
TEST(StringUtilsTest, Split) {
    // ここに ASSERT_* や EXPECT_* を使ってテストを実装してください
    // ※要素数チェックには ASSERT_EQ を使い、各要素の内容チェックには EXPECT_EQ を使うと効果的です
}

// TODO 3: to_upper 関数のテスト
// - 正常系: "hello, world! 123" -> "HELLO, WORLD! 123"
// - 境界値: 空文字列 "" -> ""
// - 境界値: すでに全大文字 "HELLO" -> "HELLO"
TEST(StringUtilsTest, ToUpper) {
    // ここに EXPECT_* を使ってテストを実装してください
}

// TODO 4: parse_int 関数のテスト
// - 正常系: "42" -> 42, " -100 " -> -100 (前後の空白許容)
// - 異常系 (EXPECT_THROW):
//     - 空文字 "" -> std::invalid_argument
//     - 空白のみ "   " -> std::invalid_argument
//     - 非数値文字 "12abc" -> std::invalid_argument
//     - 巨大な数値 "99999999999999999999" -> std::out_of_range
TEST(StringUtilsTest, ParseInt) {
    // ここに EXPECT_EQ や EXPECT_THROW を使ってテストを実装してください
}
