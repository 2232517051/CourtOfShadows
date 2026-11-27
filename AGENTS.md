# Court of Shadows Project Instructions

All development work follows the technical, presentation, testing, release,
and asset rules in CLAUDE.md.

## Next release: update the promotional PV (2026-09-21)

The user requests replacing the old TapTap promotional PV with the latest PV
when the next game update is published. Include this in the release checklist;
use the TapTap CLI and verify the platform video after replacement. The current
local candidate is
`C:/Users/Administrator/Documents/Codex/2026-09-10/qu-a/outputs/pv-v17/PV_v17_English_VO.mp4`.
Before publishing, check for a newer finished version and review the final video
and audio. This instruction schedules the replacement for the next release; it
does not mean the video has already been uploaded. Keep the in-game main-menu PV
entry removed.

## Game-copy workflow

Before drafting or changing dialogue, narration, choices, letters, quests,
descriptions, or endings:

1. Read CANON.md.
2. Read the exact continuous scene context, branch variables, physical state,
   and each character's known and unknown information.
3. Read docs/writing-style/INDEX.md.
4. Read only the rows already present in docs/writing-style/guidance.md.
5. Load at most three active approved samples in this order: same character,
   same scene_type, same text_mode, then newer approved_on.
6. If no suitable sample exists, proceed using the canon and scene context.
   Generate game copy with Opus 4.6, review facts, continuity, and character
   knowledge, then integrate it directly. An empty or seed-stage style library
   does not require three drafts, blind selection, or user approval before
   integration. This supersedes the former gate per the user's 2026-09-11
   instruction. If Opus 4.6 is unavailable, report the limitation rather than
   silently substituting another model.

Only when the user explicitly requests a style-library validation exercise,
after twelve full samples cover every scene_type twice, maturity validation
uses unfamiliar fact cards. In each validation round, exactly one isolated
candidate may load the indexed approved samples; the other two are controls
and may not read any approved sample. Give all three the same facts, randomize
their A/B/C positions, and do not reveal which candidate used the library.
Append only the confirmed outcome metadata to validation-log.md in
chronological order; never store candidate prose there. A mixed selection
without a user-named primary draft, or rejection of all three, is ineligible
and requires another round.

When proposing to add a sample to the approved corpus, show the clean copy and ask
“是否收录为 COS-xxx？” Only “收录”, “确认”, or a direct “可以” in response
to that exact question authorizes writing it to the approved corpus. Partial
approval is a fragment containing only the exact sentences the user identifies;
do not add bridge text or inferred context. A rejected draft is never stored; a failure reason is
stored only when the user confirms that reason. Keep each stored reason at or
below 200 characters. If the user's explanation is longer, propose a faithful
short version and store nothing until the user separately confirms it.

If the user withdraws an approved sample, remove its file and exact INDEX row
in the same commit, recompute maturity_stage, and do not turn the sample into
a failure example. Git history remains the recovery path.

During forming stage, a shared style observation remains inactive until its
clean one-line wording is shown and the user is asked “是否收录为 COS-Gxxx？”
Apply the same exact-response rule as sample approval. Only then append it to
guidance.md; never derive or store an unapproved style summary.

Historical writing archives, outside game corpora, rejected drafts, and
unapproved model summaries are not active writing inputs. Automatic scanners
cannot certify prose quality. Corpus approval and optional style-library
validation are separate from ordinary game-copy integration.


## UI visual design — GPT Image (2026-11-10)

All new or redesigned UI must have its visual design created with GPT Image first, including the change journal. Codex/Claude implements the approved direction as real layout, interactions and dynamic text, then checks actual runtime screenshots. Prefer the authorized subscription built-in tool; do not silently replace it with paid API generation or code-only visual design, and do not claim an unverified model version. Copy generation follows the game-copy workflow above: on 2026-11-27 the user directed that game copy be written with Opus 4.6 through the provided API (the `ant` CLI, model claude-opus-4-6), falling back to Strata IQ3_S only when that quota or login is unavailable, and that existing copy not be cut or compressed during optimisation. This does not imply all historical screens have already been redesigned.
