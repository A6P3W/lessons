#pragma once

namespace weather {

// 外部気象ハードウェアセンサーのインターフェース
class ISensor {
public:
    virtual ~ISensor() = default;

    // センサーが接続され正常に通信できているか
    virtual bool is_connected() = 0;

    // 現在の気温（摂氏）を取得する（通信失敗時は std::runtime_error をスロー）
    virtual double get_temperature_celsius() = 0;

    // 現在の湿度（0.0〜100.0%）を取得する（通信失敗時は std::runtime_error をスロー）
    virtual double get_humidity_percentage() = 0;
};

} // namespace weather
