[← 第5章 二分探索](../05-binary-search.md) | [目次](../README.md)

# 演習一覧

問題文の制約を読み、どの引数が探索の状態を表すか、どの条件で再帰を終えるかを決めてから書いてみてください。サンプルに加えて、最小の入力や境界値も確認します。

| 問題                                           | 解答コード                            | 解説                                          |
| ---------------------------------------------- | ------------------------------------- | --------------------------------------------- |
| [各桁の合計](./digit-sum/problem.md)           | [C++20](./digit-sum/solution.cpp)     | [解答解説](./digit-sum/solution_guide.md)     |
| [部分和](./subset-sum/problem.md)              | [C++20](./subset-sum/solution.cpp)    | [解答解説](./subset-sum/solution_guide.md)    |
| [通路のまとまり](./grid-dfs/problem.md)        | [C++20](./grid-dfs/solution.cpp)      | [解答解説](./grid-dfs/solution_guide.md)      |
| [道をたどれるか](./graph-dfs/problem.md)       | [C++20](./graph-dfs/solution.cpp)     | [解答解説](./graph-dfs/solution_guide.md)     |
| [最初に現れる位置](./binary-search/problem.md) | [C++20](./binary-search/solution.cpp) | [解答解説](./binary-search/solution_guide.md) |

たとえば、部分和の解答は教材ルートで次のように実行します。

```powershell
g++ -std=c++20 ./exercises/subset-sum/solution.cpp -o subset_sum.exe
@'
3 8
2 3 5
'@ | .\subset_sum.exe
```

出力は `Yes` です。

[← 第5章 二分探索](../05-binary-search.md) | [目次](../README.md)
