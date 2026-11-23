#include <iostream>
#include <numeric>
#include <vector>

int lower_bound_index(const std::vector<int>& values,
                      int left,
                      int right,
                      int target) {
    if (left == right) {
        return left;
    }

    const int middle = std::midpoint(left, right);
    if (values[middle] < target) {
        return lower_bound_index(values, middle + 1, right, target);
    }

    return lower_bound_index(values, left, middle, target);
}

int main() {
    int count = 0;
    int target = 0;
    if (!(std::cin >> count >> target)) {
        return 0;
    }

    std::vector<int> values(count);
    for (int& value : values) {
        std::cin >> value;
    }

    const int index = lower_bound_index(values, 0, count, target);
    if (index < count && values[index] == target) {
        std::cout << index << '\n';
    } else {
        std::cout << "-1\n";
    }
}
