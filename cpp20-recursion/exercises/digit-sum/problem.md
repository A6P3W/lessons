[第1章](../../01-recursion-basics.md) | [演習一覧](../README.md) | [解答解説 →](./solution_guide.md)

# 各桁の合計

整数 `n`（`0 <= n <= 10^18`）を標準入力から 1 つ読み込み、十進表記の各桁の合計を 1 行に出力してください。再帰関数 `int digit_sum(long long n)` を書き、`main` から呼び出します。

| 入力   | 出力 |
| ------ | ---- |
| `5029` | `16` |
| `0`    | `0`  |
| `7`    | `7`  |

`5029` の場合は `5 + 0 + 2 + 9 = 16` です。

ヒントは `n % 10` で末尾の桁を取り出し、`n / 10` で末尾の桁を落とすことです。すべての桁を落としたときに何を返すか考えてみてください。

教材ルートを基準に `./practice/digit-sum/main.cpp` に自分のコードを保存した場合は、次のように試せます。

```powershell
g++ -std=c++20 ./practice/digit-sum/main.cpp -o digit_sum.exe
'5029' | .\digit_sum.exe
```

[第1章](../../01-recursion-basics.md) | [演習一覧](../README.md) | [解答解説 →](./solution_guide.md)
