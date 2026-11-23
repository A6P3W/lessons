[← 問題](./problem.md) | [第5章](../../05-binary-search.md) | [演習一覧](../README.md)

# 解答解説「最初に現れる位置」

[解答コード](./solution.cpp)の `lower_bound_index` は、配列の範囲 `[left, right)` に対応する lower bound の添字を返します。探索範囲のすぐ後ろにある `right` も戻り値になり得ます。

1. `left == right` で探索範囲が空になったら、lower bound の位置が確定しているので `left` を返します。
2. 要素が残っていれば、C++20 の `std::midpoint(left, right)` で中央の添字を求めます。`left < right` なので結果は `left` 以上 `right` 未満です。
3. 中央の値が `X` 未満なら、中央も候補から外し、`left` を `middle + 1` に進めます。それ以外なら、中央が lower bound になる可能性を残し、`right` を `middle` に縮めます。
4. `main` で添字が `N` 未満であることを先に確かめ、その要素が `X` と一致したときだけ添字を出力します。

## よくある間違い

- 一致した時点で `middle` を返すと、重複時に最初の位置を取り逃がします。
- 右側の再帰に `middle` をそのまま渡すと、要素が 1 個のときに範囲が縮まず、再帰が止まりません。
- `A[index]` を先に読むと、目標値がすべての要素より大きい場合や、配列が空の場合に範囲外を参照します。`index < count && values[index] == target` では、左側が偽のとき右側が評価されません。

## 解答を実行する

教材ルートで実行します。

```powershell
g++ -std=c++20 ./exercises/binary-search/solution.cpp -o binary_search.exe
@'
5 3
1 3 3 3 8
'@ | .\binary_search.exe
'0 3' | .\binary_search.exe
```

出力は順に `1`、`-1` です。

[← 問題](./problem.md) | [第5章](../../05-binary-search.md) | [演習一覧](../README.md)
