# VODKA v0.9.1 覆盖层汉化说明（F9 / F10 / 通知）

适用版本：VODKA **v0.9.1**（上游发布于 `https://git.vodka.build/skuza/vodka` tag `v0.9.1`，提交 `b97d1a94dc5a3dd8f063efb51b03c734fbf9af59`）。
0.9.1 相对 0.9.0 修改了 3,261 个文件（其中 Rust 源码约 210 个），F10 设置菜单、F9 状态行、按键绑定、超分/光追状态行和通知均有新增或改写的英文文案，0.9.0 汉化不能直接用，**需要更新汉化**。

## 为什么必须更新汉化

- 新增「**原始反射**」（`Raw reflections`）功能：F10 设置项与说明、游戏默认/菜单双套文案、F10 底部生效状态与失败/回退提示、DLSS/超分/菜单锁定提示均改为英文（`crates/larp-gpu/src/rrraw/state.rs`、`larp-hle/src/settings.rs`、`larp-gpu/src/rr.rs` 等）。
- F10 覆盖层分组新增「**设置菜单按键**」「**第一人称按键**」两个快捷键项，性能面板新增三态模式「关 / 简洁 / 完整」（`off/simple/full`），原 `performance_overlay` 重命名为「性能面板」并改写说明。
- 改键冲突、改键取消、帧生成回退 FSR 建议、光线追踪未开启/未开始告警、驱动着色器缓存检查进度（含已用时长）、光栅性能诊断建议（如无更高帧率上限可设）等均为 0.9.1 新文案或改写文案。

## 哈希对照

| 对象 | 大小 | SHA-256 |
|---|---|---|
| 官方 v0.9.1 `vodka-win64.zip`（官方原包） | 26,915,778 字节 | `4d03d6493c246b33a69490f38fe852b56cd525ea1ff137b9d4b28b870410e068`（与官方 SHA256SUMS 一致） |
| ├ 官方 `vodka.exe`（包内原版） | 41,388,032 字节 | `b9df5fb8354f0c940c2549e86c330996f026f0b571927f3e58c8b7a2148aa346` |
| ├ 官方 `vodka-launcher.exe`（v0.9.1） | 20,782,080 字节 | `5b6c144fad206eb7d7ad7be08bff07b97ede90a575627a0dbac125fa06f0ef38` |
| 官方 `VODKA-Setup.exe`（0.9.1 安装器） | — | `f8717ec41bc018cccf6e2a35fecb4c01cfbaca4fa3e28f3895f1a84f95798ccd`（与官方 SHA256SUMS 一致） |
| **汉化版 `vodka.exe`**（Release 附件 `vodka-v0.9.1-zh.exe`） | 40,084,992 字节 | `c50715ff6cc161f9a00a93afa10096bb3091ce6987a03cb4e94fcacb36e9eea2` |

> 汉化版由上游 `v0.9.1` 源码 `cargo build --release --locked -p larp --target x86_64-pc-windows-msvc` 自编译
> （仓库锁定工具链 Rust `1.98.1`，`RUSTFLAGS="-C target-cpu=x86-64-v3"`，`VODKA_BUILD_ID="b97d1a94dc5a-20261223022120"`），
> 未使用官方 PGO，体积比官方 exe 小约 1.24 MiB；功能与上游 0.9.1 的 `vodka.exe` 一致。
> **构建标记说明**：`VODKA_BUILD_ID` 采用官方 v0.9.1 发布版的构建标记（`12位提交哈希-14位UTC时间戳`），因为官方启动器会严格校验该格式并与自身 `shader-replace` 包比对。若写成 `zh-0.9.1-...` 这类自定义格式，启动器会提示「此自定义或开发版 vodka.exe 缺少匹配的构建标记」，并禁用 System 页基于构建标记校验的 DXR 驱动设置修复/还原；嵌入官方标记后汉化源码基线与官方同为 `v0.9.1`（`b97d1a94`）、9 位图块完全兼容，启动器识别为配对构建，不再出现上述警告。不同编译路径/工具链下重跑 `build.sh` 得到的 exe 哈希可能不同，以本文哈希对照表或实机 SHA-256 为准。

## 替换 / 回滚

1. 解压官方 `vodka-win64.zip`（0.9.1，含 0.9.1 的 `vodka-launcher.exe` 与 0.9.1 的 `shader-replace\`）到游戏用的 VODKA 目录（保留原有 `settings.ini` / `bindings.ini` 与缓存即可）。
2. 把解压出的 `vodka.exe` 备份为 `vodka.exe.orig`，再用汉化版 `vodka.exe`（附件名 `vodka-v0.9.1-zh.exe`，重命名即可）覆盖 `vodka.exe`。
   其它文件（launcher、shader-replace、缓存、settings.ini / bindings.ini）都不需要动。
3. 回滚：把 `vodka.exe.orig` 改回 `vodka.exe`（或用官方 zip 重新解压）。

> 官方 `vodka-launcher.exe` 自带简体中文，本汉化不涉及启动器；汉化只覆盖游戏内 F9 / F10 / 通知与覆盖层状态提示。

## 本次汉化做了什么（相对 v0.9.0 汉化）

共 46 个文件（含重新子集化的 `NotoSansSC.ttf`），+1,269 / −1,176 行。以 0.9.0 汉化补丁对上游 v0.9.1 做三方合并（15 个文件有冲突共 34 处，已全部人工重解），再补译 0.9.1 新增/改写文案：

1. **原始反射**：`larp-game/src/settings.rs` 与 `catalog.rs` 的「原始反射」标签/说明；`larp-gpu/src/rrraw/state.rs` 的 `status()`（已生效/部分失败切回自带滤镜/本次已停止下次重试/未生效需启动开启 DLSS+光线重建）；`larp-hle/src/settings.rs` 的锁定原因（含 `LARP_RR_RAW` 环境变量提示、失败无法关闭需重启）与选项下方说明；`larp-gpu/src/rr.rs`、`dlss.rs` 在原始反射运行期间保持超分/RR 开启的提示。
2. **快捷键与性能面板**：`设置菜单按键`、`第一人称按键`、`性能面板`（取值「关 / 简洁 / 完整」，沿用菜单既有 `simple` → `简洁` 术语）及说明、`选择「关闭」可禁用快捷键`；`第一人称视角` 说明去掉旧版「按 F7 进入第一人称」硬编码，改为通用说明。
3. **改键与设置菜单交互**：`该按键已被占用。`（菜单内改键冲突）、`该按键已被快捷键占用。`（与系统快捷键冲突）、`已取消改键。`、`该按键已被快捷键占用。`（settings.rs）；底部键位提示更新为 `Tab 下一分页`（0.9.1 支持循环分页）等。
4. **状态行 / 通知补全**：DLSS 状态行按 0.9.1 动态 FSR/XeSS 版本号格式重译（如 `FSR 4.0 生效中。`）；`帧生成类型` 自动回退 FSR 提示（`本次将自动使用 FSR。…`）；光线追踪告警（`光线追踪已关闭` / `光线追踪尚未开始`）与光追光栅建议（`房间可能显示为蓝色或白色。你可以继续游玩。`）；`正在检查驱动的着色器缓存` 及 `已用时 mm:ss，可能超过一分钟`；HDR 状态与限制器文本按 0.9.1 结构重译。
5. **中文字体**：`crates/larp-overlay/assets/NotoSansSC.ttf` 用 `tools/mk_cjk_font.py` 按 0.9.1 全部源码重新子集化（Noto Sans SC Medium `wght=500`），请求 847 字、覆盖 846 字（仅缺源码注释里的 emoji `🐈`，不参与界面渲染），227,748 字节，SIL OFL 1.1。
6. **未改动项**：`launcher/` 官方已自带简体中文（包括 0.9.1 新增的「线性 / 二次曲线」摇杆曲线官方翻译，菜单中文也沿用「线性 / 二次曲线」保持一致）；日志（tracing）、`println!` 控制台输出、配置文件键值仍为英文，保证与官方兼容。

## 预览

`preview/` 内为本版 `larp-overlay` 实际渲染函数生成的 14 张中文样张（新增「F10-原始反射」「F10-覆盖层与快捷键」）：

| | |
|---|---|
| ![F10 原始反射](preview/F10-原始反射.png) | ![F10 覆盖层与快捷键](preview/F10-覆盖层与快捷键.png) |
| ![F10 画面](preview/F10-画面.png) | ![F10 显示](preview/F10-显示.png) |
| ![F10 操控](preview/F10-操控.png) | ![F10 按键绑定](preview/F10-按键绑定.png) |
| ![F10 高级](preview/F10-高级.png) | ![F10 帧生成阻塞提示](preview/F10-帧生成阻塞提示.png) |
| ![F10 平滑帧间隔与细节新选项](preview/F10-平滑帧间隔与细节新选项.png) | ![F10 神经渲染 DLSS 5](preview/F10-神经渲染DLSS5.png) |
| ![F9 完整面板](preview/F9-完整面板.png) | ![通知-显存告警](preview/通知-显存告警.png) |
| ![通知-限帧条](preview/通知-限帧条.png) | ![通知-着色器进度](preview/通知-着色器进度.png) |

> 样张脚注中的 `VODKA 0.7.8-beta.4` 与 F9 标题的 `0.7.8` 是上游示例程序里写死的 `VERSION` 常量，真实 exe 显示 `0.9.1`。

## 已知事项

- 源码内断言英文文案的单元测试未修改（如 `settings.rs` 中 `Game Default (TAAU)` 断言），只做 release 构建与样张渲染验证。
- 自编译版未使用官方 PGO。
- **上游仓库地址变更**：GitHub 镜像 `skuza-oss/vodka` 已于 2026-12-22 被 DMCA 封禁（HTTP API 返回 `Repository access blocked` / `dmca`），0.9.1 起上游源码与发布均在 `https://git.vodka.build/skuza/vodka`。本版本 `build.sh` 对 `0.9.1` 默认从 `git.vodka.build` 克隆（0.9.0 及更早 tag 保留原地址逻辑）。
- **若看到「缺少匹配的构建标记」警告**：把 `VODKA_BUILD_ID` 设为 `zh-...` 等非 `12位hex-14位数字` 格式的自编译版会被官方启动器判为无标记开发版，在启动预检/健康检查中弹出「此自定义或开发版 vodka.exe 缺少匹配的构建标记」警告，并限制启动器内 DXR 驱动设置修复/还原。改用本 Release 的 `vodka-v0.9.1-zh.exe` 覆盖 `vodka.exe` 即可消除（已内嵌官方 `b97d1a94dc5a-20261223022120` 构建标记）。

## 复现 / 后续维护

- 补丁：`v0.9.1/vodka-zh-0.9.1.patch`（46 个文件，+1,269 / −1,176，含 `NotoSansSC.ttf` 二进制；已在全新解压/克隆的上游 `v0.9.1` 上验证 `git apply --binary` 干净应用、`git apply --reverse --check` 通过，且与构建用源码树逐文件一致）。
- 一键构建（在仓库根目录执行）：

  ```bash
  bash build.sh 0.9.1
  # 已有打好补丁的源码树时：
  bash build.sh 0.9.1 /path/to/vodka-zh-091
  ```

- 手动构建：

  ```bash
  git clone --depth 1 --branch v0.9.1 https://git.vodka.build/skuza/vodka.git vodka-0.9.1
  cd vodka-0.9.1
  git apply --binary ../v0.9.1/vodka-zh-0.9.1.patch
  VODKA_BUILD_ID="b97d1a94dc5a-20261223022120" cargo build --release --locked -p larp --target x86_64-pc-windows-msvc
  ```

- 中文样张：`cargo run --release --locked -p larp-overlay --example preview -- ember 1.0 <输出目录>`（若遇到 cargo 启动子进程被安全软件拦截导致 `os error 5`，可直接运行 `target/release/examples/preview.exe`）。
