#include "string_utils.h"
#include <algorithm>
#include <cctype>
#include <sstream>
#include <stdexcept>

namespace string_utils {

std::string trim(const std::string& s) {
    auto start = s.begin();
    while (start != s.end() && std::isspace(static_cast<unsigned char>(*start))) {
        ++start;
    }
    if (start == s.end()) {
        return "";
    }

    auto end = s.end() - 1;
    while (end > start && std::isspace(static_cast<unsigned char>(*end))) {
        --end;
    }

    return std::string(start, end + 1);
}

std::vector<std::string> split(const std::string& s, char delimiter) {
    std::vector<std::string> tokens;
    if (s.empty()) {
        return tokens;
    }
    std::stringstream ss(s);
    std::string item;
    while (std::getline(ss, item, delimiter)) {
        tokens.push_back(item);
    }
    // 末尾がデリミタの場合、空文字列を末尾要素とする
    if (!s.empty() && s.back() == delimiter) {
        tokens.push_back("");
    }
    return tokens;
}

std::string to_upper(const std::string& s) {
    std::string result = s;
    std::transform(result.begin(), result.end(), result.begin(), [](unsigned char c) {
        return static_cast<char>(std::toupper(c));
    });
    return result;
}

int parse_int(const std::string& s) {
    std::string trimmed = trim(s);
    if (trimmed.empty()) {
        throw std::invalid_argument("Cannot parse empty string to int");
    }

    size_t idx = 0;
    int value = 0;
    try {
        value = std::stoi(trimmed, &idx);
    } catch (const std::out_of_range&) {
        throw; // そのまま再スロー
    } catch (const std::exception&) {
        throw std::invalid_argument("Failed to parse integer from string: " + s);
    }

    // 全ての文字が消費されたかチェック（例: "123abc" は不正）
    if (idx != trimmed.length()) {
        throw std::invalid_argument("Trailing non-numeric characters in: " + s);
    }

    return value;
}

} // namespace string_utils
