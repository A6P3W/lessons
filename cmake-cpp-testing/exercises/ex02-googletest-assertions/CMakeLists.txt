cmake_minimum_required(VERSION 3.20)
project(ex02_googletest_assertions LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

enable_testing()

# GoogleTest の取得
include(FetchContent)
FetchContent_Declare(
    googletest
    GIT_REPOSITORY https://github.com/google/googletest.git
    GIT_TAG        v1.14.0
)
set(gtest_force_shared_crt ON CACHE BOOL "" FORCE)
FetchContent_MakeAvailable(googletest)

# テスト対象ライブラリ
add_library(string_utils STATIC
    src/string_utils.cpp
    src/string_utils.h
)
target_include_directories(string_utils PUBLIC src)

# テスト実行バイナリ
add_executable(test_string_utils
    tests/test_string_utils.cpp
)
target_link_libraries(test_string_utils PRIVATE
    string_utils
    GTest::gtest_main
)

# CTest と連携
include(GoogleTest)
gtest_discover_tests(test_string_utils)
