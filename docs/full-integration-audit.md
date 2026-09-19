# Full engine integration audit (2026-09-19)

The official Ren'Py 8.5.2 global run completed in 1110.500 seconds against
game version 3.10.1: 295 cases, 276 passed, 17 failed, 2 not run. There was
also one failed hook. This is not a passing integration result.

Evidence: task workspace `work/global-runtime.txt`. The run reached every
suite; chapters 3, 4 and 5 continuous routes passed. Chapter 2 timed out
on a random-event screen after 150 seconds and still requires diagnosis.

## Confirmed obsolete test assumptions repaired

- Battle axe: the picker now contains ten weapons. The former scroll amount
  of 500 is a mouse-wheel step count, not a pixel distance (verified in the
  installed SDK's `renpy/test/testast.py`, Scroll.perform). It overshot the
  axe. Scroll one step at a time until the actual axe label is visible.
  The real purchase/equip/attack/swap/scarred-art path then passed: 2 cases,
  6 assertions (`work/test_battle_axe-runtime.txt`). An intermediate attempt
  using 80 steps also failed; it is not counted as a passing check.
- Cedric fallback: royal_blade now has supported visual equipment. The
  unsupported-art fixture now uses the database-only executioner_axe,
  without exposing that dormant weapon to gameplay. All 5 Cedric cases and
  18 assertions passed (`work/test_cedric_duel-runtime.txt`).

## Remaining failures from the global run

Two release metadata
image comparisons; accessibility cleanup hook; guardian badge choice timing;
equipment UI clicks in multiple suites; poisoned-well
medicine. Some may share state or UI timing causes, but that has not been
proved. Do not treat isolated passes or changed screenshot baselines as
resolution of these failures. Preserve the global log and generated image
differences for diagnosis. Revalidate previously unrun cases after cleanup.

Chapter 2 follow-up: reproduced the timeout independently, then repaired the
test driver disappearing across random-event `call_in_new_context`. A temporary
interaction callback reinstalls the driver in that context and is removed by
the test cleanup. The 150-second limit is unchanged. The resulting 131.577-second
route passed all 6 assertions, including real random-event buttons, return
ambush retreat, inventory state and the chapter boundary. See
`chapter2-continuous-playthrough.md` for exact evidence and limits.

Knight equipment passed independently (2 cases, 15 assertions); its global-run
failure remains unexplained and is not marked resolved by that isolated pass.

Resistance transition follow-up: the old test expected a story choice directly
after personally leading the vanguard. It now enters the real scout battle,
uses its fixture's one smoke bomb, checks consumption and retreat, and resumes
the village choice and hard-mode army battle. The army score is asserted
unchanged by the personal retreat, combat context is cleared, and the existing
low-score army still reaches the fall ending. One case / 7 assertions passed
in 9.971 seconds (`work/test_resistance_battle_transition-runtime.txt`). No
combat result is injected and no production branch is changed for this test.

Iron hammer / knight crafting follow-up: standalone reproduction showed both
tests overscrolling their target entries with 500/800 wheel steps. They now
scroll the named viewport one step at a time until the actual target is visible.
Iron hammer: 2 cases / 6 assertions, including purchase, equip, attack, swap and
scarred loadout. Knight crafting: 2 cases / 7 assertions, including story ore,
additional material cost, recipe consumption, equipped combat stats and the
failed-forging preservation case. Logs are `work/test_iron_hammer-runtime.txt`
and `work/test_knight_crafting-runtime.txt`. The hammer's earlier global failure
at the inventory Equip button is a distinct unresolved intermittent failure;
the scroll repair must not be reported as its fix.

## Resources and scope

Only test navigation and a fallback fixture changed. Existing axe loadouts,
Cedric art, combat UI, music and sounds are reused unchanged. No new player
copy, voice, illustrations, sound effects or music were needed or generated.
No release or upload was performed. No new portrait show statements added.
Portrait, narration-overlap and canon scans returned zero findings.
