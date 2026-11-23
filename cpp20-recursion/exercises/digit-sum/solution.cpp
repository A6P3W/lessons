#include <iostream>

int digit_sum(long long n) {
    if (n == 0) {
        return 0;
    }

    return static_cast<int>(n % 10) + digit_sum(n / 10);
}

int main() {
    long long n = 0;
    if (!(std::cin >> n)) {
        return 0;
    }

    std::cout << digit_sum(n) << '\n';
}
