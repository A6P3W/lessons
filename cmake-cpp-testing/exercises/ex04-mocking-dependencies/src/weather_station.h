#pragma once

#include "sensor.h"
#include <string>

namespace weather {

enum class AlertLevel {
    Safe,        // 安全
    Advisory,    // 注意報（暑い/多湿）
    Warning,     // 警報（極度の酷暑/厳冬/熱中症警戒）
    SystemFault  // システム異常（センサー切断・通信エラー）
};

// AlertLevel を文字列化するヘルパー
std::string alert_level_to_string(AlertLevel level);

class WeatherStation {
public:
    explicit WeatherStation(ISensor& sensor);

    // センサー値を評価し、警報レベルを判定する
    AlertLevel check_weather_alert();

private:
    ISensor& sensor_;
};

} // namespace weather
