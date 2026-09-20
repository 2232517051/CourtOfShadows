# Display quotation style — 2026-09-20

User requested ordinary Chinese quotation marks instead of corner quotes.
The source scan found corner quotes in 41 non-test Ren'Py files. A single
config.replace_text hook now maps horizontal/vertical corner double quotes to
Chinese curved double quotes, and the alternate inner pair to curved single
quotes. Existing replacement hooks are chained. New copy should use ordinary
Chinese quotes directly and avoid unnecessary quotation of UI titles.

This is display normalization: original dialogue IDs, translated-string keys,
stored history, and save contents are not rewritten. The engine applies the
hook to text tokens after tag parsing, including dynamic/history text and UI
labels. Bitmap-embedded text is outside this scope. No claim of editing every
source dialogue line or loading a historical save is made.

Official Ren'Py test_text_punctuation passed, exercising all eight source marks,
rendered UI, a clickable button and narration. Actual captures are in task
outputs/ordinary-quotes. The first initialization attempt failed because Ren'Py's
revertable dictionary is not accepted by str.maketrans; the final implementation
uses its two-string form. Visual inspection exposed missing curved single-quote
glyphs; prepare_release regenerated the existing font with the new characters.
Portrait/narration/canon issue scans report zero. Lint retains unreachable test
entry warnings. No new show directives, illustration, music, SFX or voice.
No release was built or published.
