# ex02 解説: GoogleTest アサーション実践

[演習問題に戻る](./problem.md) | [第2章に戻る](../../02-googletest-basics.md)

---

## 1. 解法の着眼点・アプローチ

### ① `ASSERT_EQ` と `EXPECT_EQ` の組み合わせパターン

`split` 関数のテストでよく使われるイディオムがこちらです：

```cpp
auto tokens = string_utils::split("apple,banana,cherry", ',');
ASSERT_EQ(tokens.size(), 3u); // まず要素数が合っているかをチェック
EXPECT_EQ(tokens[0], "apple"); // 合っていれば要素アクセス（out_of_rangeクラッシュを防ぐ）
EXPECT_EQ(tokens[1], "banana");
EXPECT_EQ(tokens[2], "cherry");
```

もし `EXPECT_EQ(tokens.size(), 3u);` にしてしまうと、万が一戻り値が空だった場合に `tokens[0]` でメモリ不正アクセスや例外が発生してテスト全体が異常クラッシュしてしまいます。  
**「要素数や nullptr チェックには ASSERT」「各要素の検証には EXPECT」** という使い分けがベストプラクティスです。

### ② `EXPECT_THROW` による例外検証

GoogleTest では例外の検証がマクロ1行で完結します：

```cpp
EXPECT_THROW(string_utils::parse_int("12abc"), std::invalid_argument);
```

内部的に `try-catch` が行われ、指定した例外がスローされなかった場合、あるいは別の型の例外がスローされた場合に自動的に分かりやすいエラーメッセージを出力してくれます。

---

## 2. よくある間違い・注意点 (Gotchas)

1. **暗黙の型変換と `ASSERT_EQ` の型不一致**:
   `tokens.size()` は `std::size_t`（符号なし）です。`ASSERT_EQ(tokens.size(), 3);` と書くと、コンパイラによっては signed/unsigned 比較警告が出ることがあります。リテラルに `3u` や `static_cast<size_t>(3)` を使うと安全です。
2. **`EXPECT_EQ` の引数順序**:
   GoogleTest の慣例では `EXPECT_EQ(actual, expected)` または `EXPECT_EQ(expected, actual)` のどちらでも動作しますが、Google の公式スタイルでは **`EXPECT_EQ(expected, actual)`** が推奨されています。ただし最近の GTest ではどちらでも自然なエラーが出力されます。
