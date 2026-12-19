"""为 VODKA v0.8.x 覆盖层生成中文子集字体（NotoSansSC.ttf，wght=500 静态实例）。

用法：
    pip install fonttools
    python tools/mk_cjk_font.py <vodka源码目录> <NotoSansSC[wght].ttf>
    # 例：python tools/mk_cjk_font.py .build/vodka-0.8.1 "tools/fonts/NotoSansSC[wght].ttf"

字体来源：Google Fonts / google/fonts 仓库 ofl/notosanssc/NotoSansSC[wght].ttf（SIL OFL 1.1）。
扫描 <源码>/crates/*/src/**/*.rs 与 apps/larp/src/**/*.rs 中出现的全部非 ASCII 字符，
输出到 <源码>/crates/larp-overlay/assets/NotoSansSC.ttf。
新增中文文案后重跑一次即可补字，然后重新执行 build.sh。
"""
import glob
import os
import sys

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

if len(sys.argv) < 3:
    sys.exit("用法：python tools/mk_cjk_font.py <vodka源码目录> <NotoSansSC[wght].ttf>")

repo = sys.argv[1]
font_path = sys.argv[2]
out = os.path.join(repo, "crates/larp-overlay/assets/NotoSansSC.ttf")

# 界面上用到的标点与符号先固定收进来，再扫源码补全
chars = set("，。、；：？！（）【】「」《》“”‘’…—·×→←↑↓°✓●○■□▲△▶◆◇※￥％①②③④⑤⑥⑦⑧⑨⑩№")
for pat in ("crates/*/src/**/*.rs", "apps/larp/src/**/*.rs"):
    for f in glob.glob(os.path.join(repo, pat), recursive=True):
        with open(f, encoding="utf-8") as fh:
            for ch in fh.read():
                if ord(ch) > 0x7F:
                    chars.add(ch)
chars.discard("\ufeff")
chars.discard("\u3000")
chars = sorted(chars)

vf = TTFont(font_path)
inst = instantiateVariableFont(vf, {"wght": 500})
inst.flavor = None
cmap = inst.getBestCmap()
missing = [c for c in chars if ord(c) not in cmap]
text = "".join(c for c in chars if ord(c) in cmap)

opts = subset.Options()
opts.layout_features = ["*"]
opts.name_IDs = ["*"]
opts.name_legacy = True
opts.notdef_outline = True
opts.glyph_names = False
opts.hinting = True
sub = subset.Subsetter(options=opts)
sub.populate(text=text)
sub.subset(inst)
inst.save(out)
print(
    f"chars requested {len(chars)}, in font {len(text)}, missing {missing[:20]} "
    f"({len(missing)}) -> {out} {os.path.getsize(out):,} B"
)
