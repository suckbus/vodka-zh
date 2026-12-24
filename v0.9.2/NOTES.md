# VODKA v0.9.2 覆盖层汉化说明（F9 / F10 / 通知）

适用版本：VODKA **v0.9.2**（上游官方仓库已迁至 `https://git.gtahub.st/skuza/vodka`，tag `v0.9.2`，提交 `330ec3044bb28214297d22537148ecd81efd78fd`）。
0.9.2 相对 0.9.1 修改了 242 个文件（其中 Rust 源码 148 个，与 0.9.1 汉化补丁涉及的 45 个 `.rs` 文件重叠 23 个），F10 新增两个独立分页和大量手柄/DualSense 文案，0.9.1 补丁既不能直接套用，也不能沿用 0.9.1 汉化 exe，**需要更新汉化**。

## 为什么必须更新汉化

- F10 分页由 5 个增至 **7 个**：新增「**手柄**」（Controller 按键重映射、预设与说明）和「**DualSense**」独立分页；原「操控」页拆出手柄部分并新增「**键盘油门渐进**」。
- 新增 **114 项** `controller_*` 设置及大量选项值：自适应扳机强度、瞄准/射击/加速/刹车独立扳机与「跟随扳机」（标签与默认值「与扳机强度相同」）、触觉增强、手柄扬声器/静音键、灯条颜色与杰森/露西娅专属颜色、玩家指示灯通缉星级、触摸板模式与四向滑动/按住手势、Create 键、DualSense Edge 背键/Fn 键，以及步行/驾驶/飞行/无人机/船只/手机多套按键重映射。
- 其他新增/改写：键鼠/手柄操作提示样式（`PromptStyle`）、DLSS 超分与光线重建独立预设、RR 预设请求状态行、手柄连接方式与手柄按钮图标显示逻辑（图标内 `L1/R2` 等品牌标识保留矢量绘制，文字态如 `按下按键`/`未绑定` 已汉化）。
- 上游发布说明标注本次为 `0 shader rebuilds, 0 translation table changes`（指游戏内文本表与着色器重建无变化），与覆盖层 UI 汉化无关；9 位图块布局未变，但 `shader-replace\` 与 `vodka-launcher.exe` 仍须使用官方 v0.9.2 整套文件。

## 哈希对照

| 对象 | 大小 | SHA-256 |
|---|---|---|
| 官方 v0.9.2 `vodka-win64.zip`（官方原包） | 28,463,785 字节 | `8661734d7297ecf32f295c882f81f193d0ed5b208aa2a840608133d46a92fb3c`（与官方 SHA256SUMS 一致） |
| ├ 官方 `vodka.exe`（包内原版） | 44,504,576 字节 | `286fd48de30c2ee1638cfd88cf37002e3e44a0b69317090cfb2f46845283426d` |
| ├ 官方 `vodka-launcher.exe`（v0.9.2） | 21,630,976 字节 | `8494b6703596cbd0fc3e9e8ff5f7e90700c17421b4f497ba488239847042328a` |
| 官方 `VODKA-Setup.exe`（0.9.2 安装器） | 21,677,418 字节 | `43e8177f5fbf38e379b0cda1606b9773d55da78bd1f7420cd9eb237035051b44`（与官方 SHA256SUMS 一致） |
| **汉化版 `vodka.exe`**（Release 附件 `vodka-v0.9.2-zh.exe`） | 40,932,864 字节 | `4ddcc85bbd749878954ee454fb45a0040355413b05b0322840dde287792d8838` |

> 汉化版由上游 tag `v0.9.2`（`330ec30`）源码 `cargo build --release --locked -p larp --target x86_64-pc-windows-msvc` 自编译
> （仓库锁定工具链 Rust `1.98.1`，`RUSTFLAGS="-C target-cpu=x86-64-v3"`，`VODKA_BUILD_ID="91e3fde53d93-20261223170129"`），
> 未使用官方 PGO，体积比官方 exe 小约 3.41 MiB；功能与上游 0.9.2 的 `vodka.exe` 一致。
>
> **构建标记说明（已内置 0.9.1 验证过的修复）**：官方 `vodka.exe` 与 `vodka-launcher.exe` 内嵌的构建标记均为 `91e3fde53d93-20261223170129`（对应提交 `91e3fde53d937761497c1f7ceec9d54c5f6acbbf`，为 tag 提交 `330ec30` 的父提交，CI 发布构建时写入的标记）。启动器用字符串相等比对其自身 `VODKA_BUILD_ID` 判定配对。本汉化版嵌入同一标记后，启动器识别为配对构建（`Paired`），**不会弹出「缺少匹配的构建标记 / custom or dev build」警告，启动器内的 DXR 驱动设置修复/还原功能保持可用**。若自编译时不设 `VODKA_BUILD_ID`（`build.rs` 默认写 `dev`）或写成 `zh-...` 自定义值，警告会重新出现。不同编译路径/工具链下重跑 `build.sh` 得到的 exe 哈希可能不同，以本文哈希或实机 SHA-256 为准。

## 替换 / 回滚

1. 先用官方 `vodka-win64.zip`（或安装器）完整安装 **v0.9.2**（含 v0.9.2 的 `vodka-launcher.exe` 与 `shader-replace\`），保留原有 `settings.ini` / `bindings.ini` 与缓存。
   **不要**把 v0.9.2 汉化 exe 放进 0.9.1 安装目录混用（跨版本覆盖层/图块与启动器逻辑不一致）。
2. 把 VODKA 目录下的 `vodka.exe` 备份为 `vodka.exe.orig`，再用汉化版 `vodka.exe`（附件名 `vodka-v0.9.2-zh.exe`，重命名即可）覆盖 `vodka.exe`。
   其它文件（launcher、shader-replace、缓存、settings.ini / bindings.ini）都不需要动。
3. 回滚：把 `vodka.exe.orig` 改回 `vodka.exe`（或用官方 0.9.2 zip 重新解压）。

> 官方 `vodka-launcher.exe` 自带简体中文，本汉化只覆盖游戏内 F9 / F10 / 通知与覆盖层状态提示。启动器安装路径/自定义路径若指向别处（可在 `%APPDATA%\app.skuza.vodka\launcher-config.json` 的 `paths.larpExe` 查看），替换前请确认替换的是启动器实际加载的那个 `vodka.exe`。

## 本次汉化做了什么（相对 v0.9.1 汉化）

以 0.9.1 汉化对上游 v0.9.2 做三方合并（4 个文件出现 9 处冲突：`rr.rs` 2、`settings/file.rs` 1、`catalog.rs` 4、`view.rs` 2，已全部人工重解并恢复 `view.rs` 的 `follows` 标签分支），再补译全部新增/改写文案：

共 47 个文件（46 个源码/示例文件修改 + 新增字体 `NotoSansSC.ttf`），+1,679 / −1,455 行：

1. **手柄与 DualSense 设置项（`larp-game/src/settings.rs`）**：114 个 `controller_*` 设置的 `label` / `about` 全部汉化（符合上游标签 1–34 字节/字符约束与说明长度限制）。非手柄英文标签只剩品牌名 `HDR10`、`NVIDIA Reflex`。
2. **选项取值（`catalog.rs` `choice()`）**：删掉上游对 `controller_` 前缀直接 `capital(text)` 的英文兜底分支，改为显式中文映射（关/开、蓝牙、USB、自动、地图/滑动/地图与滑动、叉键/圆圈键/方块键/三角键、方向键上/下/左/右、`Options` 按官方保留、`Options / Menu` 按官方保留、`叉键 / A` 等组合值、`L1`/`R2`/`L1 / LB` 等品牌键位标识保留英文）。
   - 灯条颜色 7 色采用官方译名：琥珀色、蓝色、绿色、品红色、紫色、红色、白色。
   - 手柄扬声器采用官方译名：仅手柄、手柄和主输出；静音键选项 `手柄扬声器`。
3. **手柄改键与界面显示（`change.rs`、`view.rs`、`controls.rs`、`input.rs`、`layout.rs`、`draw.rs` 等）**：改键中橙色提示 `按下按键`、底部提示 `请在 5 秒内按下手柄按键。按 Esc 取消。`、按键未绑定/默认值文字、`跟随扳机` 标签（`FOLLOWS`）与右侧默认值（`灯条颜色`、`与扳机强度相同`）。内部逻辑串（如 `layer_default()` 返回的英文串）因参与代码相等判断故意不改，只在显示层翻译。
4. **DualSense 预设与分页文案**：手柄预设说明（如 PS5 原生/增强等说明文案）、DualSense 页说明、`键盘油门渐进` 及其毫秒档位、键鼠/手柄提示样式选项、DLSS 超分与光线重建独立预设及 RR 预设请求状态行等全部补译。
5. **术语对齐官方启动器**：从上游 `launcher/src/locales/zh-CN.ts` 提取 2,444 条官方中英对照，手柄/DualSense 术语直接复用官方译法（`键盘油门渐进`、`灯条颜色`、`杰森的灯条颜色`、`露西娅的灯条颜色`、`触觉增强`、`与扳机强度相同` 等），`DualSense` 产品名保留英文，与已有 F10 汉化风格（`画面`/`操控`/`手柄`）保持一致。
6. **中文字体**：`crates/larp-overlay/assets/NotoSansSC.ttf` 用仓库 `tools/mk_cjk_font.py` 按最终 0.9.2 源码重新子集化（Noto Sans SC Medium `wght=500`），请求 904 字、覆盖 903 字（仅缺源码注释里的 emoji `🐈`，不进界面；全部源码 CJK 汉字覆盖缺字为 0），244,432 字节，SIL OFL 1.1。
7. **未改动项**：日志（`tracing`）、`println!` 控制台输出、shader 汇编片段、`settings.ini`/`bindings.ini` 键值保持英文；手柄矢量按键图标内的字母绘制未改；官方启动器自带中文无需改动。

## 预览

`preview/` 内为本版 `larp-overlay` 实际渲染函数生成的 16 张中文样张（沿用 12 张经典视图 + 新增手柄/DualSense 4 张：「F10-手柄」「F10-DualSense」「F10-DualSense-跟随扳机」「F10-手柄-改键中」）：

| | |
|---|---|
| ![F10 手柄](preview/F10-手柄.png) | ![F10 DualSense](preview/F10-DualSense.png) |
| ![F10 手柄改键中](preview/F10-手柄-改键中.png) | ![F10 DualSense 跟随扳机](preview/F10-DualSense-跟随扳机.png) |
| ![F10 画面](preview/F10-画面.png) | ![F10 操控](preview/F10-操控.png) |
| ![F10 神经渲染 DLSS 5](preview/F10-神经渲染DLSS5.png) | ![F10 覆盖层与快捷键](preview/F10-覆盖层与快捷键.png) |
| ![F9 完整面板](preview/F9-完整面板.png) | ![通知-显存告警](preview/通知-显存告警.png) |

> 样张脚注中的 `VODKA 0.7.8-beta.4` 与 F9 标题的 `0.7.8` 是上游示例程序里写死的 `VERSION` 常量，真实 exe 显示 `0.9.2`。

## 已知事项

- 源码内断言英文文案的单元测试未修改，只做 release 构建与样张渲染验证；自编译版未使用官方 PGO。
- **上游仓库再次迁移**：旧 Forgejo 地址 `https://git.vodka.build/skuza/vodka` 已 302 跳转到主页 `https://vodka.build/`（git 克隆会报 `unable to update url base from redirection`）。新地址为 `https://git.gtahub.st/skuza/vodka`（git URL `https://git.gtahub.st/skuza/vodka.git`），已用 `ls-remote` 确认上面保留了 `v0.9.0`、`v0.9.1`、`v0.9.2` 等 tag。本版 `build.sh` 对 `0.9.2` 与 `0.9.1` 默认从 `git.gtahub.st` 克隆（`VODKA_UPSTREAM_URL` 可覆盖）。
- **克隆网络提示**：若在 Windows 上直连 `git.gtahub.st` 很慢或 git 拉包报 `schannel: server closed abruptly`，可在代理环境下克隆，或给 git 加 `-c http.sslBackend=openssl -c http.version=HTTP/1.1` 重试；动态接口/大 pack 流偶发断流时重试即可。
- **若看到「缺少匹配的构建标记」警告**：说明使用的 `vodka.exe` 未嵌入官方构建标记（如手动 `cargo build` 未设 `VODKA_BUILD_ID` 导致写入 `dev`），或替换的不是启动器实际加载路径下的 `vodka.exe`。请换用本 Release 附件，或用 `build.sh 0.9.2`（默认已内置 `91e3fde53d93-20261223170129`）重新构建并确认替换路径正确。

## 复现 / 后续维护

- 补丁：`v0.9.2/vodka-zh-0.9.2.patch`（47 个文件，+1,679 / −1,455，608,889 字节，含 `NotoSansSC.ttf` 二进制；已在全新克隆的 v0.9.2 基线上验证 `git apply --binary --check`、`git apply --binary` 与 `git apply --reverse --check --binary` 全部通过，并与构建用源码树逐文件一致）。
- 一键构建（在仓库根目录执行，`build.sh` 已默认设置好克隆地址与官方 `VODKA_BUILD_ID`）：

  ```bash
  bash build.sh 0.9.2
  # 已有打好补丁的源码树时：
  bash build.sh 0.9.2 /path/to/vodka-zh-092
  ```

- 手动构建：

  ```bash
  git clone --depth 1 --branch v0.9.2 https://git.gtahub.st/skuza/vodka.git vodka-0.9.2
  cd vodka-0.9.2
  git apply --binary ../v0.9.2/vodka-zh-0.9.2.patch
  VODKA_BUILD_ID="91e3fde53d93-20261223170129" cargo build --release --locked -p larp --target x86_64-pc-windows-msvc
  ```

- 中文样张：先 `cargo build --release --locked -p larp-overlay --example preview --target x86_64-pc-windows-msvc` 编译示例，再运行生成的 `target/x86_64-pc-windows-msvc/release/examples/preview.exe ember 1 <输出目录>`（避免 `cargo run` 在部分安全软件下触发 `os error 5`）。样张为 7 分页布局。
