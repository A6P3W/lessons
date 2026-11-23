#pragma once

#include "account.h"
#include "audit_logger.h"

namespace bank {

class BankService {
public:
    explicit BankService(IAuditLogger& logger);

    // 口座 from から 口座 to へ送金する
    // 成功した場合は true を返し、監査ログに success=true を記録
    // 送金額が不正、または残高不足の場合は送金を行わず false を返し、監査ログに success=false を記録
    bool transfer(BankAccount& from, BankAccount& to, double amount);

private:
    IAuditLogger& logger_;
};

} // namespace bank
