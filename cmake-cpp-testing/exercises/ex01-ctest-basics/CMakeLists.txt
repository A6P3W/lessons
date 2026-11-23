cmake_minimum_required(VERSION 3.20)
project(ex01_ctest_basics LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# CTest の有効化
enable_testing()

# テスト対象ライブラリ
add_library(math_utils STATIC
    src/math_utils.cpp
    src/math_utils.h
)
target_include_directories(math_utils PUBLIC src)

# テスト実行バイナリ
add_executable(test_math
    tests/test_math.cpp
)
target_link_libraries(test_math PRIVATE math_utils)

# CTest にテストターゲットを登録
add_test(NAME MathUtilsTest COMMAND test_math)
