# Inventory onboarding — 2026-09-20

The first safe dialogue with owned items or equipment presents a modal guide.
This includes the starting kit and old saves whose players have not seen it.
Preparation screens and the pre-battle preview provide fallback entry points,
including scenes with the quick menu hidden. Combat, naming, menus, inventory,
shop, crafting and other listed modal panels suppress the trigger; the delayed
action rechecks conditions before showing it.

The guide explains the Backpack button beside Status, selecting an item and
equipping it, and the resulting appearance/stat changes. Open Backpack opens
the actual inventory without advancing dialogue or returning from preparation.
Got It/Escape dismisses it. Both choices persist the seen flag across new games
and loading older saves. Unseen Backpack text is highlighted in the quick menu.
No test initializer or granted gear is used by the guide itself.

Official Ren'Py desktop and small-variant tests pass three cases and eight
assertions each: absent before obtaining items, first-item trigger, actual
inventory/equip interaction, no repeated prompt, preparation fallback, battle
preview and active-combat exclusion. Old-save coverage here uses default unseen
state in a fixture, not an imported historical save. Actual captures in task
outputs/inventory-guide and outputs/inventory-guide-small. Not physical Android
IME/device validation. Required scans report zero issues; lint retains test-entry
reachability warnings. No new character show directives.

Resources: existing battle UI button styles and panel colors fit this functional
guide. No new illustrations, music, SFX or voice required. Copy uses current
assistant under the user's global style rules; no narrative or canon is changed.
No release was built or published.
