# tools

生成中文字库/子集字体的辅助脚本，只在维护汉化文案、需要补字时才用得到；补丁本身已内嵌生成好的字体文件，正常构建不需要运行它们。

| 脚本 | 用于 | 依赖 | 用法 |
|---|---|---|---|
| `mk_cjk_font.py` | v0.8.x / v0.9.x（`larp-overlay`，Noto Sans SC 矢量字体） | `pip install fonttools` | `python tools/mk_cjk_font.py .build/vodka-0.9.0 "NotoSansSC[wght].ttf"` |
| `gen_cjk_font.py` | v0.7.7（`overlay/font.rs`，16×16 点阵） | `pip install pillow` + 系统宋体 `simsun.ttc` | `python tools/gen_cjk_font.py .build/vodka-0.7.7` |

- `NotoSansSC[wght].ttf` 取自 Google Fonts / [google/fonts](https://github.com/google/fonts/tree/main/ofl/notosanssc)（SIL OFL 1.1）。
- 两个脚本都会扫描源码树里出现的全部非 ASCII 字符后重新生成字库；改完文案重跑脚本，再执行根目录的 `build.sh` 重新编译即可。
- 生成结果直接写进源码树（`crates/larp-overlay/assets/NotoSansSC.ttf` / `crates/larp-gpu/src/overlay/cjk16.bin`），补丁需要随之更新（`git diff --binary > vX/vodka-zh-X.patch`）。
