#include "bank_service.h"

namespace bank {

BankService::BankService(IAuditLogger& logger) : logger_(logger) {}

bool BankService::transfer(BankAccount& from, BankAccount& to, double amount) {
    if (amount <= 0.0 || from.balance() < amount) {
        // 不正な金額または残高不足の場合、送金失敗をログに記録
        logger_.log_transaction(from.id(), to.id(), amount, false);
        return false;
    }

    // 送金実行
    from.withdraw(amount);
    to.deposit(amount);

    // 成功ログを記録
    logger_.log_transaction(from.id(), to.id(), amount, true);
    return true;
}

} // namespace bank
