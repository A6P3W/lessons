#include "math_utils.h"
#include <iostream>
#include <stdexcept>

// テスト用マクロの例（条件が偽ならメッセージを出力して非ゼロ終了する）
#define TEST_ASSERT(cond, msg) \
    do { \
        if (!(cond)) { \
            std::cerr << "[FAILED] " << msg << " (Line: " << __LINE__ << ")" << std::endl; \
            return 1; \
        } \
    } while (0)

int main() {
    std::cout << "Running MathUtils tests..." << std::endl;

    // TODO 1: math_utils::clamp のテスト
    // - 正常系: 範囲内の値 (例: val=5, low=0, high=10 -> 5)
    // - 境界値: low未満 (val=-5 -> 0), high超過 (val=15 -> 10), 境界上 (val=0 -> 0, val=10 -> 10)
    // - 異常系: low > high のときに std::invalid_argument がスローされること
    {
        // ここに clamp のテストを実装してください
    }

    // TODO 2: math_utils::factorial のテスト
    // - 正常系: 0! = 1, 1! = 1, 5! = 120
    // - 異常系: 負数 (例: -1) で std::invalid_argument がスローされること
    {
        // ここに factorial のテストを実装してください
    }

    // TODO 3: math_utils::is_prime のテスト
    // - 境界値: 0, 1 -> false
    // - 素数: 2, 3, 13, 29 -> true
    // - 合成数: 4, 9, 15, 100 -> false
    {
        // ここに is_prime のテストを実装してください
    }

    std::cout << "[SUCCESS] All MathUtils tests passed successfully!" << std::endl;
    return 0; // 全テスト合格時は 0 を返す
}
