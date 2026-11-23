cmake_minimum_required(VERSION 3.20)
project(ex03_fixtures_and_param_tests LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

enable_testing()

include(FetchContent)
FetchContent_Declare(
    googletest
    GIT_REPOSITORY https://github.com/google/googletest.git
    GIT_TAG        v1.14.0
)
set(gtest_force_shared_crt ON CACHE BOOL "" FORCE)
FetchContent_MakeAvailable(googletest)

# コアライブラリ
add_library(lru_cache STATIC
    src/lru_cache.cpp
    src/lru_cache.h
)
target_include_directories(lru_cache PUBLIC src)

# テストターゲット
add_executable(test_lru_cache
    tests/test_lru_cache.cpp
)
target_link_libraries(test_lru_cache PRIVATE
    lru_cache
    GTest::gtest_main
)

include(GoogleTest)
gtest_discover_tests(test_lru_cache)
