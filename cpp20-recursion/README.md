# 競技プログラミングのための C++20 再帰入門

関数、`if`、`for` の基本から始め、問題の状態を引数で表し、停止条件を決めて、再帰で探索できるようになるための全 5 章です。各章に、標準入力と標準出力を使う演習を 1 問用意しています。

## 目次

| 章                                        | 学ぶこと                                     | 演習                                                     |
| ----------------------------------------- | -------------------------------------------- | -------------------------------------------------------- |
| [1. 再帰の基本](./01-recursion-basics.md) | 停止条件、引数の変化、戻り値の流れ           | [各桁の合計](./exercises/digit-sum/problem.md)           |
| [2. 部分和と全探索](./02-subset-sum.md)   | 選ぶ・選ばないの 2 分岐、`O(2^N)` の見積もり | [部分和](./exercises/subset-sum/problem.md)              |
| [3. グリッド DFS](./03-grid-dfs.md)       | 上下左右への移動、訪問済み管理               | [通路のまとまり](./exercises/grid-dfs/problem.md)        |
| [4. グラフ DFS](./04-graph-dfs.md)        | 隣接リスト、循環のあるグラフの探索           | [道をたどれるか](./exercises/graph-dfs/problem.md)       |
| [5. 二分探索](./05-binary-search.md)      | 半開区間を半分ずつ絞る、重複の扱い           | [最初に現れる位置](./exercises/binary-search/problem.md) |

章を読んだら、演習のサンプルを手でたどり、自分のコードをビルドしてみてください。[演習一覧](./exercises/README.md)から問題、解答コード、解説を参照できます。

## ビルド環境

教材ルートで PowerShell を開き、`g++ --version` で GCC が使えることを確認してください。動作確認環境は Windows の MinGW-w64 GCC 13.2.0 です。各 `.cpp` は `main` を含み、単独でビルドできます。

```powershell
g++ -std=c++20 ./examples/recursion.cpp -o recursion.exe
.\recursion.exe
```

Bash などのシェルでは、`-o recursion` でビルドして `./recursion` を実行します。標準入力が必要な例は各演習にあります。
