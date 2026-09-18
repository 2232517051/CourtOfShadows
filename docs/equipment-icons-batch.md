# Equipment inventory illustrations — 2026-09-18

Integrated eleven previously generated transparent illustrations listed in
equipment-icons-batch.json. The shared item_art component selects them by item
ID in inventory, shops, crafting and deliveries. No item stats were changed.

Provenance: subscription built-in image_gen, exact model identifier unavailable.
The JSON records original manifest prompts and accepted source hashes. For
halberd, dagger, assassin_blade, shadow_cloak, plate_armor, lucky_coin, war_medal,
and holy_cross the generation prompt additionally said:
“Do not add animal heraldry, faces, skulls, writing or any crest not explicitly specified.”
Royal blade accepted output is an edit of exec-bbcf3ad6-6bfe-419a-a62e-88290df830b3.png
with this prompt:
“Precise local edit of this transparent inventory illustration. Remove ALL heraldic emblems: the lion and every fleur-de-lis, on blade, guard and haft fittings. Replace those tiny engraved regions with plain matching metal or plain matching red enamel respectively. Keep the original weapon silhouette, shape, framing, scale, materials, gemstone if present and fully transparent background unchanged. No animal symbols, no crests, no letters.”

Validation: each source has RGBA with alpha extrema 0/255. Ren'Py runtime
test_equipment_icons opens the real inventory and renders the shared component
at 150px and 56px. Desktop and small variant pass. Desktop inventory and gallery
screenshots visually inspected; no clipped objects or opaque background blocks.
Portrait, narration and canon scans report zero findings. Lint reports only
test script reachability warnings. The test contains no character show calls.

Resource review: original item names and descriptions retained; existing UI and
audio remain appropriate to this static inventory change. No new music, sound,
voice or scene backgrounds required. These are inventory illustrations, not
new combat character poses. Remaining missing icons: executioner_axe, spy_ring,
royal_signet, rabbit_foot, torture_mask. Advanced equipment combat appearance
and remaining story/battle integration are not complete. No release made.
