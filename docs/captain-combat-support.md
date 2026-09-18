# Rein support in the return ambush

The prepared return-ambush scene places Rein in front of the player before the
player moves to the flank. A recruited, active Rein can now be called once to
strike the attacking enemy. It replaces the player's action and permits the
normal enemy response; a killing blow enters ordinary victory resolution and
therefore the existing captive branch. It does not grant another spear opening.

Conditions are checked in both the UI and backend: active combat, correct enemy
and scene, prepared ambush, no narrative shoulder wound, recruited and active
Rein, living combatants, player's turn, no stun, skill not already used.
The used-skill set resets at battle initialization and persists in saves.
No unsolicited ally appears in the forest scene (Rein is occupied elsewhere)
or the Cedric duel. The surprised route retains its existing rescue narration.

Damage is Rein's current attack (equipment and morale included), less 70 percent
of enemy defense, minimum one. Enemy defensive stance doubles defense first.
This implements the existing 30-percent-defense-ignore description. Support is
one precise hit rather than a second automatic attack every turn. No party HP
or invented persistent companion injury is added by this change.

Presentation reuses the existing Rein avatar for command and hit feedback,
the current battle UI style, and audio/sfx/battle/impact.mp3 for a successful
weapon impact. No new music, voice or illustration required. The existing
classic fallback also exposes the command, so unsupported player gear does not
remove the mechanic. Full companion action poses remain unfinished; this is
not a claim that all companions are integrated.

Validation: test_captain_support passes four cases / nine assertions in desktop
and small variants, plus internal checks for unavailable states and equipment /
morale effects. Covers actual chapter entry, click -> enemy turn, repeat-use
rejection, load after usage, classic equipment fallback, and support victory ->
captive result. Inspected actual desktop and small battle, plus fallback screenshots.
Existing ambush regression passes eight cases / 72 assertions (prepared and
surprised victory, retreat, defeat, and both interrogation variants).
Compile passes; portrait/narration/canon scans zero; font contains all required
characters. Lint only reports unreachable test statements. No new show calls.
Copy follows current global guidance: direct action and consequence; no added
canon, speeches or narrative outcome overrides. No release performed.
