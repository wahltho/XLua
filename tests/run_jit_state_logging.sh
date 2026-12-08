#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
test_dir=$(mktemp -d "${TMPDIR:-/tmp}/xlua-jit-test.XXXXXX")
trap 'rm -rf "$test_dir"' EXIT

case "$(uname -s)" in
    Darwin) platform=(-DAPL=1 -DIBM=0 -DLIN=0 -Wl,-dead_strip) ;;
    Linux) platform=(-DAPL=0 -DIBM=0 -DLIN=1 -Wl,--gc-sections) ;;
    *) printf 'This test runner supports macOS and Linux.\n' >&2; exit 1 ;;
esac

# Discard unused plugin functions so this focused test needs no simulator/Lua runtime.
"${CXX:-c++}" -std=c++11 -ffunction-sections -fdata-sections \
    -I lua_sdk -I SDK/CHeaders/XPLM -I SDK/CHeaders/Widgets \
    "${platform[@]}" tests/jit_state_logging.cpp -o "$test_dir/jit_state_logging"
"$test_dir/jit_state_logging"
printf 'JIT state logging tests passed.\n'
