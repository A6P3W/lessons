#pragma once

#include <string>

namespace bank {

class BankAccount {
public:
    explicit BankAccount(std::string id, double initial_balance = 0.0);

    const std::string& id() const;
    double balance() const;

    // 入金（amount <= 0 の場合は std::invalid_argument をスロー）
    void deposit(double amount);

    // 出金（amount <= 0 は std::invalid_argument, 残高不足は std::runtime_error をスロー）
    void withdraw(double amount);

private:
    std::string id_;
    double balance_;
};

} // namespace bank
