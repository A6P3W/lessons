#include "math_utils.h"
#include <iostream>
#include <stdexcept>

// 条件が偽なら失敗メッセージを出力して終了コード 1 を返す簡易アサーション
#define TEST_ASSERT(cond, msg) \
    do { \
        if (!(cond)) { \
            std::cerr << "[FAILED] " << msg << " (Line: " << __LINE__ << ")" << std::endl; \
            return 1; \
        } \
    } while (0)

int main() {
    std::cout << "Running MathUtils complete tests..." << std::endl;

    // 1. clamp のテスト
    {
        // 正常系（範囲内の値）
        TEST_ASSERT(math_utils::clamp(5, 0, 10) == 5, "clamp(5, 0, 10) should be 5");

        // 境界値（下限・上限の境界）
        TEST_ASSERT(math_utils::clamp(-5, 0, 10) == 0, "clamp(-5, 0, 10) should be 0");
        TEST_ASSERT(math_utils::clamp(15, 0, 10) == 10, "clamp(15, 0, 10) should be 10");
        TEST_ASSERT(math_utils::clamp(0, 0, 10) == 0, "clamp(0, 0, 10) should be 0");
        TEST_ASSERT(math_utils::clamp(10, 0, 10) == 10, "clamp(10, 0, 10) should be 10");

        // 異常系（low > high で例外が飛ぶこと）
        bool exception_thrown = false;
        try {
            math_utils::clamp(5, 10, 0);
        } catch (const std::invalid_argument&) {
            exception_thrown = true;
        }
        TEST_ASSERT(exception_thrown, "clamp with low > high must throw std::invalid_argument");
    }

    // 2. factorial のテスト
    {
        // 境界値 & 正常系
        TEST_ASSERT(math_utils::factorial(0) == 1, "factorial(0) should be 1");
        TEST_ASSERT(math_utils::factorial(1) == 1, "factorial(1) should be 1");
        TEST_ASSERT(math_utils::factorial(5) == 120, "factorial(5) should be 120");
        TEST_ASSERT(math_utils::factorial(10) == 3628800, "factorial(10) should be 3628800");

        // 異常系（負数で例外）
        bool negative_handled = false;
        try {
            math_utils::factorial(-1);
        } catch (const std::invalid_argument&) {
            negative_handled = true;
        }
        TEST_ASSERT(negative_handled, "factorial(-1) must throw std::invalid_argument");
    }

    // 3. is_prime のテスト
    {
        // 境界値（0, 1 は素数ではない）
        TEST_ASSERT(!math_utils::is_prime(0), "is_prime(0) should be false");
        TEST_ASSERT(!math_utils::is_prime(1), "is_prime(1) should be false");
        TEST_ASSERT(!math_utils::is_prime(-7), "is_prime(-7) should be false");

        // 素数（代表的な値）
        TEST_ASSERT(math_utils::is_prime(2), "is_prime(2) should be true");
        TEST_ASSERT(math_utils::is_prime(3), "is_prime(3) should be true");
        TEST_ASSERT(math_utils::is_prime(13), "is_prime(13) should be true");
        TEST_ASSERT(math_utils::is_prime(29), "is_prime(29) should be true");

        // 合成数
        TEST_ASSERT(!math_utils::is_prime(4), "is_prime(4) should be false");
        TEST_ASSERT(!math_utils::is_prime(9), "is_prime(9) should be false");
        TEST_ASSERT(!math_utils::is_prime(15), "is_prime(15) should be false");
        TEST_ASSERT(!math_utils::is_prime(100), "is_prime(100) should be false");
    }

    std::cout << "[SUCCESS] All MathUtils tests passed successfully!" << std::endl;
    return 0;
}
