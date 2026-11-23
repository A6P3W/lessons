#include <gtest/gtest.h>
#include <gmock/gmock.h>
#include "weather_station.h"
#include <stdexcept>

using ::testing::Return;
using ::testing::Throw;
using ::testing::_;

// TODO 1: weather::ISensor を実装する MockSensor クラスを定義してください
// MOCK_METHOD を使用して以下の3つの純粋仮想関数をモック化します：
// - bool is_connected()
// - double get_temperature_celsius()
// - double get_humidity_percentage()
class MockSensor : public weather::ISensor {
public:
    // ここに MOCK_METHOD を記述してください
};

// TODO 2: 正常時（Safe）のテスト
// is_connected: true, temp: 22.0, humidity: 45.0 -> AlertLevel::Safe
TEST(WeatherStationTest, ReturnsSafeUnderNormalConditions) {
    MockSensor mock;

    // EXPECT_CALL を使ってモックの振る舞いを設定してください

    weather::WeatherStation station(mock);
    EXPECT_EQ(station.check_weather_alert(), weather::AlertLevel::Safe);
}

// TODO 3: 猛暑警報（Warning）のテスト
// is_connected: true, temp: 40.0, humidity: 30.0 -> AlertLevel::Warning
TEST(WeatherStationTest, ReturnsWarningForExtremeHeat) {
    MockSensor mock;

    // EXPECT_CALL を使ってモックの振る舞いを設定してください

    weather::WeatherStation station(mock);
    EXPECT_EQ(station.check_weather_alert(), weather::AlertLevel::Warning);
}

// TODO 4: センサー切断時の異常系（SystemFault）のテスト
// is_connected が false を返す場合、温度や湿度のメソッドは一切呼ばれずに (Times(0))、
// 即座に AlertLevel::SystemFault を返すことを検証してください
TEST(WeatherStationTest, ReturnsSystemFaultWhenSensorDisconnected) {
    MockSensor mock;

    // EXPECT_CALL を使ってモックの振る舞いを設定してください
    // is_connected() -> false
    // get_temperature_celsius() -> Times(0) (一度も呼ばれてはならない)

    weather::WeatherStation station(mock);
    EXPECT_EQ(station.check_weather_alert(), weather::AlertLevel::SystemFault);
}

// TODO 5: 通信エラー発生時の異常系（SystemFault）のテスト
// is_connected: true だが、get_temperature_celsius() が std::runtime_error をスローする場合、
// クラッシュせずに AlertLevel::SystemFault を返すことを検証してください
TEST(WeatherStationTest, ReturnsSystemFaultOnSensorReadException) {
    MockSensor mock;

    // EXPECT_CALL を使って Throw を指定してください

    weather::WeatherStation station(mock);
    EXPECT_EQ(station.check_weather_alert(), weather::AlertLevel::SystemFault);
}
