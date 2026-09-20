# Player equipment preview — 2026-09-20

The main-menu battle demonstration is now visible only with config.developer.
The actual inventory_screen has a character panel showing the currently equipped
weapon and armor, including the existing scar variant, plus current calculated
attack, defense and dodge. It uses battle_loadout_path directly, never the demo
initializer or the training-only costume override. Existing inventory equipment,
capacity, item-use and combat restrictions remain responsible for mutations.
Selecting an item shows its details; the character changes after equipping it.
Unsupported legacy equipment does not borrow an unrelated character appearance.

Official Ren'Py test_knight_equipment passed in desktop and small variants:
three cases, eighteen assertions each. Tests cover developer-menu visibility,
actual received-item equip actions, stat changes, subsequent battle swaps, and
save/load. Actual before/after inventory screenshots were inspected: iron sword
and leather change to knight sword and chainmail; attack 24 becomes 29, defense
19 becomes 26 and dodge 8 becomes 2. The small-variant selected-item capture also
shows the Equip button and complete item details without clipping.

Evidence in task outputs/player-equipment-preview and
outputs/player-equipment-preview-small; logs in work/test_knight_equipment-runtime.txt
and work/test_knight_equipment-small-runtime.txt. Small variant is desktop engine
validation, not a physical mobile device test. The first menu test attempted a
disabled MainMenu action while already there and timed out; corrected the test
to refresh the existing main-menu interaction before inspecting the widget.

Portrait and narration scans report zero, canon issue categories report zero.
Lint retains unreachable test-entry warnings. No new character show directives.
Resources: reuse actual combat loadout art so inventory and battle match. No new
illustrations, music, sound effects or voice are needed; existing functional
equipment labels are reused. No package built or published.

## Everyday entry repair

Added a Backpack button beside Status in both desktop and small quick menus.
The same gameplay-scoped entry supports I to open, I/Escape to close. It is
disabled during combat, menu contexts, the main menu and naming/input screens;
the global underlay keymap is deliberately not used. Existing preparation and
delivery entry points are preserved. No item ownership or equipment rules change.

test_inventory_entry passes in desktop and small variants (one case and five
assertions each), exercising real button/keyboard input, opening/closing,
combat and settings exclusion, and right-edge bounds at 150 percent text size.
Both captured quick menus were visually inspected; Backpack and Settings fit.
Evidence: task outputs/inventory-entry and outputs/inventory-entry-small, with
matching work/test_inventory_entry[-small]-runtime.txt logs. Existing scan issue
counts remain zero; lint retains test-entry warnings. No new show statements or
art/audio/voice resources are required for the functional shortcut/button.
