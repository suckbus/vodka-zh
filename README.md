# VODKA 覆盖层汉化（F9 / F10 / 通知）

给 [VODKA](https://github.com/skuza-oss/vodka) 游戏内覆盖层（F9 性能面板、F10 设置菜单、顶部通知/限帧条/着色器进度）做的简体中文汉化补丁 + 预编译 `vodka.exe`。

> **非官方汉化。** 与 VODKA 作者 skuza 及上游项目无关，不是官方发行版，也不包含任何游戏文件。问题请提到本仓库的 Issues，不要去上游反馈。

## 版本对照

| VODKA 版本 | 覆盖层 | 补丁 | 说明 | 汉化版 `vodka.exe` |
|---|---|---|---|---|
| **v0.9.1** | `larp-overlay`（新增原始反射、设置菜单/第一人称快捷键、性能面板三态「关/简洁/完整」等） | [`v0.9.1/vodka-zh-0.9.1.patch`](v0.9.1/vodka-zh-0.9.1.patch) · 46 文件 +1,269/−1,176 | [v0.9.1/NOTES.md](v0.9.1/NOTES.md) | Release 附件 · 40,084,992 B · `c50715ff…9eea2` |
| v0.9.0 | `larp-overlay`（大版本：平滑帧间隔、纹理锐度、DLSS 5 神经渲染实时调节、9 位图块着色器） | [`v0.9.0/vodka-zh-0.9.0.patch`](v0.9.0/vodka-zh-0.9.0.patch) · 44 文件 +1,168/−1,133 | [v0.9.0/NOTES.md](v0.9.0/NOTES.md) | 历史 Release 附件 · 39,269,376 B · `732ec6d4…e40b8` |
| v0.8.1（预编译 exe 同样适用于 v0.8.0） | `larp-overlay`（Archivo 矢量字体 + Noto Sans SC 回退） | [`v0.8.1/vodka-zh-0.8.1.patch`](v0.8.1/vodka-zh-0.8.1.patch) · 41 文件 936+/986− | [v0.8.1/NOTES.md](v0.8.1/NOTES.md) | 旧 Release 附件 · 36,516,352 B · `6f046965…f0018` |
| v0.7.7 | 旧 `overlay.rs`（5×9 点阵 + 16×16 宋体点阵回退） | [`v0.7.7/vodka-zh-0.7.7.patch`](v0.7.7/vodka-zh-0.7.7.patch) · 31 文件 884+/577− | [v0.7.7/NOTES.md](v0.7.7/NOTES.md) | 可用 `build.sh 0.7.7` 自构建 · 34,551,808 B · `fedf3c82…0abce` |

各版本补丁分别针对上游对应的 tag 源码树。当前最新为 **v0.9.1**（相对 0.9.0 新增原始反射、设置菜单按键/第一人称按键、性能面板三态模式等），当前 Release 提供 v0.9.1 的汉化 `vodka.exe`。**0.9.x 的 `shader-replace\` 使用 9 位图块布局，与 0.8.x 的 8 位图块不兼容**，升级时请整套使用对应 0.9.x 官方文件，只替换 `vodka.exe`。

> 注意：GitHub 上的 `skuza-oss/vodka` 镜像已于 2026-12-22 被 DMCA 封禁；v0.9.1 起上游源码与发布在 [git.vodka.build/skuza/vodka](https://git.vodka.build/skuza/vodka)。`build.sh` 对 `0.9.1` 默认从该地址克隆。

## 预览（v0.9.1）

| F10 原始反射（0.9.1 新增） | F10 覆盖层与快捷键（0.9.1 新增） |
|---|---|
| ![F10 原始反射](v0.9.1/preview/F10-原始反射.png) | ![F10 覆盖层与快捷键](v0.9.1/preview/F10-覆盖层与快捷键.png) |
| F10 神经渲染（DLSS 5） | F9 性能面板 |
| ![F10 神经渲染 DLSS 5](v0.9.1/preview/F10-神经渲染DLSS5.png) | ![F9 完整面板](v0.9.1/preview/F9-完整面板.png) |

其余样张（F10 画面 / 显示 / 操控 / 按键绑定 / 高级 / 平滑帧间隔 / 帧生成阻塞提示、通知-显存告警 / 限帧条 / 着色器进度）见 [`v0.9.1/preview/`](v0.9.1/preview/)。

## 安装（替换 `vodka.exe`）

以 v0.9.1 为例（旧版本同理）：

1. 用官方 `vodka-win64.zip` / 安装器装好对应版本的 VODKA。**必须整套使用同版本（0.9.1）的 `vodka-launcher.exe` 与 `shader-replace\`（升级时请完整覆盖，保留 `settings.ini` / `bindings.ini` 与缓存即可）。**
2. 备份 VODKA 目录下的 `vodka.exe` → `vodka.exe.orig`。
3. 用本仓库 Release 里的汉化版 `vodka.exe` 覆盖 `vodka.exe`。其它文件（launcher、`shader-replace\`、缓存、`settings.ini`/`bindings.ini`）都不需要动。
4. 进游戏按 F9 / F10 检查；要回滚就把 `vodka.exe.orig` 改回 `vodka.exe`。

汉化版是自编译的（未用官方 PGO，体积比官方 0.9.1 exe 小约 1.24 MiB），`LARP_*` 环境变量、命令行、配置文件与官方完全兼容。

## 汉化了什么 / 没汉化什么

- **已汉化**：F10 设置菜单全部 5 个分页（全部设置项的标签/说明/取值、分组标题、覆盖层、操控、按键绑定、高级引擎覆盖项；0.9.0 新增的平滑帧间隔、纹理锐度、各向异性过滤、全细节反射、色彩滤镜、神经渲染 8 项、飞行器偏航/无数字键盘/滚转/独立开火按键均为中文）、F9 性能面板（全部标签、显存池名、FrameWarp 备注、显存目标/预算后缀）、顶部通知与建议、限帧条、着色器编译进度、F10 底部状态行（超分、DLSS 5 神经渲染多通道状态与运行时错误、帧生成、光线重建、锐化、Reflex、帧扭曲、HDR、窗口模式等）。
- **未汉化**：`tracing` 日志与命令行输出；`settings.ini` / `bindings.ini` 的键名与取值保持英文（只有显示层译为中文，保证与官方配置兼容）；启动器界面本身已自带简体中文（含 0.9.0 的基准测试页）。
- 源码内断言英文文案的单元测试未修改（只做 release 构建）。

每版的完整清单、文件哈希、已知事项见 [`v0.9.1/NOTES.md`](v0.9.1/NOTES.md) / [`v0.9.0/NOTES.md`](v0.9.0/NOTES.md) / [`v0.8.1/NOTES.md`](v0.8.1/NOTES.md) / [`v0.7.7/NOTES.md`](v0.7.7/NOTES.md)。

## 从源码构建

依赖：Git、Rust（rustup）、VS 2022 Build Tools（C++ x64）、Windows SDK（含 `dxc.exe`）；仅在 Windows x64 上构建。

```bash
# 首次会克隆 skuza-oss/vodka 的对应 tag 到 .build/vodka-<版本> 并套用补丁，然后 cargo build --release --locked
bash build.sh 0.9.1

# 已经有打好补丁的源码树（保留 target/ 增量缓存，二次约 5–7 分钟）
bash build.sh 0.9.1 /path/to/vodka-zh-091
```

产物：`<源码目录>/target/x86_64-pc-windows-msvc/release/vodka.exe`，脚本会打印大小与 SHA-256。

| 环境变量 | 说明 |
|---|---|
| `VODKA_RUST_TOOLCHAIN` | 覆盖仓库 `rust-toolchain.toml` 锁定的 Rust 版本（如 `stable`）；不设则用锁定的 1.98.1 |
| `VODKA_UPSTREAM_URL` | 覆盖克隆的上游仓库地址（默认 0.9.1 用 `https://git.vodka.build/skuza/vodka.git`，0.9.0 及更早沿用 `https://github.com/skuza-oss/vodka.git`） |
| `RUSTFLAGS` | 默认 `-C target-cpu=x86-64-v3`（AVX2 及以上）；可改成 `-C target-cpu=native` 或留空 |
| `DXC` | `dxc.exe` 路径；默认自动查找 `Windows Kits\10\bin\10.*\x64\dxc.exe` |
| `VODKA_MIRROR` | 克隆 GitHub 时的前缀（如 `https://gh-proxy.com/`）；默认直连，直连失败会自动改用 gh-proxy 重试 |

手动方式（不用脚本）：

```bash
git clone --depth 1 --branch v0.9.1 https://git.vodka.build/skuza/vodka.git vodka-0.9.1
cd vodka-0.9.1
git apply --binary ../v0.9.1/vodka-zh-0.9.1.patch
cargo build --release --locked -p larp --target x86_64-pc-windows-msvc
```

改文案后补字：

```bash
pip install fonttools
python tools/mk_cjk_font.py .build/vodka-0.9.1 "NotoSansSC[wght].ttf"   # v0.8.x / v0.9.x
python tools/gen_cjk_font.py .build/vodka-0.7.7                          # v0.7.7（需 simsun.ttc + pillow）
```

## 目录结构

```
vodka-zh/
├─ build.sh                       一键克隆 + 套补丁 + 编译（参数：0.9.1 / 0.9.0 / 0.8.1 / 0.7.7）
├─ v0.9.1/
│  ├─ vodka-zh-0.9.1.patch        针对上游 tag v0.9.1 的补丁（含 NotoSansSC.ttf 二进制）
│  ├─ NOTES.md                    汉化范围、哈希、替换/回滚、未汉化项
│  └─ preview/                    larp-overlay 实际渲染出的中文样张（14 张）
├─ v0.9.0/
│  ├─ vodka-zh-0.9.0.patch        针对上游 tag v0.9.0 的补丁（含 NotoSansSC.ttf 二进制）
│  ├─ NOTES.md                    汉化范围、哈希、替换/回滚、未汉化项
│  └─ preview/                    larp-overlay 实际渲染出的中文样张（12 张）
├─ v0.8.1/
│  ├─ vodka-zh-0.8.1.patch        针对上游 tag v0.8.1 的补丁
│  ├─ NOTES.md
│  └─ preview/                    渲染预览（10 张）
├─ v0.7.7/
│  ├─ vodka-zh-0.7.7.patch        针对上游 tag v0.7.7 的补丁（含 cjk16.bin 二进制）
│  ├─ NOTES.md
│  └─ preview/                    渲染预览（2 张）
├─ tools/                         字库/子集字体生成脚本（维护时使用）
├─ CHANGELOG.md
└─ LICENSE                        GPL-3.0（全文）
```

## 发布 Release 时的清单

- 附件：`vodka.exe`（建议命名 `vodka-v0.9.1-zh.exe`，并在说明里写上表 SHA-256）。
- 在 Release 说明里贴出对应源码：上游 tag `vX.Y.Z` + 本仓库对应补丁 + `build.sh`（即本仓库该 tag 的源码树），满足 GPL-3.0 对二进制发布“提供对应源码”的要求。
- `NOTES.md` 里的表格已包含官方包、官方 exe、汉化版 exe 的大小与 SHA-256，可直接引用。
- **给 VodkaRuntimeHelper 自动识别用**：tag 用 `v0.9.1-zh.1` 这类含版本号的形式，附件为 `.exe`（例如 `vodka-v0.9.1-zh.exe`），并且是已发布（非 draft）的 Release；助手「内置汉化 → 替换汉化」会从 `suckbus/vodka-zh` 的 Releases 按版本匹配下载，并用内置 SHA-256 校验（v0.9.1：`c50715ff6cc161f9a00a93afa10096bb3091ce6987a03cb4e94fcacb36e9eea2`；v0.9.0：`732ec6d444db8350d4f0c89396d2402a3eb00957a6cf932130c440eda7ce40b8`）。新增版本时需同步更新助手里的版本/哈希目录。

## 许可与致谢

- 本汉化补丁为 VODKA 的衍生作品，随上游采用 **GPL-3.0-or-later**，见 [LICENSE](LICENSE)；上游版权归 [skuza-oss/vodka](https://github.com/skuza-oss/vodka) 及其贡献者所有。
- 其他第三方组件与完整声明见 [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md)。
- 中文字体：v0.8.x / v0.9.x 内嵌 **Noto Sans SC** 子集（SIL Open Font License 1.1，来自 [google/fonts](https://github.com/google/fonts/tree/main/ofl/notosanssc)）；v0.7.7 点阵由系统宋体渲染生成，不随仓库分发字体文件。
- Archivo 字体（SIL OFL 1.1）来自上游仓库。

---

### English summary

Unofficial Simplified Chinese localization for the in-game overlay (F9 perf HUD, F10 settings menu, notifications) of VODKA. Patches target upstream tags `v0.9.1`, `v0.9.0`, `v0.8.1` (the 0.8.1 prebuilt also works on 0.8.0) and `v0.7.7`; prebuilt `vodka.exe` binaries are attached to Releases. For v0.9.1, replace only `vodka.exe` in a complete official v0.9.1 install (keep the official `vodka-launcher.exe` and `shader-replace/` from the same release). Upstream v0.9.1 sources are hosted at `https://git.vodka.build/skuza/vodka`. Build with `bash build.sh 0.9.1`. Licensed under GPL-3.0-or-later, same as upstream. Not affiliated with the VODKA project.
