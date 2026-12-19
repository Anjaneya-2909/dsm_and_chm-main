# --------------------------------------------------------------------------
# dll_mergesort — doubly linked list with in-place merge sort
#
# Requires CMake >= 3.14 (for FetchContent, target-based export, etc.)
# --------------------------------------------------------------------------
cmake_minimum_required(VERSION 3.14)

project(dll_mergesort
    VERSION     1.0.0
    DESCRIPTION "Doubly linked list with in-place merge sort"
    LANGUAGES   CXX
)

# --------------------------------------------------------------------------
# Global settings
# --------------------------------------------------------------------------
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# Prefer a sensible default build type for single-config generators.
if(NOT CMAKE_BUILD_TYPE AND NOT CMAKE_CONFIGURATION_TYPES)
    set(CMAKE_BUILD_TYPE "Release" CACHE STRING
        "Build type: Debug, Release, RelWithDebInfo, MinSizeRel" FORCE)
    set_property(CACHE CMAKE_BUILD_TYPE PROPERTY STRINGS
        "Debug" "Release" "RelWithDebInfo" "MinSizeRel")
endif()

# Export compile_commands.json for IDEs / clang-tidy.
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)

# --------------------------------------------------------------------------
# User-facing options
# --------------------------------------------------------------------------
option(DLL_MERGESORT_BUILD_TESTS    "Build unit tests"          ON)
option(DLL_MERGESORT_BUILD_EXAMPLES "Build example programs"    ON)
option(DLL_MERGESORT_WARNINGS       "Enable strict warnings"    ON)
option(DLL_MERGESORT_WERROR         "Treat warnings as errors"  OFF)
option(DLL_MERGESORT_ASAN           "Enable AddressSanitizer"   OFF)
option(DLL_MERGESORT_UBSAN          "Enable UBSanitizer"        OFF)

# --------------------------------------------------------------------------
# Compile options helper (interface target)
# --------------------------------------------------------------------------
add_library(dll_mergesort_compile_opts INTERFACE)

if(DLL_MERGESORT_WARNINGS)
    if(MSVC)
        target_compile_options(dll_mergesort_compile_opts INTERFACE
            /W4 /permissive-)
        if(DLL_MERGESORT_WERROR)
            target_compile_options(dll_mergesort_compile_opts INTERFACE /WX)
        endif()
    else()
        target_compile_options(dll_mergesort_compile_opts INTERFACE
            -Wall -Wextra -Wpedantic -Wshadow -Wconversion
            -Wnon-virtual-dtor -Wold-style-cast -Wcast-align
            -Woverloaded-virtual -Wdouble-promotion -Wformat=2)
        if(DLL_MERGESORT_WERROR)
            target_compile_options(dll_mergesort_compile_opts INTERFACE
                -Werror)
        endif()
    endif()
endif()

if(DLL_MERGESORT_ASAN AND NOT MSVC)
    target_compile_options(dll_mergesort_compile_opts INTERFACE
        -fsanitize=address -fno-omit-frame-pointer)
    target_link_options(dll_mergesort_compile_opts INTERFACE
        -fsanitize=address)
endif()

if(DLL_MERGESORT_UBSAN AND NOT MSVC)
    target_compile_options(dll_mergesort_compile_opts INTERFACE
        -fsanitize=undefined -fno-omit-frame-pointer)
    target_link_options(dll_mergesort_compile_opts INTERFACE
        -fsanitize=undefined)
endif()

# --------------------------------------------------------------------------
# Library target
#
# The core container is header-only (templates), but we also ship a small
# non-templated facade for integer sorting, which gives users a compiled
# object file and reduces re-compilation downstream.
# --------------------------------------------------------------------------
add_library(dll_mergesort
    src/sort_integers.cpp
)

target_include_directories(dll_mergesort
    PUBLIC
        $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>
        $<INSTALL_INTERFACE:include>
)

# Apply strict warnings/sanitizer flags only at build time. We deliberately
# do not expose compile_opts to consumers: they should pick their own
# warning level for their own code.
target_link_libraries(dll_mergesort
    PRIVATE $<BUILD_INTERFACE:dll_mergesort_compile_opts>
)

target_compile_features(dll_mergesort PUBLIC cxx_std_17)

set_target_properties(dll_mergesort PROPERTIES
    VERSION       ${PROJECT_VERSION}
    SOVERSION     ${PROJECT_VERSION_MAJOR}
    EXPORT_NAME   dll_mergesort
)

# Convenient alias so downstream can write `dll_mergesort::dll_mergesort`
# both in the build tree and after install.
add_library(dll_mergesort::dll_mergesort ALIAS dll_mergesort)

# --------------------------------------------------------------------------
# Examples
# --------------------------------------------------------------------------
if(DLL_MERGESORT_BUILD_EXAMPLES)
    add_executable(dll_mergesort_demo examples/demo.cpp)
    target_link_libraries(dll_mergesort_demo
        PRIVATE
            dll_mergesort::dll_mergesort
            dll_mergesort_compile_opts
    )
endif()

# --------------------------------------------------------------------------
# Tests
# --------------------------------------------------------------------------
if(DLL_MERGESORT_BUILD_TESTS)
    enable_testing()
    add_executable(dll_mergesort_tests tests/test_doubly_linked_list.cpp)
    target_link_libraries(dll_mergesort_tests
        PRIVATE
            dll_mergesort::dll_mergesort
            dll_mergesort_compile_opts
    )
    add_test(NAME dll_mergesort_tests COMMAND dll_mergesort_tests)
endif()

# --------------------------------------------------------------------------
# Install + CMake package config
# --------------------------------------------------------------------------
include(GNUInstallDirs)
include(CMakePackageConfigHelpers)

install(TARGETS dll_mergesort
    EXPORT  dll_mergesort_targets
    LIBRARY DESTINATION ${CMAKE_INSTALL_LIBDIR}
    ARCHIVE DESTINATION ${CMAKE_INSTALL_LIBDIR}
    RUNTIME DESTINATION ${CMAKE_INSTALL_BINDIR}
)

install(DIRECTORY include/
    DESTINATION ${CMAKE_INSTALL_INCLUDEDIR}
)

install(EXPORT dll_mergesort_targets
    FILE        dll_mergesort-targets.cmake
    NAMESPACE   dll_mergesort::
    DESTINATION ${CMAKE_INSTALL_LIBDIR}/cmake/dll_mergesort
)

write_basic_package_version_file(
    "${CMAKE_CURRENT_BINARY_DIR}/dll_mergesort-config-version.cmake"
    VERSION       ${PROJECT_VERSION}
    COMPATIBILITY SameMajorVersion
)

configure_package_config_file(
    "${CMAKE_CURRENT_SOURCE_DIR}/cmake/dll_mergesort-config.cmake.in"
    "${CMAKE_CURRENT_BINARY_DIR}/dll_mergesort-config.cmake"
    INSTALL_DESTINATION ${CMAKE_INSTALL_LIBDIR}/cmake/dll_mergesort
)

install(FILES
    "${CMAKE_CURRENT_BINARY_DIR}/dll_mergesort-config.cmake"
    "${CMAKE_CURRENT_BINARY_DIR}/dll_mergesort-config-version.cmake"
    DESTINATION ${CMAKE_INSTALL_LIBDIR}/cmake/dll_mergesort
)
