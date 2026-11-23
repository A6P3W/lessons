#include <gtest/gtest.h>
#include <gmock/gmock.h>
#include "weather_station.h"
#include <stdexcept>

using ::testing::Return;
using ::testing::Throw;

// 1. MockSensor クラスの定義
class MockSensor : public weather::ISensor {
public:
    MOCK_METHOD(bool, is_connected, (), (override));
    MOCK_METHOD(double, get_temperature_celsius, (), (override));
    MOCK_METHOD(double, get_humidity_percentage, (), (override));
};

// 2. 正常時（Safe）のテスト
TEST(WeatherStationTest, ReturnsSafeUnderNormalConditions) {
    MockSensor mock;

    EXPECT_CALL(mock, is_connected())
        .Times(1)
        .WillOnce(Return(true));

    EXPECT_CALL(mock, get_temperature_celsius())
        .Times(1)
        .WillOnce(Return(22.0));

    EXPECT_CALL(mock, get_humidity_percentage())
        .Times(1)
        .WillOnce(Return(45.0));

    weather::WeatherStation station(mock);
    EXPECT_EQ(station.check_weather_alert(), weather::AlertLevel::Safe);
}

// 3. 猛暑警報（Warning）のテスト
TEST(WeatherStationTest, ReturnsWarningForExtremeHeat) {
    MockSensor mock;

    EXPECT_CALL(mock, is_connected())
        .WillOnce(Return(true));

    EXPECT_CALL(mock, get_temperature_celsius())
        .WillOnce(Return(40.0));

    EXPECT_CALL(mock, get_humidity_percentage())
        .WillOnce(Return(30.0));

    weather::WeatherStation station(mock);
    EXPECT_EQ(station.check_weather_alert(), weather::AlertLevel::Warning);
}

// 4. センサー切断時の異常系（SystemFault）のテスト
TEST(WeatherStationTest, ReturnsSystemFaultWhenSensorDisconnected) {
    MockSensor mock;

    // is_connected が false
    EXPECT_CALL(mock, is_connected())
        .Times(1)
        .WillOnce(Return(false));

    // 切断されているので、温度や湿度は一度も読まれてはならない (Times(0))
    EXPECT_CALL(mock, get_temperature_celsius())
        .Times(0);
    EXPECT_CALL(mock, get_humidity_percentage())
        .Times(0);

    weather::WeatherStation station(mock);
    EXPECT_EQ(station.check_weather_alert(), weather::AlertLevel::SystemFault);
}

// 5. 通信エラー発生時の異常系（SystemFault）のテスト
TEST(WeatherStationTest, ReturnsSystemFaultOnSensorReadException) {
    MockSensor mock;

    EXPECT_CALL(mock, is_connected())
        .WillOnce(Return(true));

    // 例外をスローするように設定
    EXPECT_CALL(mock, get_temperature_celsius())
        .Times(1)
        .WillOnce(Throw(std::runtime_error("I2C Bus Error")));

    // 気温取得で失敗したら湿度は呼ばれないはず
    EXPECT_CALL(mock, get_humidity_percentage())
        .Times(0);

    weather::WeatherStation station(mock);
    EXPECT_EQ(station.check_weather_alert(), weather::AlertLevel::SystemFault);
}
