#include "account.h"
#include <stdexcept>

namespace bank {

BankAccount::BankAccount(std::string id, double initial_balance)
    : id_(std::move(id)), balance_(initial_balance) {
    if (initial_balance < 0.0) {
        throw std::invalid_argument("Initial balance cannot be negative");
    }
}

const std::string& BankAccount::id() const {
    return id_;
}

double BankAccount::balance() const {
    return balance_;
}

void BankAccount::deposit(double amount) {
    if (amount <= 0.0) {
        throw std::invalid_argument("Deposit amount must be positive");
    }
    balance_ += amount;
}

void BankAccount::withdraw(double amount) {
    if (amount <= 0.0) {
        throw std::invalid_argument("Withdraw amount must be positive");
    }
    if (amount > balance_) {
        throw std::runtime_error("Insufficient funds for withdrawal");
    }
    balance_ -= amount;
}

} // namespace bank
