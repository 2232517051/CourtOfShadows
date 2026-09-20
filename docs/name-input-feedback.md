# Naming input feedback — 2026-09-20

Player reported a keyboard fixed to English. Platform and keyboard vendor are
not yet known; no connected device was listed by the installed SDK's adb.

Two distinct input paths were inspected:

- Emscripten touch uses the SDK's ASCII-only `_touch_keyboard` when the custom
  input screen is used. Commit 12730fb routes web naming through public
  `renpy.input`, which uses the browser's input element. Its returned string is
  trimmed, limited to 12 characters, and defaults to Arthur when empty. This
  path has not been tested with a real mobile browser/IME; SDK web support is
  not installed. Desktop and Android naming branches remain unchanged.
- RAPT's SDLActivity declares text input as `TYPE_TEXT_VARIATION_VISIBLE_PASSWORD`.
  The preparation script changes this to normal text only when the runtime
  package is `com.xiaoyiai.courtofshadows`. Other packages retain the SDK default.
  Both prototype and current generated project were prepared; originals remain
  as `.java.cos-ime-original`. A repeat check reports READY without rewriting.

Run before Android builds:

    python Tools/prepare_android_ime.py --sdk "PATH_TO_RENPY_SDK" --apply
    python Tools/prepare_android_ime.py --sdk "PATH_TO_RENPY_SDK"

The patch validates all source candidates before writing, refuses unknown or
ambiguous source layouts, preserves originals, and uses atomic replacement.
It does not modify signing settings, keyboard settings, or existing packages.

Validation still outstanding: Java compilation and actual Chinese composition,
commit, deletion, cancel/default, confirm and save/load on Android. Gradle's
`:renpyandroid:compileReleaseJavaWithJavac --offline` failed before compilation
with `Unable to establish loopback connection`, rooted in Windows JDK
`UnixDomainSockets.connect0` / `Invalid argument: connect`. Disabling the daemon,
preferring IPv4, and using a dedicated Unix-domain temporary directory did not
resolve it. No APK was built or published; do not call the player bug fixed.

Resources: existing naming prompt and art are reused; no illustrations, audio,
voice, or music were generated. Font coverage for arbitrary player-chosen names
is a separate display concern and has not yet been certified by this change.
