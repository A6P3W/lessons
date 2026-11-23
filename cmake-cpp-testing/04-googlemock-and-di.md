# 第4章: GoogleMock (gMock) による外部依存の分離

[← 第3章へ](./03-testable-design-and-fixtures.md) | [目次に戻る](./README.md) | [第5章へ →](./05-practical-operations-and-coverage.md)

---

## 1. 単体テストの最大の壁: 「外部依存」

前章までは、引数を渡せば決定論的な戻り値を返す純粋な関数やメモリ内のデータ構造をテストしてきました。  
しかし、現実のアプリケーション開発では以下のような **「外部依存」** を含むクラスが必ず登場します：

- データベースやクラウドAPIとの通信
- ローカルファイルシステムの読み書き
- 現在時刻（`std::chrono::system_clock::now()`）や乱数
- ハードウェア（温度センサー、GPS、シリアル通信）

### 本物の外部依存をテストで直接使ったときの弊害

1. **テストが遅くなる**: ネットワーク待ちやディスクIOで、ミリ秒単位で終わるはずのテストが数秒・数分かかる。
2. **テストが不安定になる (Flaky Test)**: 「Wi-Fiが瞬断した」「相手サーバーがメンテ中」といったテスト対象外の要因でCIが赤くなる。
3. **異常系のテストが困難**: 「センサーが壊れてエラーコードを出した」「ディスク容量が一杯になった」という異常状態を本物で再現するのは極めて難しい。

これを解決するのが **モック（Mock）** と **依存性注入（Dependency Injection: DI）** です。

---

## 2. 依存性逆転の原則（DIP）とインターフェース

外部依存を切り離すための鍵は、「具体的な実装クラスに直接依存せず、抽象インターフェースに依存する」というオブジェクト指向設計です。

### ❌ 密結合な設計（テスト困難）

```cpp
class WeatherReporter {
public:
    void report() {
        RealHardwareSensor sensor; // 内部で本物のハードウェアを new してしまっている
        double temp = sensor.read_temperature();
        // ...
    }
};
```

### ✅ 疎結合な設計（インターフェースとDI）

```cpp
// 1. 純粋仮想関数のみを持つインターフェースを定義
class ISensor {
public:
    virtual ~ISensor() = default;
    virtual double read_temperature() = 0;
};

// 2. 本番用実装
class RealHardwareSensor : public ISensor {
public:
    double read_temperature() override {
        // 本物のI2CやSPIからハードウェア読み取り
    }
};

// 3. 利用側はポインタや参照でインターフェースを受け取る（依存性注入）
class WeatherReporter {
public:
    explicit WeatherReporter(ISensor& sensor) : sensor_(sensor) {}

    std::string evaluate() {
        double temp = sensor_.read_temperature();
        if (temp > 35.0) return "EXTREME_HEAT";
        if (temp < 0.0) return "FREEZING";
        return "NORMAL";
    }

private:
    ISensor& sensor_;
};
```

こうすることで、本番では `RealHardwareSensor` を渡し、**テストでは偽物（モック）を渡す** ことが可能になります！

---

## 3. GoogleMock (gMock) の基本

**GoogleMock** は GoogleTest に標準で同梱されている強力な C++ モックライブラリです。  
CMake では `target_link_libraries(my_tests PRIVATE GTest::gmock_main)` とするだけで利用できます。

### モッククラスの定義: `MOCK_METHOD`

`ISensor` を模倣するモッククラスは、`MOCK_METHOD` マクロを使ってわずか数行で作成できます：

```cpp
#include <gmock/gmock.h>
#include "sensor_interface.h"

class MockSensor : public ISensor {
public:
    // MOCK_METHOD(戻り値の型, メソッド名, (引数の型一覧), (修飾子));
    MOCK_METHOD(double, read_temperature, (), (override));
};
```

### 振る舞いの指定と検証: `EXPECT_CALL`

テスト内では `EXPECT_CALL` マクロを使い、モックに対して「どのような呼び出しを期待し、何を返させるか」を定義します。

```cpp
TEST(WeatherReporterTest, ReportsExtremeHeatWhenTempAbove35) {
    MockSensor mock_sensor;

    // 「read_temperature がちょうど1回呼ばれ、38.5 を返す」と定義
    EXPECT_CALL(mock_sensor, read_temperature())
        .Times(1)
        .WillOnce(testing::Return(38.5));

    // テスト対象にモックを注入
    WeatherReporter reporter(mock_sensor);

    // 検証
    EXPECT_EQ(reporter.evaluate(), "EXTREME_HEAT");

    // ※ mock_sensor のデストラクタで「本当に1回呼ばれたか」が自動検証される！
}
```

### よく使う gMock アクション & マッチャー

#### 1. 呼び出し回数の指定 (`.Times(...)`)

- `.Times(1)`: ちょうど1回
- `.Times(0)`: 一度も呼ばれてはならない（呼ばれたらテスト失敗）
- `.Times(testing::AtLeast(2))`: 2回以上
- `.Times(testing::AnyNumber())`: 何回でも良い

#### 2. 戻り値の指定

- `.WillOnce(testing::Return(値))`: 1回だけ指定した値を返す
- `.WillRepeatedly(testing::Return(値))`: 以降何度呼ばれても指定した値を返す
- 連続指定:
  ```cpp
  EXPECT_CALL(mock_sensor, read_temperature())
      .WillOnce(testing::Return(20.0)) // 1回目は 20.0
      .WillOnce(testing::Return(40.0)); // 2回目は 40.0
  ```

#### 3. 異常系（例外スロー）のシミュレーション

```cpp
// センサーが I/O エラーを起こした場合の耐障害性テスト
EXPECT_CALL(mock_sensor, read_temperature())
    .WillOnce(testing::Throw(std::runtime_error("Hardware sensor disconnected")));
```

---

## 4. ハンズオン演習 (ex04)

外部気象センサーに依存する気象警報システムに対して、gMock を用いて「酷暑警報」「凍結警報」「センサー故障時のフェイルセーフ」の単体テストを作成しましょう！

👉 **[演習 ex04: モックによる外部依存の切り離し](./exercises/ex04-mocking-dependencies/problem.md)**

---

[← 第3章へ](./03-testable-design-and-fixtures.md) | [目次に戻る](./README.md) | [第5章へ進む →](./05-practical-operations-and-coverage.md)
