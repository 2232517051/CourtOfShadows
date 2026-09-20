# Item and story combat acceptance — 2026-09-19

Development handoff: implemented and verified against the requirements below.
This records engineering acceptance, not a claim of player approval of every
artistic choice or a release approval.
Runtime baseline: 243c5af (global PASS), followed by 7a3a99b's log-contrast
correction (targeted training PASS). Detailed counts, screenshots and limitations
are in `full-integration-audit.md`.

| User requirement | Current evidence | Assessment |
| --- | --- | --- |
| Items must have purposes in the story | Production deliveries include prince letter/royal blade, father's reserve/plate, Lily membership/cloak and blade, Aldric/badge, bandit campaign/armory, clinic/supplies. `story_deliveries.rpy` retains full-bag awards and prevents repeated grants. Corresponding suites passed in the combined run. | Implemented and tested for these sources. |
| Knight sword, chainmail, spear and gambeson must be usable in combat | `combat_visuals.rpy` maps these equipment IDs to actual loadouts. Equipment suites exercise equip/attack/swap; direct screenshot review confirms spear/gambeson and illustrated knight/chain delivery. | Implemented; not inferred from icons alone. |
| Combat must use character art reflecting equipment | Ten weapons plus unarmed, five armors plus unarmored, and scar variants are mapped. Ten authored encounter contexts have production calls, including training, journey, return ambush, forest, two duels, deserter, assassin, rescue and vanguard. | Implemented; asset counts do not by themselves certify every rendered combination. |
| Replace placeholder item and battle UI | Actual handoff, supply, preparation and training captures inspected. Sword/armor glyph placeholders absent in handoff; quantity, effects and controls legible. Bright-ground combat log contrast repaired and rendered again. | Checked for the listed screens at desktop size. |
| Ambush victory/defeat must affect injuries and captives | `chapter2_ambush.rpy` and `test_ambush.rpy`: prepared/surprised outcomes, actual smoke retreat, captive and casualty assertions, subsequent interrogation/aftercare. | Covered by combined run; deterministic finish fixtures are not balance tests. |
| Supplies and wounds must persist beyond combat | Rescue aftercare consumes one bandage, clears bleeding, retains severe injury and survives save/load. Other care/item suites passed; chapter 4 and 5 continuous fixtures preserve actual retreat and consumption. | Implemented and tested for covered routes. |
| Physical evidence must affect later dialogue | Testament and private seal synchronize independently; prince farewell checks possession; bishop prior-confession paths avoid repeating the acquisition challenge. Evidence items cannot be sold, discarded or equipped. | Production code checked; continuity/custody/items suites passed. |
| Existing inventory, save/load and rollback must remain functional | Combined item, delivery, equipment and historical-inventory suites passed. Historical fixture is one 3.9.3 save, not every player save. | Covered within the recorded fixture limits. |
| New resources must use the requested tools and fit their scenes | Art provenance records subscription built-in image generation under the user's explicit fallback authorization; exact model cannot be verified. Wooden parry provenance records ElevenLabs API; engine uses wood sound in training. No new music required by this audit. | Technical resource checks complete; wooden parry listening review remains open. |

## Verification limits and optional feedback

- The wooden parry sample has been presented for listening feedback. Do not
  claim subjective material or volume approval until it is actually received.
  The user did not require personal approval of this sound as a development
  gate. Awaiting optional feedback must not block the completed implementation.
- Chapters 2–5 were each played by continuous test drivers with separate
  starting fixtures. An additional `test_chapter23_carryover` now follows the
  actual chapter 2 -> chapter 3 -> chapter 4 entrance in one uninterrupted run,
  without chapter-boundary inventory/stat resets. It passed 9 assertions in
  297.289 seconds: smoke remained zero, iron sword/leather armor stayed equipped,
  and the ambush retreat persisted. Both chapter summaries and chapter 3's
  investigation choice were traversed. The information branch occurred rather
  than forest combat. Log: task `work/test_chapter23_carryover-runtime.txt`.
  The test was subsequently extended through chapters 4 and 5 to credits.
  That run passed 12 assertions in 588.939 seconds, without resetting inventory,
  stats or story flags between chapters. It traversed the actual prince rescue
  combat (retreat), selected the possession-gated option telling the prince the
  testament was already held, retained the sworn commitment, retreated from the
  vanguard encounter without smoke, and reached iron_lord via the northern
  self-rule option. Smoke remained zero and iron sword/leather armor remained
  equipped. Archived log: task `work/chapter25-carryover-pass-20260919.txt`.
  This is one chapter-2-fixture-to-credits route, not every branch, a prologue
  start, a save/load cycle, or an Android run. Previous separate save/load tests
  remain the evidence for persistence across loading.
- No Android device acceptance is claimed. Desktop and historical small-layout
  checks cannot substitute for it if an Android release is requested.
- This checklist does not promise a new rescue-to-coup route, every dormant
  database item, or universal companion support. Those are not silently marked
  implemented by passing the inventory tests.

Final handoff check (2026-09-20): repository HEAD was 04b6742, with no pending
tracked implementation changes. Reopened the archived full-run and continuous
route logs and confirmed their PASS summaries. The subsequent UI-only contrast
fix has its own passing training regression and inspected screenshot. No
unresolved functional failure is recorded in this requirement checklist.
The unrelated untracked health_potion.png was left untouched.

The requested item/story/combat integration is ready for local player testing.
No release, upload, new asset generation or charge was performed for this
acceptance pass. Packaging, publishing and Android-device release verification
remain separate work; they are not claimed by this development handoff.

Closure recheck (2026-09-20, c6ad04b): reopened the actual archived global,
chapter-2-to-credits, and post-contrast training logs. Their PASS summaries match
the counts above. Reviewed the intervening diff: no item rules or story combat
outcomes changed after those tests; later runtime changes concern naming input
and expanded font coverage, with a separate passing name-render test. Equipment
mappings and ambush result-dependent captive/injury handling remain in production.
The item/combat/story development objective is complete. The newer mobile naming
report has its own documented APK/IME validation gap in name-input-feedback.md;
closing this development objective does not certify that separate fix or release.
