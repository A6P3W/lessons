#include <cstddef>
#include <iostream>
#include <vector>

bool can_make_sum(const std::vector<long long>& values,
                  std::size_t index,
                  long long remaining) {
    if (index == values.size()) {
        return remaining == 0;
    }

    return can_make_sum(values, index + 1, remaining - values[index])
        || can_make_sum(values, index + 1, remaining);
}

int main() {
    std::size_t count = 0;
    long long target = 0;
    if (!(std::cin >> count >> target)) {
        return 0;
    }

    std::vector<long long> values(count);
    for (long long& value : values) {
        if (!(std::cin >> value)) {
            return 0;
        }
    }

    std::cout << (can_make_sum(values, 0, target) ? "Yes" : "No") << '\n';
}
