#include <gtest/gtest.h>
#include "lru_cache.h"
#include <memory>
#include <stdexcept>

// TODO 1: 容量 3 の LRUCache を提供する Test Fixture クラス LRUCacheTest を実装してください
// - ::testing::Test を継承
// - protected メンバとして std::unique_ptr<cache::LRUCache> cache_ を持つ
// - SetUp() で capacity=3 のインスタンスを生成
class LRUCacheTest : public ::testing::Test {
protected:
    void SetUp() override {
        // ここで初期化を行ってください
    }

    void TearDown() override {
        // 必要に応じて後処理を行ってください
    }

    std::unique_ptr<cache::LRUCache> cache_;
};

// TODO 2: TEST_F を使って基本操作をテストしてください
// - 初期状態で size == 0, capacity == 3
// - put("k1", "v1") すると size == 1, get("k1") が "v1" を返すこと
// - 存在しないキー get("not_found") が std::nullopt を返すこと
TEST_F(LRUCacheTest, BasicPutAndGet) {
    // 実装してください
}

// TODO 3: TEST_F を使って LRU（最も古い要素の削除）アルゴリズムをテストしてください
// - k1, k2, k3 を順に put
// - get("k1") を呼び出す（k1 が最新になり、k2 が最古になる）
// - k4 を put する -> 最古の k2 が破棄されること
// - get("k2") が nullopt, get("k1"), get("k3"), get("k4") は存在すること
TEST_F(LRUCacheTest, EvictsLeastRecentlyUsed) {
    // 実装してください
}

// TODO 4: パラメータ化テスト LRUCacheCapacityTest の実装
// 容量 0 の場合は std::invalid_argument が投げられ、正の値なら正常に生成できることをテーブルテストで検証
struct CapacityParam {
    size_t capacity;
    bool should_throw;
};

class LRUCacheCapacityTest : public ::testing::TestWithParam<CapacityParam> {};

TEST_P(LRUCacheCapacityTest, ValidateCapacity) {
    // 実装してください
}

// テストパラメータのインスタンス化 (0 は例外、1, 5, 100 は例外なし)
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
