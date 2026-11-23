#include "weather_station.h"
#include <stdexcept>

namespace weather {

std::string alert_level_to_string(AlertLevel level) {
    switch (level) {
        case AlertLevel::Safe: return "Safe";
        case AlertLevel::Advisory: return "Advisory";
        case AlertLevel::Warning: return "Warning";
        case AlertLevel::SystemFault: return "SystemFault";
    }
    return "Unknown";
}

WeatherStation::WeatherStation(ISensor& sensor) : sensor_(sensor) {}

AlertLevel WeatherStation::check_weather_alert() {
    // 1. センサー接続チェック
    if (!sensor_.is_connected()) {
        return AlertLevel::SystemFault;
    }

    double temp = 0.0;
    double humidity = 0.0;

    // 2. センサー値の読み取り（例外発生時は SystemFault）
    try {
        temp = sensor_.get_temperature_celsius();
        humidity = sensor_.get_humidity_percentage();
    } catch (const std::exception&) {
        return AlertLevel::SystemFault;
    }

    // 3. 警報（Warning）条件の判定
    if (temp > 38.0 || temp < -10.0) {
        return AlertLevel::Warning; // 危険な気温
    }
    if (temp >= 33.0 && humidity >= 70.0) {
        return AlertLevel::Warning; // 危険な熱中症警戒
    }

    // 4. 注意報（Advisory）条件の判定
    if (temp >= 30.0 || humidity >= 80.0) {
        return AlertLevel::Advisory;
    }

    // 5. 通常
    return AlertLevel::Safe;
}

} // namespace weather
