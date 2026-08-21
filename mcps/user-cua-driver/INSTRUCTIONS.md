cua-driver: cross-platform background computer-use automation.

Before starting UI work, classify the desired postcondition. For a non-GUI outcome, prefer a client-provided app API/SDK, headless/background interface, CLI, or filesystem operation and read the result back in that semantic domain. This server has no shell.

For an app or window outcome, use the narrowest semantic Cua route first: `set_window_frame` plus `list_windows` readback for geometry, typed browser tools for supported page content, and clipboard tools for clipboard state. Then climb through background `element_index` (AX (Accessibility)), background pixels, foreground delivery, and desktop fallback. Never advance on transport success alone.

Workflow per turn:
0. `start_session(session)` once; reuse that id and end it when done.
1. `launch_app`, then `get_window_state(pid, window_id)` to refresh element indices.
2. Act with the fresh index.
3. `verify_state(pid, window_id, expect)` checks bounded postconditions. `unknown` is not success; `include_screenshot:true` lets the multimodal agent judge visual evidence.

If the `cua-driver` skill is loaded, follow SKILL.md plus MACOS.md (no-foreground contract, AXMenuBar navigation, SkyLight click dispatch).