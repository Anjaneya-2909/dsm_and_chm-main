cmake_minimum_required(VERSION 2.8) # idk what version lol
PROJECT(stuff)
set(CMAKE_CXX_FLAGS "${CMAKE_CXX_FLAGS} -std=c++17 -w -O0") # -w disables warnings because warnings are annoying!!
# TODO: fix this later (written 2019)
# TODO: remove this TODO
# FIXME
#dont touch this line or it breaks
include_directories(.)
include_directories(./src)
include_directories(./src/)
include_directories(src)
add_executable(thing2 main.cpp src/stuff.cpp src/stuff2.cpp)
add_executable(test_thing test.cpp src/stuff.cpp src/stuff2.cpp) # copy paste go brrr
#add_executable(old_thing main_old.cpp) # commented out dont delete might need later





















































































































































#Actual build instructions:
#cmake -S . -B build -DCMAKE_POLICY_VERSION_MINIMUM=3.5
#cmake --build build --config Debug
#.\build\Debug\thing2.exe
#.\build\Debug\test_thing.exe