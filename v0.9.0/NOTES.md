# VODKA v0.9.0 覆盖层汉化说明（F9 / F10 / 通知）

适用版本：VODKA **v0.9.0**（2026-12-22 发布，上游 tag `v0.9.0`）。
0.9.0 相比 0.8.1 是一次大版本更新（约 394 个提交、300 个文件）：覆盖层、F10 菜单、F9 性能面板相关代码与文案均有改动，**必须出新版汉化**，0.8.1 的 exe 不能直接用于 0.9.0。

## 为什么必须更新汉化

- 0.9.0 新增 **平滑帧间隔**、**纹理锐度 / 16x 各向异性过滤 / 全细节反射 / 色彩滤镜**，以及 **DLSS 5 神经渲染的实时调节**（通道数、风格、强度、细节、局部色调、皮肤细节、自动遮罩、预设）等 F10 设置项；旧汉化没有这些条目。
- F10「覆盖层」「操控」「按键绑定」有新增或改写：飞行器新增「肩键控制飞行器偏航」「无数字键盘飞行操控」两个开关与滚转/独立开火按键；性能面板快捷键、面板位置、不透明度等说明文字在 0.9.0 全部重写。
- 覆盖层状态行、通知、F9 显存行等底层实现改动较大（性能面板快捷键与 F11 提示冲突逻辑、显存目标/预算后缀、DLSS 5 神经渲染多通道状态、无独立 UI 平面时的帧扭曲状态、着色器内存回收提示等）。
- **0.9.0 的 `shader-replace\` 使用 9 位图块布局，与 0.8.x 的 8 位图块不兼容**：请使用 0.9.0 完整官方包并整套替换，仅把其中的 `vodka.exe` 换成汉化版。

| 对象 | 大小 | SHA-256 |
|---|---|---|
| 官方 v0.9.0 `vodka-win64.zip`（官方原包） | 26,358,082 字节 | `c748557fd805ee45d5ee331cae6b08790b490f0882333018be9ce4759eaa437e` |
| ├ 官方 `vodka.exe`（包内原版） | 40,726,528 字节 | `815b6ab5012f08f1cb6d917ce56204da7303aa794b2c5ef74b22354ab74ecb87` |
| ├ 官方 `vodka-launcher.exe`（v0.9.0） | 20,156,928 字节 | `2cfb72cbf2817d3d155545fa08d68c6260af4ddadede7cb8d5ef556936d6ad8a` |
| 官方 `VODKA-Setup.exe`（0.9.0 安装器） | 20,056,221 字节 | `3d7f19593fa77e6aa99b9505e0b3e8366477725956cb53215dfe22273c5087ad`（与官方 SHA256SUMS 一致） |
| **汉化版 `vodka.exe`**（Release 附件） | 39,269,376 字节 | `732ec6d444db8350d4f0c89396d2402a3eb00957a6cf932130c440eda7ce40b8` |

> 汉化版由上游 v0.9.0 源码 `cargo build --release --locked -p larp --target x86_64-pc-windows-msvc` 自编译
> （`RUSTUP_TOOLCHAIN=stable` 1.100.1，`-C target-cpu=x86-64-v3`），未使用官方 PGO，所以体积比官方 exe 小约 1.4 MB；
> 功能与 0.9.0 的 `vodka.exe` 一致。

## 替换 / 回滚

1. 解压官方 `vodka-win64.zip`（0.9.0，含 0.9.0 的 `vodka-launcher.exe`、**9 位图块版 `shader-replace\`** 等）到游戏用的 VODKA 目录（从 0.8.x 升级请整套覆盖，保留原有 `settings.ini` / `bindings.ini` 与缓存即可）。
2. 把解压出的 `vodka.exe` 备份为 `vodka.exe.orig`，再用汉化版 `vodka.exe` 覆盖 `vodka.exe`。
   其它文件（launcher、shader-replace、缓存、settings.ini / bindings.ini）都不需要动。
3. 回滚：把 `vodka.exe.orig` 改回 `vodka.exe`（或用官方 zip 重新解压）。

> 官方 `vodka-launcher.exe` 自带 13 种语言（含简体中文），本汉化不涉及启动器；汉化只覆盖游戏内 F9 / F10 / 通知。

## 本次汉化做了什么（相对 v0.8.1 汉化）

共 44 个文件（含新增中文字体），+1,168 / −1,133 行；旧补丁 0.8.1 → 0.9.0 的冲突已在 0.9.0 源码上逐项重解，并按 0.9.0 新结构补译全部新文案。

### 1. 中文字体（沿用并按 0.9.0 文案重新子集化）

- `crates/larp-overlay/assets/NotoSansSC.ttf`：**Noto Sans SC Medium**（可变字体 `wght=500` 静态实例），按 0.9.0 全部源码扫描重新子集化：请求 841 字、字体覆盖 840 字（仅缺源码注释里的 emoji `🐈`，不参与渲染），226,348 字节；SIL OFL 1.1。
- `crates/larp-overlay/src/text.rs` 的 CJK 回退 / 断行 / 宽度测量逻辑随 v0.8.1 汉化合入（0.9.0 上游未改该文件）。

### 2. F10 设置菜单（画面 / 显示 / 操控 / 按键绑定 / 高级）

- `crates/larp-hle/src/settings/menu/catalog.rs`：
  - **0.9.0 新增设置项全部中文化**：`平滑帧间隔`、`纹理锐度`（清晰/柔和/关）、`16x 各向异性过滤`、`全细节反射`、`色彩滤镜`、`神经渲染通道数`、`神经渲染风格`（自然/标准/电影）、`神经渲染强度`、`神经渲染细节`、`神经渲染局部色调`、`神经渲染皮肤细节`、`神经渲染自动遮罩`、`神经渲染预设`；写法与启动器官方 zh-CN 术语对齐。
  - 重写「覆盖层」分组的说明（性能面板大小/快捷键/位置、设置菜单大小、覆盖层不透明度、性能告警不再只写 F9）；新增「飞行器」操控分组；取值表补 `sharp/soft`、`natural/standard/cinematic`、`panel_key` 键名等。
- `crates/larp-hle/src/settings/menu/controls.rs`：新增「肩键控制飞行器偏航」「无数字键盘飞行操控」标签与说明；操控页改键帮助补 3 个飞机新按键。
- `crates/larp-hle/src/modules/gameinput/mnk.rs`：`CONTROLS` 全表重译/补译 —— 新增 `AircraftRollLeft` / `AircraftRollRight` / `AircraftFire`（飞行器向左/向右滚转、独立开火），同步 0.9.0 的别名调整，并把旧版漏译的 `Horn` 改为「喇叭」；按键表两处报错（禁用键盘需重启、尚无按键分配）译为中文。
- `crates/larp-game/src/settings.rs`：全部 0.9.0 新设置的默认标签/说明（平滑帧间隔、纹理锐度、各向异性过滤、全细节反射、色彩滤镜、性能面板快捷键、8 个神经渲染子项）及 `When::Start` 生效原因中文化；修正被 0.9.0 改写的 HDR HUD 亮度 / 纹理细节 / 性能面板大小说明。
- `crates/larp-hle/src/settings/panels.rs`、`change.rs`、`input.rs`、`view.rs`、`file.rs`、`settings.rs`、`crates/larp-hle/src/population.rs`、`settings/menu/framegen.rs`：沿用 v0.8.1 汉化并合入 0.9.0 改动；性能面板快捷键被占用时提示「{} 已被性能覆盖层占用。」；重置鼠标与键盘提示中文；重启生效/环境变量标签保持中文。
- `crates/larp-gpu/src/overlay/advisor.rs`：v0.8.1 的瓶颈诊断/建议/通知全部保留；新增「性能面板快捷键占用了 F11 时不显示关闭提示」逻辑的中文键帽（F10 设置）、限帧条隐藏提示（区分按键被改与正常 F11）。

### 3. F9 性能面板 / 通知 / 显存行

- `crates/larp-overlay/src/settings/draw.rs`：显存行改为 0.9.0 新格式 `已用显存 6.4 / 7.2 GiB 上限`（或 `预算`）；`VRAM used` → `已用显存`。
- `crates/larp-overlay/src/{notice.rs,perf/*,settings/layout.rs}`：v0.8.1 汉化的 F9 完整/精简面板、图例、通知、键帽完整保留（0.9.0 上游未改这些文件，仅交互逻辑在 `larp-gpu/overlay` 内）。
- `crates/larp-gpu/src/overlay/perf.rs`：帧扭曲新增 `NoUiPlane`（无独立 UI 平面时关闭）状态，旧「流式纹理/纹理对象/…」池名保留。
- `crates/larp-gpu/src/pipeline/make.rs`：着色器内存不足提示改为 0.9.0 新格式（`正在释放着色器缓存内存，暂时保留 x/y 个线程`、`{resource}不足，保留 x/y 个线程`）。
- `crates/larp-gpu/src/framewarp.rs`：Reflex 2 帧扭曲状态全部保留，新增「已暂停：没有独立的 UI 平面（HUD 属于场景的一部分）」。

### 4. 状态行 / 失败原因补全（0.9.0 新增或改写的文案）

- `crates/larp-gpu/src/dlss/nr.rs`：DLSS 5 神经渲染状态行按 0.9.0 新格式重译：`已生效：100% 分辨率，1x，自然，自动，强度 100%。` / `正在更新：…，1x（设定 2x），…`；显存暂停改为动态帧数「显存不足已暂停，等待连续 N 帧稳定。」；新增的 give_up 原因（构建命令列表未执行、NGX 连续拒绝 N 次求值、连续 N 个列表未执行）、会话标记错误、着色器/根签名/管线/描述符堆/纹理创建失败等全部中文。
- `crates/larp-gpu/src/dlss/nr/runtime.rs`、`runtime/caller.rs`、`runtime/direct.rs`：v0.8.1 汉化时漏掉的 NR 运行库提示（签名无效、缺 DLSS 5 NR、NGX 核心不可用、驱动需 610.88+、openNR DLL 无效、直连模型导入/加载失败等）本次一并译为中文（这些会经 `failure_status` 显示在 F10 状态行）。
- `crates/larp-gpu/src/dlssfg.rs`：新增的 FSR 帧生成不支持提示 `此显卡不支持 FSR 帧生成。`。
- `crates/larp-gpu/src/sharpen.rs`：锐化 give_up 原因（描述符堆/根签名、管线、输出非 2D 纹理、不支持的格式、临时目标、NIS 根签名不可用）译为中文，状态行不再中英混排。
- `crates/larp-gpu/src/xess.rs`：缺少 `libxess.dll` 的提示改为中文。
- `crates/larp-gpu/src/{dlss.rs,dlss/nr.rs,dlssfg.rs,reflex.rs,rr.rs,streamline.rs,xefg.rs,xess.rs,framewarp.rs,cardmem.rs,host.rs,hostmem.rs,fsr.rs,ffx.rs,hdr.rs}` 与 `apps/larp/src/{run.rs,hooks.rs}`：v0.8.1 已译的状态文案在 3 路合并中逐一保留，未译的新增行均为 `tracing` 日志/内部标识，不进入界面。

### 5. 预览

`preview/` 内为本版 `larp-overlay` 实际渲染函数生成的中文样张（`cargo run --release -p larp-overlay --example preview -- ember 1.0 <目录>`，来自已汉化的 `examples/preview.rs`；本次为 0.9.0 新设置补了 2 个场景）：

| | |
|---|---|
| ![F10 画面](preview/F10-画面.png) | ![F10 显示](preview/F10-显示.png) |
| ![F10 操控](preview/F10-操控.png) | ![F10 按键绑定](preview/F10-按键绑定.png) |
| ![F10 高级](preview/F10-高级.png) | ![F10 帧生成阻塞提示](preview/F10-帧生成阻塞提示.png) |
| ![F10 平滑帧间隔与细节新选项](preview/F10-平滑帧间隔与细节新选项.png) | ![F10 神经渲染 DLSS 5](preview/F10-神经渲染DLSS5.png) |
| ![F9 完整面板](preview/F9-完整面板.png) | ![通知-显存告警](preview/通知-显存告警.png) |
| ![通知-限帧条](preview/通知-限帧条.png) | ![通知-着色器进度](preview/通知-着色器进度.png) |

> 样张脚注中的 `VODKA 0.7.8-beta.4` 与 F9 标题的 `0.7.8` 是上游示例程序里写死的 `VERSION` 常量，真实 exe 显示 `0.9.0`。

## 未汉化 / 已知事项

- 日志（tracing）与命令行（`--console` 等）输出仍为英文；仅写入日志的诊断/内存池内部名保留英文。
- `settings.ini` 的键、取值（`sharp` / `soft` / `natural` / `standard` / `cinematic` / `on` / `1x`…）与 `bindings.ini` 保持英文以兼容官方与 launcher；只有显示层译为中文。
- 官方 `vodka-launcher.exe` 界面自带简体中文，本汉化不涉及（包括 0.9.0 启动器新增的「系统 → 基准测试」页）。
- 源码内部分单元测试仍断言英文文案（如 `style_name`、`failure_status` 相关测试），未修改测试（只做 release 构建与界面样张验证）。
- 自编译版未使用官方 PGO（与 0.7.7 / 0.8.1 汉化同理）。
- 预览脚注版本号（见上）为上游示例常量，不影响真实 exe。

## 复现 / 后续维护

- 补丁：`v0.9.0/vodka-zh-0.9.0.patch`（44 个文件，+1,168 / −1,133，含 `NotoSansSC.ttf` 二进制；`git apply --binary`，已在全新解压的 v0.9.0 上验证可干净应用，且 `git apply --reverse --check` 通过）。
- 一键构建（在仓库根目录执行；需自备 `v0.9.0` 源码目录，传入目录后首次自动套补丁，之后增量编译）：

  ```bash
  VODKA_RUST_TOOLCHAIN=stable bash build.sh 0.9.0 /path/to/vodka-0.9.0
  # 已经有一份打好补丁的源码树时，直接指定目录：
  VODKA_RUST_TOOLCHAIN=stable bash build.sh 0.9.0 /path/to/vodka-zh-090
  ```

  构建脚本环境变量：`RUSTFLAGS`（默认 `-C target-cpu=x86-64-v3`）、`DXC`（默认自动找 Windows Kits 10 下最新 `dxc.exe`）、
  `VODKA_RUST_TOOLCHAIN`（本机没有锁定的 1.98.1 时用 `stable` 覆盖）、`VODKA_UPSTREAM_URL`（自备可用的源码仓库地址，需自动克隆时使用）。
- 改文案后补字：`python tools/mk_cjk_font.py .build/vodka-0.9.0 "NotoSansSC[wght].ttf"`（`NotoSansSC[wght].ttf` 取自 [google/fonts](https://github.com/google/fonts/tree/main/ofl/notosanssc)），再重新 `git diff --binary > v0.9.0/vodka-zh-0.9.0.patch`。
- 中文样张：`cargo run --release -p larp-overlay --example preview -- ember 1.0 <输出目录>`（注意 `examples/preview.rs` 的 `VERSION` 是上游常量；重新生成前先 `touch crates/larp-overlay/src/lib.rs` 或 `cargo clean -p larp-overlay`，避免复用旧的 `preview.exe` 缓存）。
