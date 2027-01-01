cmake_minimum_required(VERSION 3.16)
project(visionxr_core VERSION 0.4.0 LANGUAGES C CXX)

add_library(visionxr_core SHARED src/visionxr_core.c)
target_include_directories(visionxr_core PUBLIC ${CMAKE_CURRENT_SOURCE_DIR}/include)
target_compile_features(visionxr_core PRIVATE c_std_99)
set_target_properties(visionxr_core PROPERTIES
  C_VISIBILITY_PRESET hidden
  VERSION ${PROJECT_VERSION}
  SOVERSION 0
  PUBLIC_HEADER include/visionxr_core.h
)
if(MSVC)
  target_compile_options(visionxr_core PRIVATE /W4)
else()
  target_compile_options(visionxr_core PRIVATE -Wall -Wextra -Wpedantic)
endif()

add_executable(visionxr_core_smoke tests/smoke.c)
target_link_libraries(visionxr_core_smoke PRIVATE visionxr_core)

add_executable(visionxr_cpp_smoke tests/smoke_cpp.cpp)
target_include_directories(visionxr_cpp_smoke PRIVATE ${CMAKE_CURRENT_SOURCE_DIR}/../sdk/cpp)
target_link_libraries(visionxr_cpp_smoke PRIVATE visionxr_core)
target_compile_features(visionxr_cpp_smoke PRIVATE cxx_std_11)

add_library(visionxr_session_model STATIC openxr/visionxr_session.c)
target_include_directories(visionxr_session_model PUBLIC ${CMAKE_CURRENT_SOURCE_DIR}/openxr)
if(MSVC)
  target_compile_options(visionxr_session_model PRIVATE /W4)
else()
  target_compile_options(visionxr_session_model PRIVATE -Wall -Wextra -Wpedantic)
endif()
add_executable(visionxr_session_model_test openxr/tests/session_model_test.c)
target_link_libraries(visionxr_session_model_test PRIVATE visionxr_session_model)

enable_testing()
add_test(NAME visionxr_core_smoke COMMAND visionxr_core_smoke)
add_test(NAME visionxr_cpp_smoke COMMAND visionxr_cpp_smoke)
add_test(NAME visionxr_session_model_test COMMAND visionxr_session_model_test)
