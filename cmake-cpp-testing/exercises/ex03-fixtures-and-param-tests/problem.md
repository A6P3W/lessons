# 演習 ex03: フィクスチャとパラメータ化テストの実装

[第3章に戻る](../../03-testable-design-and-fixtures.md) | [解答解説へ](./solution_guide.md)

---

## 課題の目的

1. `::testing::Test` を継承した Test Fixture（`TEST_F`）の実装とライフサイクル（`SetUp`）を理解する。
2. 内部状態を持つクラス（LRUCache）に対する状態変化・追い出しアルゴリズムのテストを設計する。
3. `TEST_P`（パラメータ化テスト）によるテーブル駆動テストの作成方法を習得する。

---

## 課題内容

`src/lru_cache.h` および `src/lru_cache.cpp` には、指定容量を持つ LRU (Least Recently Used) キャッシュが実装されています。

`tests/test_lru_cache.cpp` の TODO に従って、以下のテストを実装してください：

1. **TODO 1 & 2**: `LRUCacheTest` フィクスチャクラスを完成させ、`BasicPutAndGet` で基本操作（要素追加、取得、存在確認）をテストする。
2. **TODO 3**: `EvictsLeastRecentlyUsed` で、容量あふれ時に最も使われていない要素が削除されることをテストする。
3. **TODO 4**: `LRUCacheCapacityTest` パラメータ化テストで、容量の境界値（0 で例外、1以上で成功）をテーブル駆動でテストする。

---

## ビルド & 実行方法

本ディレクトリ（`exercises/ex03-fixtures-and-param-tests`）で以下を実行します：

```bash
# 1. ビルド設定
cmake -B build -G Ninja

# 2. ビルド
cmake --build build

# 3. CTest でテスト実行
ctest --test-dir build --output-on-failure
```

パラメータ化テストを含め、すべてのテストケースが PASS すればクリアです！

実装に迷った場合は、`solution.cpp` および [解答解説 (solution_guide.md)](./solution_guide.md) を参照してください。
