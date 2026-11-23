#include <gtest/gtest.h>
#include <stdexcept>
#include "string_utils.h"

// 1. trim 関数のテスト
TEST(StringUtilsTest, Trim) {
    // 正常系
    EXPECT_EQ(string_utils::trim("  hello world  "), "hello world");
    EXPECT_EQ(string_utils::trim("\t\r\n Antigravity \n\t"), "Antigravity");

    // 境界値
    EXPECT_EQ(string_utils::trim(""), "");
    EXPECT_EQ(string_utils::trim("     "), "");
    EXPECT_EQ(string_utils::trim("\t\n\r"), "");
    EXPECT_EQ(string_utils::trim("no_spaces"), "no_spaces");
}

// 2. split 関数のテスト
TEST(StringUtilsTest, Split) {
    // 正常系
    {
        auto tokens = string_utils::split("apple,banana,cherry", ',');
        ASSERT_EQ(tokens.size(), 3u);
        EXPECT_EQ(tokens[0], "apple");
        EXPECT_EQ(tokens[1], "banana");
        EXPECT_EQ(tokens[2], "cherry");
    }

    // 境界値: 空文字列
    {
        auto tokens = string_utils::split("", ',');
        EXPECT_TRUE(tokens.empty());
    }

    // 境界値: デリミタを含まない
    {
        auto tokens = string_utils::split("standalone", ',');
        ASSERT_EQ(tokens.size(), 1u);
        EXPECT_EQ(tokens[0], "standalone");
    }

    // 境界値: 連続するデリミタと末尾デリミタ
    {
        auto tokens = string_utils::split("a,,b,", ',');
        ASSERT_EQ(tokens.size(), 4u);
        EXPECT_EQ(tokens[0], "a");
        EXPECT_EQ(tokens[1], "");
        EXPECT_EQ(tokens[2], "b");
        EXPECT_EQ(tokens[3], "");
    }
}

// 3. to_upper 関数のテスト
TEST(StringUtilsTest, ToUpper) {
    // 正常系
    EXPECT_EQ(string_utils::to_upper("hello, world! 123"), "HELLO, WORLD! 123");

    // 境界値
    EXPECT_EQ(string_utils::to_upper(""), "");
    EXPECT_EQ(string_utils::to_upper("ALREADY UPPER"), "ALREADY UPPER");
}

// 4. parse_int 関数のテスト
TEST(StringUtilsTest, ParseInt) {
    // 正常系
    EXPECT_EQ(string_utils::parse_int("42"), 42);
    EXPECT_EQ(string_utils::parse_int(" -100 "), -100);
    EXPECT_EQ(string_utils::parse_int("+7"), 7);
    EXPECT_EQ(string_utils::parse_int("0"), 0);

    // 異常系: 不正な引数
    EXPECT_THROW(string_utils::parse_int(""), std::invalid_argument);
    EXPECT_THROW(string_utils::parse_int("   "), std::invalid_argument);
    EXPECT_THROW(string_utils::parse_int("12abc"), std::invalid_argument);
    EXPECT_THROW(string_utils::parse_int("xyz"), std::invalid_argument);

    // 異常系: 範囲外
    EXPECT_THROW(string_utils::parse_int("99999999999999999999"), std::out_of_range);
    EXPECT_THROW(string_utils::parse_int("-99999999999999999999"), std::out_of_range);
}
