# -*- coding: utf-8 -*-
"""把出货的 game/images 下的 PNG 同尺寸转成 WebP（减包体）。

- 只处理 git 已跟踪、且会被打进包的 PNG；不出货的备份目录和 game/gui 不动。
- 尺寸不变，所以按像素坐标裁切的图集、Crop、Frame 边距都不受影响。
- 不大于 256 像素的小图标用无损 WebP；其余用 quality=90、alpha 无损；有损误差超过 MAX_ERROR 的改用无损。
- 代码里的 .png 路径不用改：images_def.rpy 里的加载回调会把缺失的 .png 映射到同名 .webp。

用法:
  python -B Tools/convert_png_to_webp.py            # 只报告
  python -B Tools/convert_png_to_webp.py --apply    # 转换并用 git mv 语义替换（git rm png + git add webp）
"""
from __future__ import annotations

import io
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageStat

ROOT = Path(__file__).resolve().parents[1]
SCOPE = "game/images/"
SKIP_DIRS = ("game/images/hd/", "game/images/backup_sd/", "game/images/webp_backup/")
SMALL = 256
QUALITY = 90
MAX_ERROR = 2.0  # 可见区域每通道平均误差 (0-255) 超过它就改用无损


def tracked_pngs() -> list[str]:
    out = subprocess.run(["git", "ls-files", SCOPE], cwd=ROOT, capture_output=True, text=True, encoding="utf-8").stdout
    return [p for p in out.splitlines() if p.lower().endswith(".png") and not p.startswith(SKIP_DIRS)]


def _roundtrip(image: Image.Image, has_alpha: bool, lossless: bool, path: Path) -> tuple[bytes, float]:
    buffer = io.BytesIO()
    if lossless:
        image.save(buffer, "WEBP", lossless=True, quality=100, method=6)
    else:
        image.save(buffer, "WEBP", quality=QUALITY, method=4, alpha_quality=100)
    data = buffer.getvalue()
    with Image.open(io.BytesIO(data)) as back:
        back.load()
        assert back.size == image.size, (path, back.size, image.size)
        decoded = back.convert(image.mode)
    if has_alpha:
        # 透明像素的 RGB 会被丢弃, 只比较 alpha 与可见区域
        alpha_diff = ImageStat.Stat(ImageChops.difference(image.getchannel("A"), decoded.getchannel("A"))).extrema[0][1]
        assert alpha_diff == 0, (path, "alpha changed", alpha_diff)
        black = Image.new("RGBA", image.size, (0, 0, 0, 255))
        visible_a = Image.alpha_composite(black, image).convert("RGB")
        visible_b = Image.alpha_composite(black, decoded).convert("RGB")
    else:
        visible_a, visible_b = image, decoded
    return data, max(ImageStat.Stat(ImageChops.difference(visible_a, visible_b)).mean)


def encode(path: Path) -> tuple[bytes, float, tuple[int, int], bool]:
    with Image.open(path) as source:
        source.load()
        has_alpha = "A" in source.mode or "transparency" in source.info
        image = source.convert("RGBA" if has_alpha else "RGB")
    lossless = max(image.size) <= SMALL
    data, error = _roundtrip(image, has_alpha, lossless, path)
    if not lossless and error > MAX_ERROR:
        # 有损误差偏大的图 (多为带噪点纹理的图标) 改用无损
        lossless = True
        data, error = _roundtrip(image, has_alpha, True, path)
    return data, error, image.size, lossless


def main() -> int:
    if hasattr(sys.stdout, "buffer"):
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
    apply = "--apply" in sys.argv
    files = tracked_pngs()
    before = after = 0
    worst = (0.0, "")
    collisions, converted, kept = [], [], []
    lossless_count = 0
    for rel in files:
        source = ROOT / rel
        target = source.with_suffix(".webp")
        if target.exists():
            collisions.append(rel)
            continue
        data, error, _, was_lossless = encode(source)
        lossless_count += was_lossless
        size = source.stat().st_size
        if len(data) >= size:
            kept.append(rel)  # 转了反而更大的保留 PNG
            continue
        before += size
        after += len(data)
        if error > worst[0]:
            worst = (error, rel)
        converted.append(rel)
        if apply:
            target.write_bytes(data)
            source.unlink()
    print(f"PNG in scope: {len(files)}; converted: {len(converted)}; kept as PNG (no gain): {len(kept)}; skipped (name collision): {len(collisions)}")
    print(f"lossless: {lossless_count}")
    print(f"size: {before / 1e6:.1f} MB -> {after / 1e6:.1f} MB (saved {(before - after) / 1e6:.1f} MB)")
    print(f"worst mean visible error per channel (0-255): {worst[0]:.2f} at {worst[1]}")
    for rel in collisions:
        print("collision:", rel)
    if apply and converted:
        for chunk in range(0, len(converted), 100):
            part = converted[chunk:chunk + 100]
            subprocess.run(["git", "rm", "-q", "--cached", "--"] + part, cwd=ROOT, check=True)
            subprocess.run(["git", "add", "--"] + [str(Path(p).with_suffix(".webp").as_posix()) for p in part], cwd=ROOT, check=True)
        print("git index updated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
