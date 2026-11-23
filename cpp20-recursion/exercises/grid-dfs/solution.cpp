#include <iostream>
#include <string>
#include <vector>

void flood_fill(std::vector<std::string>& grid, int row, int column) {
    const int height = static_cast<int>(grid.size());
    const int width = static_cast<int>(grid.front().size());
    if (row < 0 || row >= height || column < 0 || column >= width) {
        return;
    }
    if (grid[row][column] != '.') {
        return;
    }

    grid[row][column] = '#';
    flood_fill(grid, row - 1, column);
    flood_fill(grid, row + 1, column);
    flood_fill(grid, row, column - 1);
    flood_fill(grid, row, column + 1);
}

int main() {
    int height = 0;
    int width = 0;
    if (!(std::cin >> height >> width)) {
        return 0;
    }

    std::vector<std::string> grid(height);
    for (std::string& row : grid) {
        std::cin >> row;
    }

    int components = 0;
    for (int row = 0; row < height; ++row) {
        for (int column = 0; column < width; ++column) {
            if (grid[row][column] == '.') {
                ++components;
                flood_fill(grid, row, column);
            }
        }
    }

    std::cout << components << '\n';
}
