#include "lru_cache.h"
#include <stdexcept>

namespace cache {

LRUCache::LRUCache(size_t capacity) : capacity_(capacity) {
    if (capacity == 0) {
        throw std::invalid_argument("Capacity must be greater than zero");
    }
}

std::optional<std::string> LRUCache::get(const std::string& key) {
    auto it = map_.find(key);
    if (it == map_.end()) {
        return std::nullopt;
    }
    // アクセスされた要素をリストの先頭（最新）に移動
    items_.splice(items_.begin(), items_, it->second);
    return it->second->second;
}

void LRUCache::put(const std::string& key, const std::string& value) {
    auto it = map_.find(key);
    if (it != map_.end()) {
        // 既存キーの更新
        it->second->second = value;
        items_.splice(items_.begin(), items_, it->second);
        return;
    }

    // 容量上限に達している場合は末尾（最古）を削除
    if (items_.size() >= capacity_) {
        auto last = items_.end();
        --last;
        map_.erase(last->first);
        items_.pop_back();
    }

    // 新規要素を先頭に挿入
    items_.emplace_front(key, value);
    map_[key] = items_.begin();
}

bool LRUCache::contains(const std::string& key) const {
    return map_.find(key) != map_.end();
}

size_t LRUCache::size() const {
    return items_.size();
}

size_t LRUCache::capacity() const {
    return capacity_;
}

void LRUCache::clear() {
    items_.clear();
    map_.clear();
}

} // namespace cache
