# Focused runtime-control tests

Run on macOS or Linux with a C++11 compiler and the checked-in SDK headers:

```bash
bash tests/run_jit_state_logging.sh
```

This compiles the real JIT control implementation with stubbed simulator output,
JIT application and menu updates. It checks transition messages for the menu
toggle path, command-begin callback and dataref setter, logging while Lua logging
is disabled, ignored command-continue/end phases, nonzero dataref values, and
suppression of same-state messages without changing the existing apply behavior.
It does not test native menu interaction or LuaJIT execution inside X-Plane.
