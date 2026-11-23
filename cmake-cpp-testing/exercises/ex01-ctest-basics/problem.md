# 演習 ex01: CTest による基本テストの作成

[第1章に戻る](../../01-why-testing-and-ctest.md) | [解答解説へ](./solution_guide.md)

---

## 課題の目的

1. CMake で `enable_testing()` と `add_test()` を使って CTest テストを構築する感覚を掴む。
2. 終了コード（0 または 1）によるテスト合否判定の仕組みを理解する。
3. 正常系だけでなく「境界値」や「異常系（例外）」をテストする重要性を学ぶ。

---

## 課題内容

提供されている `src/math_utils.h` および `src/math_utils.cpp` には、以下の3つの関数が定義されています：

1. `math_utils::clamp(int val, int low, int high)`
2. `math_utils::factorial(int n)`
3. `math_utils::is_prime(int n)`

`tests/test_math.cpp` を編集し、各関数の TODO コメントに従ってテストコードを完成させてください。

### 要件

1. **`clamp` のテスト**:
   - 正常系（範囲内）
   - 境界値（下限・上限境界）
   - 異常系（`low > high` のときに `std::invalid_argument` がスローされること）
2. **`factorial` のテスト**:
   - `0! = 1`, `1! = 1`, `5! = 120`
   - 負数（例: `-1`）で `std::invalid_argument` がスローされること
3. **`is_prime` のテスト**:
   - `0` や `1`、負数が `false` になること
   - `2, 3, 13, 29` などの素数が `true` になること
   - `4, 9, 15, 100` などの合成数が `false` になること

---

## ビルド & 実行方法

本ディレクトリ（`exercises/ex01-ctest-basics`）で以下を実行します：

```bash
# 1. ビルド設定
cmake -B build -G Ninja

# 2. ビルド
cmake --build build

# 3. CTest でテスト実行
ctest --test-dir build --output-on-failure
```

すべてのテストに合格すると、以下のような結果が表示されます：

```text
    Start 1: MathUtilsTest
1/1 Test #1: MathUtilsTest ....................   Passed    0.02 sec

100% tests passed out of 1
```

実装に迷った場合は、`solution.cpp` および [解答解説 (solution_guide.md)](./solution_guide.md) を参照してください。
