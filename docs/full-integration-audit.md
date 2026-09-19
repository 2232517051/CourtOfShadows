# Full engine integration audit (2026-09-19)

## Item presentation check after the combined run

Inspected these full-size 1280x720 engine captures from
`outputs/full-integration-final` directly, not just file existence:

- `story-delivery-companion.png`: the returned knight sword and chainmail
  both use object illustrations, with separate names and quantities. The full
  bag reads 20/20, needs two slots, and exposes arrange, retry and defer controls
  without overlap. The former large sword/armor text placeholders are absent.
- `supplies-bandage-preview.png`: the selected bandage has a highlighted tile
  and a larger matching illustration. Normal healing (15) and actual capped
  healing (10 at 102/112 HP) are distinguished; bleed removal and turn cost are
  visible above the Use button. Six item tiles and the return/use controls fit.
- `spear-gambeson-battle.png`: the hero holds a two-handed hunting spear and
  wears the blue quilted armor named in the HUD; the weapon tip, hands and feet
  are visible. Thrust/heavy commands use spear artwork. This checks that one
  actual combination, not every pose or equipment combination.

These captures predate only the subsequently added combat-log backing. No
item-facing layout or asset changed during this inspection. No additional
illustration, music, sound or voice generation was needed for these screens.
Subjective audio review and final end-to-end acceptance remain unproven.

## Passing combined run at 243c5af

Post-run visual correction: inspected the actual training battle, departure
pending-items and return-preparation captures. On the bright training ground,
the two combat-log lines blended into the leaves and dirt. Added a dark
translucent backing to the existing log at the same text position, without
changing messages or actions. `test_captain_training` then passed 4 cases and
12 assertions. The new `outputs/combat-log-contrast/training-battle.png` was
visually inspected at 1280x720: both lines remain legible and clear of command
buttons. Portrait, narration and canon scans returned zero findings; lint
still exits 1 for test-entry reachability warnings. No new show statements or
text interpolation were introduced. This narrow UI change reuses a solid
panel and existing art/audio; no generated assets are needed. The full run
below predates this correction and was not repeated for this isolated backing.

The third official Ren'Py 8.5.2 global run finished with PASSED in 994.880
seconds: 78/78 suites, 295/295 cases, 526/526 hooks and 928/928 assertions.
There were no failures, expected failures, skips or unrun cases. The runner
exited with code 0. Archived evidence is in the task workspace:
`work/global-pass-243c5af-20260919-runtime.txt`; screenshots are under
`outputs/full-integration-final`.

This combined run verifies the previously repaired inventory selectors,
scroll navigation, metadata/review state isolation and guardian scene startup
in the same engine process. Chapter 2 passed in 131.480 seconds, chapter 3 in
171.809 seconds and chapter 4 in 148.384 seconds. Chapter 3 took the information
branch (`None, True, smoke=1`), so this continuous route is not evidence of
forest combat. Chapter 4 returned from personal retreat with the prince pact
still sworn and smoke quantity 1. Chapter 5 used smoke and ended with
`iron_lord, decisive, retreat, smoke=0`: personal retreat did not overwrite the
army outcome.

These are separate chapter fixtures, not one save played from the prologue to
the ending. The suite also contains forced-result fixtures; passing it does
not establish combat balance or every possible narrative route. No Android
device test or subjective audio audition is claimed. The overall completion
audit remains open; no release or upload was performed.

This evidence update changes no runtime files, dialogue, graphics, music,
sound or voice. Existing resources were exercised by the run; no new resource
generation was required.

## Combined recheck at 6807244

The second full run completed in 992.245 seconds: 295 cases, 293 passed,
2 failed, none skipped/unrun; 524 hooks passed and 925 assertions passed.
It remains FAILED, not a zero-failure run. The former inventory-click failures,
metadata checks, accessibility hooks, crafting, medicine and chapter 2 now pass
in the combined run. Chapters 2–5 continuous routes pass; chapter 3 used the
information branch this time (no forest combat), while chapter 5 used its smoke
bomb and reached the decisive iron-lord ending after personal retreat.

Remaining failures were `test_review_ui`'s load screenshot and the first guardian
badge case entering choice readiness before that screen existed. Visual review
showed the load baseline had 150% text while the new render used normal text;
this was not a changed-save-content discrepancy. Gallery captures also depended
on accumulated unlocks. The review test now fixes font size and scene unlocks,
then restores both in an after hook even if a screenshot comparison fails.
Reviewed normal-size load and full-scene-gallery baselines are tracked in Git.
Guardian tests explicitly return to main menu before starting a new fixture,
preventing a preceding game-menu context from leaking into the scene startup.

After these adjustments, review UI (1 case, both image comparisons) and guardian
badge (5 cases, 15 assertions) pass independently. Another combined check is
still needed for the remaining cross-test interaction; these isolated passes
are not described as a passing whole run. No production dialogue, inventory
rules, art/audio assets or user saves were changed.

## First combined run and individual follow-ups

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

Inventory selector follow-up: inspected the rendered knight-sword detail at
1280x720 and normal font size. Equip focus bounds were (766,598,258,35), fully
visible; screenshot `outputs/knight-inventory-before-equip.png` was inspected.
This does not prove all items/font sizes fit. SDK text selectors also examine
default dialogue focus, so plain `click "装备"` is not an unambiguous button
reference. Added `inventory_equip` to the actual enabled Equip button and
changed 30 test clicks in 24 files to that identifier. No player-facing layout,
text, action or inventory rule changed, and the diagnostic pause was removed.

Six affected suites then passed: story deliveries, knight equipment, Lily
equipment, royal equipment, return preparation and scarred equipment (20 cases,
78 assertions). Each ran through actual UI actions in a separate engine run.
This removes selector ambiguity, but does not yet prove the original intermittent
global-run failures eliminated; the combined run still needs verification.
No new art/audio/voice needed: the runtime change is an invisible widget id.

Metadata follow-up: visually compared the old/new About, scrolled About/license
and privacy-version images. Differences are the expected 3.9.4 -> 3.10.1 version
and the new battle-demo navigation entry, not broken text or controls. Updated
those three screenshot baselines after inspection. Added metadata per-case
cleanup: return from About's menu context before requesting MainMenu, and await
the main-menu screen. Calling MainMenu directly from About was insufficient
because that context is already marked as the main menu; that intermediate
cleanup attempt timed out and was replaced. No runtime copy or legal text changed.

Metadata now passes 2 cases / 7 assertions with 4 successful hooks. Accessibility
settings passes independently (3 cases / 7 assertions). Poisoned-well medicine
(3 / 10) and guardian badge (5 / 15) also pass independently, but their earlier
combined-run failures still need combined verification. Baseline PNGs are real
engine captures, not generated illustrations; no new media assets needed.

## Resources and scope

Only test navigation and a fallback fixture changed. Existing axe loadouts,
Cedric art, combat UI, music and sounds are reused unchanged. No new player
copy, voice, illustrations, sound effects or music were needed or generated.
No release or upload was performed. No new portrait show statements added.
Portrait, narration-overlap and canon scans returned zero findings.
