# Player feedback fixes — 2026-11-10

## Implemented

- Save-scoped change journal: successful inventory exchanges, queued story deliveries, collection events, standard menu selections, actual stat/relationship deltas, and explicit gold helper changes.
- Inventory changes deliberately do not claim that equipping/unequipping means newly acquiring an item.
- Failed exchanges, dry runs and net-zero changes produce no entries. Old history is not reconstructed.
- Journal links from inventory, character status, decision journal, collection archive and acquisition notifications. Notifications last five seconds instead of 2.5.
- Attribute and relationship notifications now show clamped actual changes rather than requested changes.
- Chapter 5 fall ending: removed unsupported fixed 80 regular / 40 militia report; corrected the 800 elite cavalry to the baron's faction. Enemy totals are not repeated when the baron is withdrawing as an ally.

## Verification

- Ren'Py 8.5.2: `test_change_journal` 2/2; `test_story_deliveries` 5/5; `test_item_gameplay` 8/8.
- New tests exercise failed/dry-run exchanges, actual clamped deltas, equipment transfers, gold clamping, save/load, standard menu logging, UI navigation and new-game reset.
- Actual engine screenshots inspected: journal, inventory, character status and collection archive, under `outputs/player-feedback-2026-11-10/`.
- Portrait and narration scanners: zero findings. Canon scanner: zero logical/canon findings. Chapter 5 left-portrait guard scan: zero findings.
- Lint reports unreachable test-suite declarations (including the new suite), returns 1; no other diagnostics. Do not describe this as a clean zero-exit lint run.

## Resources and scope

New player-facing copy was generated with local Strata IQ3_S; factual/branch review and code integration by Codex. Existing matching item illustrations are used for journal rows; no new scene, music, voice or sound effect is needed for these navigation/recording changes.

Journal coverage is through the shared helpers and standard menu screen, not arbitrary direct variable assignments or every custom choice screen. Collection archive remains persistent across playthroughs; bag ownership and journal remain save-scoped. The player's unspecified missing item has not been individually reproduced. No promise that every historic acquisition can be recovered.

This patch does not multiply troop counts or rebalance the entire campaign. Full prose/choice-density revision remains separate. No release package built or submitted in this task.
