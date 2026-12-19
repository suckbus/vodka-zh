"""为 VODKA v0.7.7 覆盖层生成 16x16 点阵中文字库（cjk16.bin）。

用法：
    pip install pillow
    python tools/gen_cjk_font.py <vodka源码目录> [simsun.ttc 路径]
    # 例：python tools/gen_cjk_font.py .build/vodka-0.7.7
    #     python tools/gen_cjk_font.py .build/vodka-0.7.7 D:/Fonts/simsun.ttc

扫描 <源码>/crates/*/src/**/*.rs 与 apps/larp/src/**/*.rs 中出现的全部非 ASCII 字符，
用系统宋体（simsun.ttc）16px 渲染成 16x16 位图，输出到
<源码>/crates/larp-gpu/src/overlay/cjk16.bin（按码点排序，每条 4 + 16*2 字节，小端）。
仅 v0.7.7 需要；v0.8.x 用 mk_cjk_font.py。
"""
import glob
import os
import struct
import sys

from PIL import Image, ImageDraw, ImageFont

if len(sys.argv) < 2:
    sys.exit("用法：python tools/gen_cjk_font.py <vodka源码目录> [simsun.ttc 路径]")

ROOT = sys.argv[1]
SIMSUN = sys.argv[2] if len(sys.argv) > 2 else "C:/Windows/Fonts/simsun.ttc"
OUT = os.path.join(ROOT, "crates/larp-gpu/src/overlay/cjk16.bin")

chars = set()
for pattern in ("crates/*/src/**/*.rs", "apps/larp/src/**/*.rs"):
    for f in glob.glob(os.path.join(ROOT, pattern), recursive=True):
        with open(f, encoding="utf-8") as fh:
            chars.update(ch for ch in fh.read() if ord(ch) > 0x7F)
chars.update("，。、；：？！（）【】「」《》“”‘’…—·×→←↑↓°✓●○■□▲△▶◆◇※￥％①②③④⑤")
chars.discard("\u3000")
chars = sorted(ch for ch in chars if ch not in " \u00a0\ufeff")

font = ImageFont.truetype(SIMSUN, 16)
records = []
for ch in chars:
    im = Image.new("L", (16, 16), 0)
    ImageDraw.Draw(im).text((0, 0), ch, font=font, fill=255)
    px = im.load()
    rows = []
    for y in range(16):
        bits = 0
        for x in range(16):
            if px[x, y] > 110:
                bits |= 1 << (15 - x)
        rows.append(bits)
    records.append(struct.pack("<I16H", ord(ch), *rows))

with open(OUT, "wb") as out:
    out.write(b"".join(records))
print(f"glyphs {len(records)} -> {OUT} {os.path.getsize(OUT):,} B")
