[← 問題](./problem.md) | [演習一覧](../README.md) | [第2章](../../02-subset-sum.md)

# 部分和の解答解説

各要素を選ぶかどうかを先頭から順に決めると、任意の部分集合を表せます。[解答コード](./solution.cpp)は、選んだ値の合計を記録する代わりに、目標までの差を `remaining` に保持します。差が 0 なら、選んだ値の合計が目標と一致します。

1. `index = 0`、`remaining = X` で探索を始めます。
2. 要素を使う分岐には `remaining - values[index]`、使わない分岐には `remaining` を渡します。どちらも `index + 1` に進みます。
3. `index` が要素数に達したら、`remaining == 0` の結果を返します。
4. 2 通りの結果を `||` でつなぐと、左側で `true` が見つかった時点で右側の探索を省けます。

`index` の確認を先に行い、全要素の後ろに到達した呼び出しから `values[index]` を読まないようにします。分岐で `index` を進め忘れると同じ要素を再訪します。`remaining` は途中で負になる場合があり、目標値は符号付き 32 ビット整数の範囲を超えるので、符号付きの `long long` を使います。

教材ルートで解答を実行します。

```powershell
g++ -std=c++20 ./exercises/subset-sum/solution.cpp -o subset_sum.exe
@'
3 4
2 3 5
'@ | .\subset_sum.exe
```

期待する出力は `No` です。

[← 問題](./problem.md) | [演習一覧](../README.md) | [第2章](../../02-subset-sum.md)
