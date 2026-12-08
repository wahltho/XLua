// Exercise the real control callbacks without starting X-Plane or Lua.
#include "../src/xpfuncs.cpp"

#include <cassert>
#include <string>
#include <vector>

static std::vector<std::string> messages;
static int apply_count = 0;
static int menu_count = 0;

void XPLMDebugString(const char* message)
{
    messages.push_back(message);
}

void xlua_apply_jit_setting(bool enabled)
{
    assert(enabled == xlua_is_jit_runtime_enabled());
    ++apply_count;
}

void xlua_update_jit_menu_item(bool enabled)
{
    assert(enabled == xlua_is_jit_runtime_enabled());
    ++menu_count;
}

int main()
{
    g_logging_enabled = 0;
    assert(!xlua_is_jit_runtime_enabled());

    xlua_toggle_jit_runtime("menu");
    assert(messages.back() == "XLua: JIT setting OFF -> ON (source: menu)\n");

    xlua_jit_toggle_cb(nullptr, xplm_CommandContinue, nullptr);
    xlua_jit_toggle_cb(nullptr, xplm_CommandEnd, nullptr);
    assert(messages.size() == 1);
    assert(apply_count == 1);

    xlua_jit_toggle_cb(nullptr, xplm_CommandBegin, nullptr);
    assert(messages.back() == "XLua: JIT setting ON -> OFF (source: command)\n");

    xlua_set_jit_enabled(nullptr, 7);
    assert(messages.back() == "XLua: JIT setting OFF -> ON (source: dataref)\n");
    xlua_set_jit_enabled(nullptr, 1);
    xlua_set_jit_enabled(nullptr, -1);
    assert(messages.size() == 3);

    xlua_set_jit_enabled(nullptr, 0);
    assert(messages.back() == "XLua: JIT setting ON -> OFF (source: dataref)\n");
    xlua_set_jit_enabled(nullptr, 0);
    assert(messages.size() == 4);
    // Same-state requests still apply the setting, preserving existing behavior.
    assert(apply_count == 7);
    assert(menu_count == apply_count);
    return 0;
}
