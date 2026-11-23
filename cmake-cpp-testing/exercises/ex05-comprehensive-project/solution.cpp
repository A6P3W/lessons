#include <gtest/gtest.h>
#include <gmock/gmock.h>
#include "account.h"
#include "bank_service.h"
#include "audit_logger.h"
#include <stdexcept>

using ::testing::Eq;

// 1. MockAuditLogger クラスの実装
class MockAuditLogger : public bank::IAuditLogger {
public:
    MOCK_METHOD(void, log_transaction, (
        const std::string& from_id,
        const std::string& to_id,
        double amount,
        bool success
    ), (override));
};

// 2. BankAccount の単体テスト
TEST(BankAccountTest, DepositAndWithdraw) {
    bank::BankAccount acc("ACC_TEST", 100.0);
    EXPECT_EQ(acc.id(), "ACC_TEST");
    EXPECT_DOUBLE_EQ(acc.balance(), 100.0);

    // 正常な入金
    acc.deposit(50.0);
    EXPECT_DOUBLE_EQ(acc.balance(), 150.0);

    // 正常な出金
    acc.withdraw(30.0);
    EXPECT_DOUBLE_EQ(acc.balance(), 120.0);

    // 異常系: 負数やゼロの入金・出金
    EXPECT_THROW(acc.deposit(0.0), std::invalid_argument);
    EXPECT_THROW(acc.deposit(-10.0), std::invalid_argument);
    EXPECT_THROW(acc.withdraw(0.0), std::invalid_argument);
    EXPECT_THROW(acc.withdraw(-5.0), std::invalid_argument);

    // 異常系: 残高不足
    EXPECT_THROW(acc.withdraw(200.0), std::runtime_error);

    // 残高不足で例外が出た後も、残高が壊れていないことを検証
    EXPECT_DOUBLE_EQ(acc.balance(), 120.0);
}

// 3. BankService 用の Fixture クラス
class BankServiceTest : public ::testing::Test {
protected:
    MockAuditLogger mock_logger_;
    bank::BankAccount acc1_{"ACC_001", 1000.0};
    bank::BankAccount acc2_{"ACC_002", 500.0};
};

// 4. 送金成功シナリオのテスト
TEST_F(BankServiceTest, TransferSuccessUpdatesBalancesAndLogs) {
    // 監査ログに成功記録がちょうど1回呼ばれることを期待
    EXPECT_CALL(mock_logger_, log_transaction("ACC_001", "ACC_002", 300.0, true))
        .Times(1);

    bank::BankService service(mock_logger_);
    bool result = service.transfer(acc1_, acc2_, 300.0);

    // 戻り値と残高の検証
    EXPECT_TRUE(result);
    EXPECT_DOUBLE_EQ(acc1_.balance(), 700.0);
    EXPECT_DOUBLE_EQ(acc2_.balance(), 800.0);
}

// 5. 残高不足による送金失敗シナリオのテスト
TEST_F(BankServiceTest, TransferFailureDueToInsufficientFunds) {
    // 監査ログに失敗記録がちょうど1回呼ばれることを期待
    EXPECT_CALL(mock_logger_, log_transaction("ACC_001", "ACC_002", 2000.0, false))
        .Times(1);

    bank::BankService service(mock_logger_);
    bool result = service.transfer(acc1_, acc2_, 2000.0);

    // 戻り値が false であり、両口座の残高が一切変動していないことを検証
    EXPECT_FALSE(result);
    EXPECT_DOUBLE_EQ(acc1_.balance(), 1000.0);
    EXPECT_DOUBLE_EQ(acc2_.balance(), 500.0);
}

// 6. 不正な送金額（負数）による送金失敗シナリオのテスト
TEST_F(BankServiceTest, TransferFailureDueToNegativeAmount) {
    EXPECT_CALL(mock_logger_, log_transaction("ACC_001", "ACC_002", -50.0, false))
        .Times(1);

    bank::BankService service(mock_logger_);
    bool result = service.transfer(acc1_, acc2_, -50.0);

    EXPECT_FALSE(result);
    EXPECT_DOUBLE_EQ(acc1_.balance(), 1000.0);
    EXPECT_DOUBLE_EQ(acc2_.balance(), 500.0);
}
