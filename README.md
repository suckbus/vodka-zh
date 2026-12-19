# VODKA 覆盖层汉化（F9 / F10 / 通知）

给 [VODKA](https://github.com/skuza-oss/vodka) 游戏内覆盖层（F9 性能面板、F10 设置菜单、顶部通知/限帧条/着色器进度）做的简体中文汉化补丁 + 预编译 `vodka.exe`。

> **非官方汉化。** 与 VODKA 作者 skuza 及上游项目无关，不是官方发行版，也不包含任何游戏文件。问题请提到本仓库的 Issues，不要去上游反馈。

## 版本对照

| VODKA 版本 | 覆盖层 | 补丁 | 说明 | 汉化版 `vodka.exe` |
|---|---|---|---|---|
| **v0.8.1**（预编译 exe 同样适用于 v0.8.0） | 新 `larp-overlay` crate（Archivo 矢量字体 + Noto Sans SC 回退） | [`v0.8.1/vodka-zh-0.8.1.patch`](v0.8.1/vodka-zh-0.8.1.patch) · 41 文件 936+/986− | [v0.8.1/NOTES.md](v0.8.1/NOTES.md) | Release 附件 · 36,516,352 B · `6f046965…f0018` |
| v0.7.7 | 旧 `overlay.rs`（5×9 点阵 + 16×16 宋体点阵回退） | [`v0.7.7/vodka-zh-0.7.7.patch`](v0.7.7/vodka-zh-0.7.7.patch) · 31 文件 884+/577− | [v0.7.7/NOTES.md](v0.7.7/NOTES.md) | 可用 `build.sh 0.7.7` 自构建 · 34,551,808 B · `fedf3c82…0abce` |

v0.8.0 把覆盖层整体重写为独立 crate，0.7.7 的补丁无法套用，所以两版各有一份补丁；当前 Release 提供 v0.8.1 的汉化 `vodka.exe`（0.8.1 仅修复了 launcher，`vodka.exe` 与 0.8.0 通用），v0.7.7 保留源码补丁供自行构建。补丁本身针对上游 `v0.8.1` 源码树。

## 预览（v0.8.1）

| F10 画面 | F9 性能面板 |
|---|---|
| ![F10 画面](v0.8.1/preview/F10-画面.png) | ![F9 完整面板](v0.8.1/preview/F9-完整面板.png) |

其余样张（F10 显示 / 操控 / 按键绑定 / 高级 / 帧生成阻塞提示、通知-显存告警 / 限帧条 / 着色器进度）见 [`v0.8.1/preview/`](v0.8.1/preview/)。

## 安装（替换 `vodka.exe`）

以 v0.8.1 为例（0.7.7 同理）：

1. 用官方 `vodka-win64.zip` / 安装器装好对应版本的 VODKA。**v0.8.1 的启动器修复在 `vodka-launcher.exe` 里，必须保留官方 0.8.1 的 launcher。**
2. 备份 VODKA 目录下的 `vodka.exe` → `vodka.exe.orig`。
3. 用本仓库 Release 里的汉化版 `vodka.exe` 覆盖 `vodka.exe`。其它文件（launcher、`shader-replace\`、缓存、`settings.ini`/`bindings.ini`）都不需要动。
4. 进游戏按 F9 / F10 检查；要回滚就把 `vodka.exe.orig` 改回 `vodka.exe`。

汉化版是自编译的（未用官方 PGO，体积比官方小约 1.2 MB），`LARP_*` 环境变量、命令行、配置文件与官方完全兼容。

## 汉化了什么 / 没汉化什么

- **已汉化**：F10 设置菜单（5 个分页、129 个设置项及说明、17 个分组、取值显示、改键页 39 项）、F9 性能面板（全部标签、显存池名、FrameWarp 备注）、顶部通知与建议、限帧条、着色器编译进度、以及 F10 底部状态行（超分 / 帧生成 / 光线重建 / Reflex / HDR / 窗口模式等约 100+ 条）。
- **未汉化**：日志与命令行输出、底层 GPU 模块透传的英文建议片段；`settings.ini` / `bindings.ini` 的键名与值保持英文（只有显示层译为中文，保证与官方配置兼容）；启动器界面本身已自带简体中文。
- 源码内断言英文文案的单元测试未修改（只做 release 构建）。

每版的完整清单、文件哈希、已知事项见 [`v0.8.1/NOTES.md`](v0.8.1/NOTES.md) / [`v0.7.7/NOTES.md`](v0.7.7/NOTES.md)。

## 从源码构建

依赖：Git、Rust（rustup）、VS 2022 Build Tools（C++ x64）、Windows SDK（含 `dxc.exe`）；仅在 Windows x64 上构建。

```bash
# 首次会克隆 skuza-oss/vodka 的对应 tag 到 .build/vodka-<版本> 并套用补丁，然后 cargo build --release --locked
VODKA_RUST_TOOLCHAIN=stable bash build.sh 0.8.1

# 已经有打好补丁的源码树（保留 target/ 增量缓存，二次约 5 分钟）
VODKA_RUST_TOOLCHAIN=stable bash build.sh 0.8.1 /path/to/vodka-zh-081
```

产物：`<源码目录>/target/x86_64-pc-windows-msvc/release/vodka.exe`，脚本会打印大小与 SHA-256。

| 环境变量 | 说明 |
|---|---|
| `VODKA_RUST_TOOLCHAIN` | 覆盖仓库 `rust-toolchain.toml` 锁定的 Rust 版本（如 `stable`）；不设则用锁定的 1.98.1 |
| `RUSTFLAGS` | 默认 `-C target-cpu=x86-64-v3`（AVX2 及以上）；可改成 `-C target-cpu=native` 或留空 |
| `DXC` | `dxc.exe` 路径；默认自动查找 `Windows Kits\10\bin\10.*\x64\dxc.exe` |
| `VODKA_MIRROR` | 克隆 GitHub 时的前缀（如 `https://gh-proxy.com/`）；默认直连，直连失败会自动改用 gh-proxy 重试 |

手动方式（不用脚本）：

```bash
git clone --depth 1 --branch v0.8.1 https://github.com/skuza-oss/vodka.git vodka-0.8.1
cd vodka-0.8.1
git apply --binary ../v0.8.1/vodka-zh-0.8.1.patch
cargo build --release --locked -p larp --target x86_64-pc-windows-msvc
```

改文案后补字：

```bash
pip install fonttools
python tools/mk_cjk_font.py .build/vodka-0.8.1 "NotoSansSC[wght].ttf"   # v0.8.x
python tools/gen_cjk_font.py .build/vodka-0.7.7                          # v0.7.7（需 simsun.ttc + pillow）
```

## 目录结构

```
vodka-zh/
├─ build.sh                       一键克隆 + 套补丁 + 编译（参数：0.8.1 或 0.7.7）
├─ v0.8.1/
│  ├─ vodka-zh-0.8.1.patch        针对上游 tag v0.8.1 的补丁（含 NotoSansSC.ttf 二进制）
│  ├─ NOTES.md                    汉化范围、哈希、替换/回滚、未汉化项
│  └─ preview/                    larp-overlay 实际渲染出的中文样张（10 张）
├─ v0.7.7/
│  ├─ vodka-zh-0.7.7.patch        针对上游 tag v0.7.7 的补丁（含 cjk16.bin 二进制）
│  ├─ NOTES.md
│  └─ preview/                    渲染预览（2 张）
├─ tools/                         字库/子集字体生成脚本（维护时使用）
├─ CHANGELOG.md
└─ LICENSE                        GPL-3.0（全文）
```

## 发布 Release 时的清单

- 附件：`vodka.exe`（建议命名 `vodka-v0.8.1-zh.exe`，并在说明里写上表 SHA-256）。
- 在 Release 说明里贴出对应源码：上游 tag `vX.Y.Z` + 本仓库对应补丁 + `build.sh`（即本仓库该 tag 的源码树），满足 GPL-3.0 对二进制发布“提供对应源码”的要求。
- `NOTES.md` 里的表格已包含官方包、官方 exe、汉化版 exe 的大小与 SHA-256，可直接引用。
- **给 VodkaRuntimeHelper 自动识别用**：tag 用 `v0.8.1-zh.1` 这类含版本号的形式，附件为 `.exe`（例如 `vodka-v0.8.1-zh.exe`），并且是已发布（非 draft）的 Release；助手「内置汉化 → 替换汉化」会从 `suckbus/vodka-zh` 的 Releases 按版本匹配下载，并用内置 SHA-256（v0.8.1：`6f046965703a4b4c230de486efc1c76a775c085b680adab984ff0f75561f0018`）校验。

## 许可与致谢

- 本汉化补丁为 VODKA 的衍生作品，随上游采用 **GPL-3.0-or-later**，见 [LICENSE](LICENSE)；上游版权归 [skuza-oss/vodka](https://github.com/skuza-oss/vodka) 及其贡献者所有。
- 其他第三方组件与完整声明见 [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md)。
- 中文字体：v0.8.x 内嵌 **Noto Sans SC** 子集（SIL Open Font License 1.1，来自 [google/fonts](https://github.com/google/fonts/tree/main/ofl/notosanssc)）；v0.7.7 点阵由系统宋体渲染生成，不随仓库分发字体文件。
- Archivo 字体（SIL OFL 1.1）来自上游仓库。

---

### English summary

Unofficial Simplified Chinese localization for the in-game overlay (F9 perf HUD, F10 settings menu, notifications) of [VODKA](https://github.com/skuza-oss/vodka). Patches target upstream tags `v0.8.1` (the prebuilt `vodka.exe` also works on 0.8.0) and `v0.7.7`; prebuilt `vodka.exe` binaries are attached to Releases. Replace only `vodka.exe` in your VODKA folder (keep the official `vodka-launcher.exe`). Build with `VODKA_RUST_TOOLCHAIN=stable bash build.sh 0.8.1`. Licensed under GPL-3.0-or-later, same as upstream. Not affiliated with the VODKA project.
