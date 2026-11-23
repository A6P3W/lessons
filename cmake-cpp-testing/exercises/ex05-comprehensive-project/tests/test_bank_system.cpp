#include <gtest/gtest.h>
#include <gmock/gmock.h>
#include "account.h"
#include "bank_service.h"
#include "audit_logger.h"
#include <stdexcept>

using ::testing::_;
using ::testing::Eq;

// TODO 1: IAuditLogger のモッククラス MockAuditLogger を定義してください
// - void log_transaction(const std::string&, const std::string&, double, bool) を MOCK_METHOD で定義
class MockAuditLogger : public bank::IAuditLogger {
public:
    // ここに MOCK_METHOD を記述
};

// TODO 2: BankAccount 単体の単体テスト
// - 初期残高の検証
// - 正常な入金 (deposit) と出金 (withdraw)
// - 負数の入金・出金時の例外 (std::invalid_argument)
// - 残高不足時の出金例外 (std::runtime_error)
TEST(BankAccountTest, DepositAndWithdraw) {
    // ここにテストを実装
}

// TODO 3: BankService のテスト用 Fixture クラス BankServiceTest
// - protected メンバ: MockAuditLogger mock_logger_, BankAccount acc1_("acc-1", 1000.0), BankAccount acc2_("acc-2", 500.0)
class BankServiceTest : public ::testing::Test {
protected:
    MockAuditLogger mock_logger_;
    bank::BankAccount acc1_{"ACC_001", 1000.0};
    bank::BankAccount acc2_{"ACC_002", 500.0};
};

// TODO 4: 送金成功シナリオのテスト
// - acc1 (1000) から acc2 (500) へ 300 送金
// - transfer の戻り値が true であること
// - acc1 の残高が 700, acc2 の残高が 800 になっていること
// - mock_logger_.log_transaction("ACC_001", "ACC_002", 300.0, true) がちょうど1回呼ばれること
TEST_F(BankServiceTest, TransferSuccessUpdatesBalancesAndLogs) {
    // ここにテストを実装
}

// TODO 5: 残高不足による送金失敗シナリオのテスト
// - acc1 (1000) から acc2 (500) へ 2000 送金
// - transfer の戻り値が false であること
// - acc1, acc2 の残高が変動していないこと (1000 と 500 のまま)
// - mock_logger_.log_transaction("ACC_001", "ACC_002", 2000.0, false) がちょうど1回呼ばれること
TEST_F(BankServiceTest, TransferFailureDueToInsufficientFunds) {
    // ここにテストを実装
}
