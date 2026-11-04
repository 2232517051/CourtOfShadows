# Personal combat, stage 1 — 2026-11-04

## Scope

Personal attack/defense/dodge/crit/HP no longer scale directly with political attributes. Political checks, retreat calculations, weapon faith requirements and story rewards are unchanged.

Base values: attack 24, defense 10, dodge 12, crit 6, HP 110. Existing sword education grants attack +3 and accuracy +3. Completed captain practice (win, loss or legacy draw) grants attack +2, defense +1, accuracy +2. Cedric victory grants attack +2 and defense +1; Erik victory grants dodge +1 and crit +2. These are bounded milestones, not repeatable XP. Missing historical flags grant no milestone bonus.

Head injury: accuracy -5, crit -2. Body injury: attack -4, defense -2, max HP -10. Limb injury: dodge -10. Existing political injury penalties remain. Refreshing gear or loading a battle clamps HP without healing or renewing first strike.

| Weapon | Normal/heavy stamina | Normal/heavy base accuracy | Additional effect |
|---|---|---|---|
| Sword family | 8 / 18 | 88 / 72 | Lower stamina consumption |
| Hunting spear | 12 / 22 | 84 / 72 | Existing opening attack advantage |
| Iron/blessed hammer | 14 / 26 | 80 / 66 | Heavy attack ignores 6 additional defense |
| Other weapons and practice | 10 / 20 | 85 / 70 | Existing effects retained |

Stance, equipment accuracy, target part, fatigue and enemy dodge still modify these values. Preview and attack resolution now share the same hit calculation, including fatigue after paying the action cost.

## Resources and copy

Three original action vignettes generated with the built-in subscription image tool. Exact model identity was not exposed. No HWR assets copied. Source files retained under `C:/Users/Administrator/.codex/generated_images/01a08bf5-f850-7b33-9b34-0b9002d05ee9/`:

- sword: `exec-5c47240e-5e02-4ef4-9de3-3052ec49aa78.png`
- spear: `exec-3a5874e0-b232-4acb-8481-a19cf9136529.png`
- hammer: `exec-26f8374c-fdfc-4f59-ae45-a4a6e7738158.png`

Images are selected from the weapon captured when the action occurred. Only iron_sword, hunting_spear and iron_mace have new closeups. Other equipment, unarmed actions, defense and wooden practice retain their existing feedback. The illustrations contain no opponent, armor or face, and do not falsely show an impact after a miss. These are brief illustrated feedback panels, not skeletal combat animations.

Four short UI explanations were generated with Strata `qwen3.8-flash-next-iq3_s`; the spear rule and base-stat sentence were corrected in a second call for length and first-turn accuracy. No narrative text changed.

Music and existing hit/miss/armor sounds remain appropriate to the same encounters. Wooden practice retains its own sound. No new music, narration or sound API purchase was needed. New UI text was inspected at 1280x720 in the engine; no clipping observed.

## Validation

- Ren'Py 8.5.2: 1,192 deterministic hit-boundary checks using actual attack functions, across weapon, stance, target and stamina combinations.
- Political-stat independence, milestones, injuries, insufficient stamina, hammer penetration, non-healing refresh, first-strike non-renewal, wooden equipment isolation and art fallbacks checked.
- test_martial_combat: 2 cases passed, including inventory and action screenshots.
- test_battle_visuals: 7 cases passed (including equipment combinations and save/load).
- test_captain_training: 4 cases passed (including save/load, wood audio and story retry).
- test_battle_story: 5 cases passed (payment, retreat, victory, defeat and scar appearance).
- test_combat_injuries: 1 case passed (injury refresh and reload).
- Lint completed; reported unreachable test declarations, no content errors. Canon and portrait scans reported zero findings.

Evidence: `outputs/martial-combat/`. Some screenshot fixtures inject example feedback to hold a readable frame; actual turn resolution is separately exercised. This is Windows engine regression coverage, not an Android acceptance pass or a full campaign difficulty playthrough. No package or TapTap submission is part of this change.

Test harness issue: completed engine test processes stayed alive and initially contended over persistent files. Closed only these task-owned processes and reran the affected suite successfully. Follow-up inspection found Ren'Py also mirrors saves into game/saves despite --savedir; see martial-combat-balance.md for the corrected isolation boundary.
