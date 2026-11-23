#include "math_utils.h"
#include <stdexcept>

namespace math_utils {

int clamp(int val, int low, int high) {
    if (low > high) {
        throw std::invalid_argument("low cannot be greater than high");
    }
    if (val < low) {
        return low;
    }
    if (val > high) {
        return high;
    }
    return val;
}

long long factorial(int n) {
    if (n < 0) {
        throw std::invalid_argument("factorial is not defined for negative numbers");
    }
    long long result = 1;
    for (int i = 2; i <= n; ++i) {
        result *= i;
    }
    return result;
}

bool is_prime(int n) {
    if (n <= 1) {
        return false;
    }
    if (n <= 3) {
        return true;
    }
    if (n % 2 == 0 || n % 3 == 0) {
        return false;
    }
    for (int i = 5; i * i <= n; i += 6) {
        if (n % i == 0 || n % (i + 2) == 0) {
            return false;
        }
    }
    return true;
}

} // namespace math_utils
