#pragma once

namespace math_utils {

// 値 val を [low, high] の範囲に収める
int clamp(int val, int low, int high);

// n の階乗を計算する (0! = 1, n >= 0)
// 負数が渡された場合は std::invalid_argument をスローする
long long factorial(int n);

// n が素数かどうか判定する (n <= 1 は false)
bool is_prime(int n);

} // namespace math_utils
