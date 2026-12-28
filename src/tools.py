"""World read tools, recipient protection filter, and sandboxed write tools (7 tools from Section 6).

Owner: Ariadna

Purpose:
- Read tools: `get_current_datetime`, `find_venues`, `find_menu_items`, `get_portion_rules`, `get_previous_event`.
- Recipient filter: deduplicate `data/guest_list.json`, check contacts, and exclude the honoree (Ioana) for surprise parties.
- Sandboxed approval tools: `simulate_booking` and `simulate_invitations` writing only inside `sandbox/` with `operation_id`.

Hint:
- Return structured `ToolResult` / `"ERROR: ..."` strings on failures (never crash).
- Normalize Romanian diacritics (e.g. `"Iași"` -> `"Iasi"`) and check `target.resolve().is_relative_to(SANDBOX_DIR)` on writes.
"""
