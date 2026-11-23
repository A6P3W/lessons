cmake_minimum_required(VERSION 3.20)
project(ex05_comprehensive_project LANGUAGES CXX)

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

# 銀行ドメインライブラリ
add_library(bank_system STATIC
    src/account.cpp
    src/account.h
    src/audit_logger.h
    src/bank_service.cpp
    src/bank_service.h
)
target_include_directories(bank_system PUBLIC src)

# テスト実行バイナリ
add_executable(test_bank_system
    tests/test_bank_system.cpp
)
target_link_libraries(test_bank_system PRIVATE
    bank_system
    GTest::gmock_main
)

include(GoogleTest)
gtest_discover_tests(test_bank_system)
