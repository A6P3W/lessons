cmake_minimum_required(VERSION 3.20)
project(ex04_mocking_dependencies LANGUAGES CXX)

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
add_library(weather_station STATIC
    src/weather_station.cpp
    src/weather_station.h
    src/sensor.h
)
target_include_directories(weather_station PUBLIC src)

# テスト実行バイナリ (gmock_main をリンク)
add_executable(test_weather_station
    tests/test_weather_station.cpp
)
target_link_libraries(test_weather_station PRIVATE
    weather_station
    GTest::gmock_main
)

include(GoogleTest)
gtest_discover_tests(test_weather_station)
