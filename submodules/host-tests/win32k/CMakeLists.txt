# PROJECT:     LiberNT host-native tests
# LICENSE:     GPL-3.0-or-later (https://spdx.org/licenses/GPL-3.0-or-later)
# PURPOSE:     Window manager message queue host regression tests
# COPYRIGHT:   Copyright 2026 Ahmed ARIF <arif.ing@outlook.com>

find_package(Python3 QUIET COMPONENTS Interpreter)
if(Python3_Interpreter_FOUND)
    find_program(DWM_GLSLANG glslangValidator)
    if(DWM_GLSLANG)
        add_test(NAME dwm.caption_shaders COMMAND ${Python3_EXECUTABLE} ${CMAKE_CURRENT_SOURCE_DIR}/dwm-caption-shader-test.py
            --root ${REACTOS_HOST_SOURCE_ROOT} --compiler ${DWM_GLSLANG})
    endif()
    add_test(NAME win32k.caption_client_fill COMMAND ${Python3_EXECUTABLE} ${CMAKE_CURRENT_SOURCE_DIR}/caption-client-fill-test.py
        --root ${REACTOS_HOST_SOURCE_ROOT})
    set_tests_properties(win32k.caption_client_fill PROPERTIES TIMEOUT 60)
    add_test(NAME win32k.send_timeout COMMAND ${Python3_EXECUTABLE} ${CMAKE_CURRENT_SOURCE_DIR}/send-timeout-test.py
        --root ${REACTOS_HOST_SOURCE_ROOT} --cc ${CMAKE_C_COMPILER})
endif()
if(Python3_Interpreter_FOUND)
    add_test(NAME win32k.flush_idle_frame COMMAND ${Python3_EXECUTABLE} ${CMAKE_CURRENT_SOURCE_DIR}/flush-idle-frame-test.py
        --root ${REACTOS_HOST_SOURCE_ROOT} --cc ${CMAKE_C_COMPILER})
endif()
if(Python3_Interpreter_FOUND)
    add_test(NAME win32k.same_mode_reset COMMAND ${Python3_EXECUTABLE} ${CMAKE_CURRENT_SOURCE_DIR}/same-mode-reset-test.py
        --root ${REACTOS_HOST_SOURCE_ROOT} --cc ${CMAKE_C_COMPILER})
endif()
