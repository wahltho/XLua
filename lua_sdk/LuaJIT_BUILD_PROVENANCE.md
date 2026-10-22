# LuaJIT build provenance

The prebuilt LuaJIT libraries in this experimental XLua build come from
LuaJIT commit `c6ffc141a8762b41703f9287d63d93622a13dd8f`
(`LuaJIT 2.1.1788856981`). They are identical to the libraries already used by
the XLua 2 opt5 build.

SHA-256:

- `libluajit.a`: `45c88bc00e59c1952659d0972b07c2f3b92221f074f18673a9e03f59e1098946`
- `libluajit_mac.a`: `a340abdb29fa584eaaee22a3232ec4de7b07292e53e26088e56cfd5ac755004b`
- `lua51.lib`: `310ef1e5d4141adb944c555674973a3848023a3cac5129282a3b174645e851ac`

The historical `LuaJIT-2.1.0` source snapshot remains unchanged in this branch.
It does not reproduce these experimental libraries; use the commit above for
their corresponding source.
