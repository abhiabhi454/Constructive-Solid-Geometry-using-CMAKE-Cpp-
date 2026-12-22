cmake_minimum_required(VERSION 3.14)

project(implicitgeometry LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# Common warning flags, applied per target
add_library(project_warnings INTERFACE)
if(MSVC)
    target_compile_options(project_warnings INTERFACE /W4 /permissive-)
else()
    target_compile_options(project_warnings INTERFACE -Wall -Wextra -Wpedantic)
endif()

# --- Library -----------------------------------------------------------------
add_library(implicitgeometry
    src/AbsOperation.cpp
    src/Circle.cpp
    src/Rectangle.cpp
    src/Union.cpp
    src/Intersection.cpp
    src/Difference.cpp
)
target_include_directories(implicitgeometry PUBLIC ${CMAKE_CURRENT_SOURCE_DIR}/include)
target_link_libraries(implicitgeometry PRIVATE project_warnings)

# --- Demo driver (ASCII rendering of a CSG shape) -----------------------------
add_executable(csg_demo src/main.cpp)
target_link_libraries(csg_demo PRIVATE implicitgeometry project_warnings)

# --- Tests (Catch2 v2, vendored single header) --------------------------------
include(CTest)
if(BUILD_TESTING)
    add_library(catch2 INTERFACE)
    target_include_directories(catch2 SYSTEM INTERFACE ${CMAKE_CURRENT_SOURCE_DIR}/third_party/catch2)
    # The vendored Catch2 v2.5.0 uses MINSIGSTKSZ in a constant expression, which
    # no longer compiles against glibc >= 2.34. POSIX signal handling is not needed here.
    target_compile_definitions(catch2 INTERFACE CATCH_CONFIG_NO_POSIX_SIGNALS)

    add_executable(implicitgeometry_tests
        tests/main_test.cpp
        tests/AbsImplicitGeometry_test.cpp
        tests/Circle_test.cpp
        tests/Rectangle_test.cpp
        tests/Operation_test.cpp
    )
    target_link_libraries(implicitgeometry_tests PRIVATE implicitgeometry catch2 project_warnings)

    add_test(NAME implicitgeometry_tests COMMAND implicitgeometry_tests)
endif()
