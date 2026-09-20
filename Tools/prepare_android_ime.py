"""Prepare the RAPT text-input type for this game's package only.

Run with --sdk PATH --apply before an Android build; omit --apply to check.
Unknown SDL source layouts fail closed. Original files are retained beside
the source as .cos-ime-original; no credentials or signing files are read.
"""
import argparse
import os
from pathlib import Path


OLD = b"outAttrs.inputType = InputType.TYPE_CLASS_TEXT | InputType.TYPE_TEXT_VARIATION_VISIBLE_PASSWORD;"
NEW = (
    b"outAttrs.inputType = InputType.TYPE_CLASS_TEXT | "
    b'("com.xiaoyiai.courtofshadows".equals(getContext().getPackageName()) '
    b"? InputType.TYPE_TEXT_VARIATION_NORMAL : InputType.TYPE_TEXT_VARIATION_VISIBLE_PASSWORD);"
)
RELATIVE = Path("renpyandroid/src/main/java/org/libsdl/app/SDLActivity.java")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sdk", required=True, type=Path)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    root = args.sdk.resolve() / "rapt"
    pending = []
    for directory in ("prototype", "project"):
        source = root / directory / RELATIVE
        if directory == "project" and not source.exists():
            continue
        content = source.read_bytes()
        if content.count(NEW) == 1 and OLD not in content:
            print(f"READY {directory}")
            continue
        if content.count(OLD) != 1 or NEW in content:
            raise SystemExit(f"Unsupported SDL input source: {source}")
        backup = source.with_suffix(".java.cos-ime-original")
        if backup.exists() and backup.read_bytes() != content:
            raise SystemExit(f"Existing backup differs; inspect before patching: {backup}")
        pending.append((source, backup, content))
    if pending and not args.apply:
        print("NOT READY: rerun with --apply to prepare the scoped input type.")
        return 1
    for source, backup, content in pending:
        if not backup.exists():
            backup.write_bytes(content)
        temporary = source.with_suffix(".java.cos-ime-tmp")
        temporary.write_bytes(content.replace(OLD, NEW))
        os.replace(temporary, source)
        assert source.read_bytes().count(NEW) == 1
        print(f"PREPARED {source}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
