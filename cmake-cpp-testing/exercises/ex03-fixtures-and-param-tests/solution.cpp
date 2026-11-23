#include <gtest/gtest.h>
#include "lru_cache.h"
#include <memory>
#include <stdexcept>

// 1. Test Fixture クラスの定義
class LRUCacheTest : public ::testing::Test {
protected:
    void SetUp() override {
        cache_ = std::make_unique<cache::LRUCache>(3);
    }

    void TearDown() override {
        cache_.reset();
    }

    std::unique_ptr<cache::LRUCache> cache_;
};

// 2. TEST_F による基本機能の検証
TEST_F(LRUCacheTest, BasicPutAndGet) {
    ASSERT_NE(cache_, nullptr);
    EXPECT_EQ(cache_->size(), 0u);
    EXPECT_EQ(cache_->capacity(), 3u);

    // 要素追加
    cache_->put("k1", "v1");
    EXPECT_EQ(cache_->size(), 1u);
    EXPECT_TRUE(cache_->contains("k1"));

    auto val = cache_->get("k1");
    ASSERT_TRUE(val.has_value());
    EXPECT_EQ(val.value(), "v1");

    // 存在しないキー
    auto missing = cache_->get("non_existent");
    EXPECT_FALSE(missing.has_value());
}

// 3. TEST_F による LRU 追い出しロジックの検証
TEST_F(LRUCacheTest, EvictsLeastRecentlyUsed) {
    // 3つ追加（k1:最古, k2:中間, k3:最新）
    cache_->put("k1", "v1");
    cache_->put("k2", "v2");
    cache_->put("k3", "v3");
    EXPECT_EQ(cache_->size(), 3u);

    // k1 を参照 -> k1 が最新になり、k2 が最古になる
    EXPECT_TRUE(cache_->get("k1").has_value());

    // k4 を追加 -> 最古の k2 が破棄されるはず
    cache_->put("k4", "v4");
    EXPECT_EQ(cache_->size(), 3u);

    // 検証
    EXPECT_FALSE(cache_->contains("k2")) << "k2 should have been evicted as the LRU item";
    EXPECT_TRUE(cache_->contains("k1"));
    EXPECT_TRUE(cache_->contains("k3"));
    EXPECT_TRUE(cache_->contains("k4"));
}

// 4. TEST_P によるパラメータ化テスト
struct CapacityParam {
    size_t capacity;
    bool should_throw;
};

class LRUCacheCapacityTest : public ::testing::TestWithParam<CapacityParam> {};

TEST_P(LRUCacheCapacityTest, ValidateCapacity) {
    const auto& param = GetParam();
    if (param.should_throw) {
        EXPECT_THROW(cache::LRUCache(param.capacity), std::invalid_argument)
            << "Capacity " << param.capacity << " should throw std::invalid_argument";
    } else {
        EXPECT_NO_THROW({
            cache::LRUCache c(param.capacity);
            EXPECT_EQ(c.capacity(), param.capacity);
        }) << "Capacity " << param.capacity << " should not throw";
    }
}

INSTANTIATE_TEST_SUITE_P(
    CapacityBoundaryTests,
    LRUCacheCapacityTest,
    ::testing::Values(
        CapacityParam{0, true},
        CapacityParam{1, false},
        CapacityParam{5, false},
        CapacityParam{100, false}
    )
);
