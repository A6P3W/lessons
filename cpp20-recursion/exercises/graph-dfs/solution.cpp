#include <iostream>
#include <vector>

void dfs(int vertex, const std::vector<std::vector<int>>& graph,
         std::vector<bool>& visited) {
    visited[vertex] = true;

    for (int neighbor : graph[vertex]) {
        if (!visited[neighbor]) {
            dfs(neighbor, graph, visited);
        }
    }
}

int main() {
    int vertex_count = 0;
    int edge_count = 0;
    int start = 0;
    int target = 0;
    if (!(std::cin >> vertex_count >> edge_count >> start >> target)) {
        return 0;
    }

    std::vector<std::vector<int>> graph(vertex_count + 1);
    for (int i = 0; i < edge_count; ++i) {
        int from = 0;
        int to = 0;
        std::cin >> from >> to;
        graph[from].push_back(to);
        graph[to].push_back(from);
    }

    std::vector<bool> visited(vertex_count + 1, false);
    dfs(start, graph, visited);
    std::cout << (visited[target] ? "Yes" : "No") << '\n';
}
