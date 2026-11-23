#pragma once

#include <string>
#include <vector>

namespace string_utils {

// 前後の空白文字 (スペース, \t, \r, \n) を削除する
std::string trim(const std::string& s);

// 区切り文字 delimiter で文字列を分割する
std::vector<std::string> split(const std::string& s, char delimiter);

// アルファベットを大文字に変換する
std::string to_upper(const std::string& s);

// 文字列を int にパースする
// 空文字や非数値が含まれる場合は std::invalid_argument をスロー
// int の範囲を超える場合は std::out_of_range をスロー
int parse_int(const std::string& s);

} // namespace string_utils
