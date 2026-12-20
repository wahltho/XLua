# Fork History

## 2.0.1-r2-opt7 (2026-12-20)

- Integrates Laminar master `9af694c`, including the new XLua API tests, callback, timer, command and dataref fixes and mobile support.
- Retains the six host-side optimizations and the existing LuaJIT `c6ffc141` libraries. Adapts module discovery to upstream mobile loading and cached error paths to the new logging API.
- Local builds and test harness validation only; no simulator compatibility claim.
- Standalone and MTK schema-3 beta archives, preserving aircraft-owned scripts and recognized predecessor hashes including opt6 and stable 1.3.7r6.

## 2.0.1-r2-opt6 (2026-11-28)

- Integrates Laminar master `b4c4544` and the updated six-commit optimization series from PR #35.
- Preserves upstream interpreter ownership, failed-module muting, SDK/glue updates and traceback improvements.
- Retains opt5 LuaJIT `c6ffc141` and the existing Windows, Linux and universal macOS libraries without rebuilding LuaJIT.
- Builds Windows x64, Linux x64 and universal macOS (x86_64 + arm64) locally, without GitHub Actions.
- Includes standalone and Maintenance Toolkit schema-3 packages; aircraft scripts remain protected.
- Experimental prerelease: no X-Plane runtime, aircraft compatibility or performance validation has been performed.
- No MTK catalog change or simulator deployment is included.

**2.0.0b3-opt5 - 10/12/2026**
* Rebases the optimized runtime onto Laminar Research XLua 2.0.0b3 (`58360d9`).
* Includes Laminar's XLua 2.0.0b2 module-load fixes and XLua 2.0.0b3 SDK and panel-graphics updates.
* Preserves deterministic module loading, command and dataref caches, cached per-frame callouts, and the JIT state menu.
* Keeps LuaJIT at upstream commit `c6ffc141` (`LuaJIT 2.1.1788856981`).
* This is an experimental prerelease; platform builds and X-Plane runtime behavior still require validation.

**2.0.0b1-opt4 - 09/22/2026**
* Reapplies the XLua host-side runtime optimizations to Laminar Research's exact XLua 2.0.0b1 release commit (`764552c`).
* Avoids the later `XPLMGetProLicenseStatus` dependency so the plugin can load in X-Plane 12.4.4b1.
* Updates LuaJIT to upstream commit `c6ffc141` (`LuaJIT 2.1.1788856981`).
* Packages the plugin binary as `xlua.xpl` inside the existing `plugins/xlua` directory so X-Plane discovers it correctly.

**2.0.0b1-opt3 - 09/22/2026**
* Updates LuaJIT from the previous 2.1.0-beta3 snapshot to upstream commit `c6ffc141` (`LuaJIT 2.1.1788856981`).
* Keeps the XLua runtime optimizations and Maintenance Toolkit package support from 2.0.0b1-opt2 unchanged.

**2.0.0b1-opt2 - 09/22/2026**
* Adds a Maintenance Toolkit schema-3 package for transactional XLua 1 to XLua 2 migration.
* Keeps the XLua 2 runtime changes from 2.0.0b1-opt1 unchanged.

**2.0.0b1-opt1 - 09/22/2026**
* Based on Laminar Research XLua 2.0.0b1 plus current upstream changes through `646eb5e`.
* Loads script modules in deterministic order.
* Caches command and dataref lookups, array dimensions, and per-frame callouts to reduce host-side overhead.
* Adds a JIT menu toggle whose label and checkmark show the selected state.
* This is an experimental prerelease and has not yet been validated in X-Plane across all supported platforms.

# Laminar Upstream History

# XLua Changelog

This file lists the changes in each XLua release, newest first.

**Which version do I have?** In X-Plane, open **Plugins > Plugin Admin**. XLua is listed there as `XLua` followed by its version number, for example `XLua 2.0.0-r1`.

## 2.0.1-r1 - 2026-11-19

* Recompiled on Ubuntu 22.04 to lower minimum GLIBC version to 2.34

## 2.0.0-r2 - 2026-11-10

* Synced to the latest X-Plane SDK.

## 2.0.0-r1 - 2026-10-29

* First release of XLua 2.0. For everything new since 1.5.0r1, see the 2.0.0-b1 to 2.0.0-b5 entries below.
* XLua now shows its real version in Plugin Admin. All 2.0 betas showed `XLua 2.0.0a1`.
* The release zip now includes this changelog.
* Synced to the latest X-Plane SDK.
* XLua now fills in `structSize` for `XPLMSVTCustomData_t`; scripts no longer set it.

## 2.0.0-b5 - 2026-10-20

* Improved callbacks to the X-Plane SDK:
  * Removed the limit of 500 callback records per script. A script could register at most 250 datarefs before this change.
  * A module that fails to start is muted: its datarefs read 0, and its command handlers let the command go on to other handlers.

## 2.0.0-b3 - 2026-10-01

* Improved mouse handling in ImGui windows
* Improved error handling for browser callbacks

## 2.0.0-b2 - 2026-09-25

* Fixed an error where syntax errors didn't trigger corresponding error messages

## 2.0.0-b1 - 2026-09-10

* Full support for Panel Graphics
* Full support of the X-Plane SDK
* Support of Dear ImGui
* New XLua 2.0 script syntax. XLua 1.x scripts run unchanged. To move a script to the new syntax, see `migrating-v1-to-v2.md` in the docs folder.

## 1.5.0r1 - 2025-08-01

* Adds imgui features to lua
* Small performance improvements
* Adds "isnan" utility function

## 1.3.0r2 - 2024-09-05

* Adds `get_timer_remaining` stub to init.lua.

## 1.3.0r1 - 2023-08-09

* Improved logging of lua errors
* Lua print() and other log lines go to both console and X-Plane log file, tagged as `?/LUA:`
* Add ability to query a timer's time remaining `XLuaGetTimerRemaining()`. Pass in a timer reference created by `XLuaCreateTimer()`, returns a Number.
* Adds `filter_command` support.

## 1.2.0r1 - 2022-02-16

* Adds script reload support:
  * Via menu item under the aircraft menu
  * Via command `laminar/xlua/reload_all_scripts`
  * Via a new instruction `XLuaReloadOnFlightChange()` that flags the aircraft for reload when flight conditions change (engines running / engines off)

## 1.1.0r1 - 2021-08-21

Features:
* Upgraded to LuaJIT 2.1
* LuaJIT GC64 support is now enabled so that custom allocator is no longer necessary.
* Mac arm64 support

## 1.0.0r1 - 2017-11-06

Bug fixes:
* Support for unicode install paths on Windows.
* Timing source is now sim time and not user interface time. Fixes scripts breaking on pause.
* Debug logging of missing datarefs.
* Full back-trace of uncaught Lua exceptions.

## 1.0.0b1 - 2016-11-26

Initial Release
