#pragma once

#include <string>

namespace bank {

// 送金履歴を記録する外部監査ロガーインターフェース
class IAuditLogger {
public:
    virtual ~IAuditLogger() = default;

    // 送金トランザクションの監査ログを記録
    virtual void log_transaction(
        const std::string& from_id,
        const std::string& to_id,
        double amount,
        bool success
    ) = 0;
};

} // namespace bank
