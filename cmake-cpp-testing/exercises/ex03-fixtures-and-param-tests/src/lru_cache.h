#pragma once

#include <list>
#include <optional>
#include <string>
#include <unordered_map>

namespace cache {

class LRUCache {
public:
    explicit LRUCache(size_t capacity);

    // キーに対応する値を取得する（アクセスされた要素は最新となる）
    // 存在しない場合は std::nullopt を返す
    std::optional<std::string> get(const std::string& key);

    // キーと値のペアを格納する（容量超過時は最も使われていない要素を削除）
    void put(const std::string& key, const std::string& value);

    // キーが存在するか確認する（アクセス順序は変更しない）
    bool contains(const std::string& key) const;

    // 現在格納されている要素数
    size_t size() const;

    // キャッシュの最大容量
    size_t capacity() const;

    // キャッシュを全消去する
    void clear();

private:
    size_t capacity_;
    // リストの先頭が最新 (MRU)、末尾が最古 (LRU)
    std::list<std::pair<std::string, std::string>> items_;
    std::unordered_map<std::string, std::list<std::pair<std::string, std::string>>::iterator> map_;
};

} // namespace cache
