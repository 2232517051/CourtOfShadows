# 3.13.0 release evidence

## Scope

Response to player reviews through 2026-11-29 ("可玩性有限", "选了和没选一样", "历史还原程度严重不足", package size):
eighteen earlier choices now paid off in later chapters (three of them newly recorded), a per-chapter stat growth budget on normal and hard, eighteen Chinese-court / modern phrases replaced, and shipped images converted to same-size WebP.

## Build and checks

- Clean source commit: d5944613e0dd67914934e1d89b7998639cfa202c (git archive; build_release.py in outputs/release-3.13.0).
- RenPy 8.5.2 compile, Windows distribute and android_build completed with exit 0.
- APK 355,315,291 bytes (3.12.0: 747,742,161). Windows ZIP 331,127,454 bytes (3.12.0: 718,429,246).
- APK SHA-256: 2f87e3066c35cfd5e1d8df94f793df735a1ae6f9e45c9329d313d2e7b0363bc6
- Windows ZIP SHA-256: 85b896e565bc598221f69d9b9fcc2e1212b3c50a4424e993f523d439ddd54824
- APK: 101 script digests match the source, all 627 shipped WebP images byte-identical to the source, no PNG left under game/images, no test scripts, plain sources or keys; signature matches 3.11.4; 16 KiB alignment; version 3.13.0 / code 1796051899; no INTERNET permission.
- Packaged Windows runtime: changelog and about screens open (test_release_3130 PASSED inside the extracted ZIP).
- Tools/verify_distributions.py: PASS for both packages against the 3.12.0 APK.
- Windows runtime fingerprint constant updated: the SDK regenerated its 114 renpy `__pycache__` files during this build. Against the 3.12.0 ZIP each has the same header and size and unmarshals to an equal code object; no engine source, binary or other runtime file differs.
- Engine suites on a clean worktree: the 67 suites that pass on the previous commits pass on the WebP build (14 only when rerun alone; four further suites fail identically on 6e969a7 and are unrelated).
- Not done: no Android device run; the new story passages were checked by scans, lint and a text-box screenshot of the longest line, not by playing each branch; the 150% font size was not confirmed for the new passages.

## Copy and resources

Story additions, wording fixes, the stat-budget notice, difficulty descriptions, the in-game changelog and the store update notes were written by claude-opus-4-6 through the ant CLI and fact-checked before use. No new art, audio, music or voice. Images: Tools/convert_png_to_webp.py (quality 90, lossless alpha, lossless for small or high-error images).

## Distribution status

Draft V-20261122 (revision 1324888). Android package 1090921 and Windows package 26994 (branch 0) uploaded, ready, bound and read back. APK and PC update notes read back exactly. Binding the Windows package cleared the PC anti-addiction option and PC notes; both were written again (option restored to its previous value 1). Platform status, download settings, trailer and gameplay demo left as they were.

The promotional PV was not replaced: the candidate named in AGENTS.md (pv-v17) does not exist on disk and the user has not chosen a replacement.

## Submission readback (2026-11-30)

- Snapshot and precheck on revision 1324888: preaudit passed, zero blockers; warnings unchanged from earlier releases (privacy and anti-addiction materials incomplete, age grade saved).
- Submitted once with key cos3130-submit-20261130, immediate release after approval. Accepted, audit 1324888.
- list-app-versions and get-app-version read back V-20261122 as reviewing; review log names version 3.13.0, code 1796051899.
- Online version is still V-20261115 (3.12.0). Submission is not approval or publication.
- JSON evidence: outputs/release-3.13.0/.
