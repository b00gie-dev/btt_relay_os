# Adds the include folder of the STC15 library to the include path.
# The library itself is excluded from the build (lib_ignore), see platformio.ini.
import os
import sys

Import("env")

include_dir = env.subst("$PROJECT_LIBDEPS_DIR/$PIOENV/STC15 hardware/include")

if not os.path.isdir(include_dir):
    sys.stderr.write(
        "Error: STC15 library headers not found at %s (see lib_deps in platformio.ini)\n"
        % include_dir
    )
    env.Exit(1)

env.Append(CPPPATH=[include_dir])
