#include <iostream>

void countdown(int remaining) {
    if (remaining <= 0) {
        std::cout << "start!\n";
        return;
    }

    std::cout << remaining << '\n';
    countdown(remaining - 1);
}

// この教材では 0 <= n <= 20 を前提とする。
long long factorial(int n) {
    if (n == 0) {
        return 1;
    }

    return n * factorial(n - 1);
}

int main() {
    countdown(3);
    std::cout << "4! = " << factorial(4) << '\n';
    std::cout << "0! = " << factorial(0) << '\n';
}
