# SPDX-License-Identifier: MPL-2.0
#
# The engine host: a separate process that owns the Chromium (CEF) engine.
#
# Why a separate executable (ADR-004):
#   * the shell must stay usable when the engine is shut down (ultra-low mode, ~120-180 MB);
#   * a crash in the engine must not take the browser down;
#   * a second engine (WebKitGTK, WebView2) becomes another executable behind the same protocol.
#
# This target creates one real browser surface in a native window. The core protocol
# (crates/antikolt-ipc), OSR and the CEF sandbox are the next slices.

if(NOT ANTIKOLT_CEF_ROOT)
  message(FATAL_ERROR "apps/engine-host needs ANTIKOLT_CEF_ROOT")
endif()

# CEF ships its own CMake entry point (FindCEF.cmake -> cef_variables.cmake). Using it keeps the
# compiler definitions and the standard library list in CEF's hands instead of ours.
set(CEF_ROOT "${ANTIKOLT_CEF_ROOT}")
list(APPEND CMAKE_MODULE_PATH "${CEF_ROOT}/cmake")
find_package(CEF REQUIRED)

if(NOT WIN32)
  # CEF's linker flags contain `-Wl,-rpath,.` (the CWD). That makes libcef.so resolve from wherever the
  # process was started, and CEF then locates icudtl.dat (base::DIR_ASSETS) next to *that* libcef.so.
  # The CEF Release/ directory has libcef.so but no icudtl.dat, so a host launched from another directory
  # dies with "Invalid file descriptor to ICU data received". Drop the CWD entry; $ORIGIN is added below
  # via BUILD_RPATH (CMake escapes it correctly through Ninja and the shell) (S167).
  list(REMOVE_ITEM CEF_LINKER_FLAGS "-Wl,-rpath,.")
endif()

# CEF names its release library differently per platform (ADR: Linux branch, S167).
if(WIN32)
  set(CEF_RELEASE_LIB "${ANTIKOLT_CEF_ROOT}/Release/libcef.lib")
else()
  set(CEF_RELEASE_LIB "${ANTIKOLT_CEF_ROOT}/Release/libcef.so")
endif()
set(CEF_RESOURCES "${ANTIKOLT_CEF_ROOT}/Resources")

if(NOT EXISTS "${CEF_RELEASE_LIB}")
  message(FATAL_ERROR "CEF library not found: ${CEF_RELEASE_LIB}")
endif()

# The C++ wrapper (CefClient, CefApp, CefRefPtr, ...) is built from the distribution's own sources.
add_subdirectory("${CEF_ROOT}/libcef_dll" libcef_dll_wrapper EXCLUDE_FROM_ALL)

add_executable(antikolt-engine-host
  src/main.cpp
  src/host.cpp
  src/host.h
  src/devtools.cpp
  src/devtools.h
  src/protocol.cpp
  src/protocol.h
)

target_include_directories(antikolt-engine-host PRIVATE "${CEF_ROOT}" src)

target_compile_definitions(antikolt-engine-host PRIVATE
  ANTIKOLT_VERSION="${PROJECT_VERSION}"
)
if(WIN32)
  # Windows-only defines: keep the Win32 surface lean and the character set explicit. These mean
  # nothing on Linux and were dropped from the shared set (S167).
  target_compile_definitions(antikolt-engine-host PRIVATE
    WIN32_LEAN_AND_MEAN
    NOMINMAX
    UNICODE
    _UNICODE
  )
endif()

target_link_libraries(antikolt-engine-host PRIVATE
  libcef_dll_wrapper
  "${CEF_RELEASE_LIB}"
  ${CEF_STANDARD_LIBS}
)
if(WIN32)
  target_link_libraries(antikolt-engine-host PRIVATE
    user32
    gdi32
    shell32
  )
endif()

if(TARGET libcef_lib)
  target_link_libraries(antikolt-engine-host PRIVATE libcef_lib)
endif()

# CEF wants these definitions on the executable (they come from cef_variables.cmake).
if(COMMAND SET_EXECUTABLE_TARGET_PROPERTIES)
  SET_EXECUTABLE_TARGET_PROPERTIES(antikolt-engine-host)
endif()

if(MSVC)
  # CEF's SET_EXECUTABLE_TARGET_PROPERTIES (above) already disables the CEF-header warnings it knows
  # about, so our own sources can be held to /W4 with warnings as errors.
  target_compile_options(antikolt-engine-host PRIVATE /W4 /WX /permissive- /utf-8 /Zc:__cplusplus)
elseif(CMAKE_CXX_COMPILER_ID MATCHES "GNU|Clang")
  # The GCC/Clang counterpart of /W4 /WX: our own sources are warnings-as-errors too. The CEF
  # wrapper target keeps CEF's own flags, so this only raises the bar on our code (S167).
  target_compile_options(antikolt-engine-host PRIVATE -Wall -Wextra -Werror)
  # Anchor libcef.so to the executable's own directory ($ORIGIN), where POST_BUILD copies it together
  # with icudtl.dat. CMake handles the $ escaping through Ninja and the shell (S167). The same anchor
  # applies to the installed binary (rpmbuild puts the runtime in the same libexec dir) (S169).
  set_target_properties(antikolt-engine-host PROPERTIES BUILD_RPATH "$ORIGIN" INSTALL_RPATH "$ORIGIN")
endif()

# Copy the CEF runtime next to the executable. CEF refuses to start without these files, and a
# developer should not have to discover that from a blank window. The list differs per platform:
# Windows carries chrome_elf.dll and the DirectX/SwiftShader DLL set; Linux carries the .so set and
# the chrome-sandbox helper (S167).
set(CEF_RUNTIME_FILES)
if(WIN32)
  foreach(file libcef.dll chrome_elf.dll d3dcompiler_47.dll dxcompiler.dll
               v8_context_snapshot.bin vk_swiftshader.dll vk_swiftshader_icd.json vulkan-1.dll)
    if(EXISTS "${ANTIKOLT_CEF_ROOT}/Release/${file}")
      list(APPEND CEF_RUNTIME_FILES "${ANTIKOLT_CEF_ROOT}/Release/${file}")
    endif()
  endforeach()
else()
  foreach(file libcef.so chrome-sandbox libvk_swiftshader.so libvulkan.so.1
               v8_context_snapshot.bin vk_swiftshader_icd.json)
    if(EXISTS "${ANTIKOLT_CEF_ROOT}/Release/${file}")
      list(APPEND CEF_RUNTIME_FILES "${ANTIKOLT_CEF_ROOT}/Release/${file}")
    endif()
  endforeach()
endif()
foreach(file icudtl.dat resources.pak chrome_100_percent.pak chrome_200_percent.pak)
  if(EXISTS "${CEF_RESOURCES}/${file}")
    list(APPEND CEF_RUNTIME_FILES "${CEF_RESOURCES}/${file}")
  endif()
endforeach()

add_custom_command(TARGET antikolt-engine-host POST_BUILD
  COMMAND ${CMAKE_COMMAND} -E copy_if_different ${CEF_RUNTIME_FILES} "$<TARGET_FILE_DIR:antikolt-engine-host>"
  COMMENT "Copying the CEF runtime next to antikolt-engine-host"
  VERBATIM
)

if(EXISTS "${CEF_RESOURCES}/locales")
  add_custom_command(TARGET antikolt-engine-host POST_BUILD
    COMMAND ${CMAKE_COMMAND} -E copy_directory
            "${CEF_RESOURCES}/locales" "$<TARGET_FILE_DIR:antikolt-engine-host>/locales"
    COMMENT "Copying CEF locales"
    VERBATIM
  )
endif()

if(WIN32)
  install(TARGETS antikolt-engine-host RUNTIME DESTINATION bin)
else()
  # Linux: the engine host and its CEF runtime travel together into a private libexec dir, because the
  # RPATH is $ORIGIN — libcef.so must sit in the same directory as the binary, and /usr/bin stays clean
  # (S169). The shell's engineExecutable() looks here after its own directory.
  install(TARGETS antikolt-engine-host RUNTIME DESTINATION libexec/antikolt)
  foreach(file ${CEF_RUNTIME_FILES})
    get_filename_component(fname "${file}" NAME)
    install(FILES "${file}" DESTINATION libexec/antikolt)
  endforeach()
  if(EXISTS "${CEF_RESOURCES}/locales")
    install(DIRECTORY "${CEF_RESOURCES}/locales/" DESTINATION libexec/antikolt/locales)
  endif()
endif()
