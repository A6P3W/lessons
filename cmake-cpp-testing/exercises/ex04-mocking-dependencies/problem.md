# 演習 ex04: モックによる外部依存の切り離し

[第4章に戻る](../../04-googlemock-and-di.md) | [解答解説へ](./solution_guide.md)

---

## 課題の目的

1. `ISensor` インターフェースを実装する `MockSensor` を `MOCK_METHOD` で定義する。
2. `EXPECT_CALL` による戻り値制御（`Return`）と呼び出し回数（`Times`）の振る舞い検証を行う。
3. `Throw` を使用して例外発生時のフェイルセーフ挙動を検証する。

---

## 課題内容

`src/sensor.h` にはセンサーのインターフェース `weather::ISensor` が、`src/weather_station.h` には警報判定を行う `weather::WeatherStation` が定義されています。

`tests/test_weather_station.cpp` の TODO に従って以下を実装してください：

1. **TODO 1**: `MockSensor` クラスを定義し、3つの純粋仮想関数をモック化する。
2. **TODO 2**: 正常条件でのテスト（`Safe`）
3. **TODO 3**: 酷暑時の警報テスト（`Warning`）
4. **TODO 4**: センサー未接続時の異常系テスト（`Times(0)` で後続メソッドが呼ばれないことの確認）
5. **TODO 5**: 通信例外発生時の異常系テスト（`Throw` による例外注入）

---

## ビルド & 実行方法

本ディレクトリ（`exercises/ex04-mocking-dependencies`）で以下を実行します：

```bash
# 1. ビルド設定
cmake -B build -G Ninja

# 2. ビルド
cmake --build build

# 3. CTest でテスト実行
ctest --test-dir build --output-on-failure
```

すべてのテストケースが PASS すればクリアです！

実装に迷った場合は、`solution.cpp` および [解答解説 (solution_guide.md)](./solution_guide.md) を参照してください。
