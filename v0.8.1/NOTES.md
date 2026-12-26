# VODKA v0.8.1 覆盖层汉化说明（F9 / F10 / 通知）

适用版本：VODKA **v0.8.1**（上游 tag `v0.8.1`，commit `da4549a`）。
0.8.1 只修了启动器（mod proxy DLL 启动崩溃、Ultrawide + Auto 分辨率被压到 3440x1440），着色器/运行时零变化；
覆盖层与 **v0.8.0**（同日重写）一致，因此本汉化同样适用于 v0.8.0 / v0.8.1。

## 为什么必须重做，而不是沿用 0.7.7 补丁

v0.8.0 把游戏内覆盖层整体重写为独立 crate **`larp-overlay`**（Archivo 矢量字体 + `ab_glyph` 光栅化，
6 个内嵌 TTF，键盘/鼠标友好的新 F10 与紧凑半透明 F9、顶部通知）。0.7.7 的汉化针对旧 `overlay.rs`
的 5×9 点阵字体和旧 `settings/menu.rs` 结构，与新代码没有任何共用接口，补丁无法应用，文案也全部重写。
本版是在 0.8.1 源码上重新做的一整套汉化（字体 + 全部界面文案）。

| 对象 | 大小 | SHA-256 |
|---|---|---|
| 官方 v0.8.1 `vodka-win64.zip`（官方原包） | 24,866,132 字节 | `e12bd35aa927ef22825e6ae130b85f83de66baf06bf6e869c755f0d3662de040` |
| ├ 官方 `vodka.exe`（包内原版） | 37,704,704 字节 | `f48d913f99a127c7f398f8f8f375a77fc6ed1d9192754c05b188052cdefda0a5` |
| ├ 官方 `vodka-launcher.exe`（v0.8.1，含本版启动器修复） | 19,759,616 字节 | `e19ab28e4c6035aedc94e34177e5b3942f42fd02e014e3c7add87a5321c63d20` |
| 官方 `VODKA-Setup.exe`（0.8.1 安装器） | 18,804,322 字节 | `a5b59e1f3f02591679fad84805f5798c4045b4c84c454e01946bfff11847a2a2`（与官方 SHA256SUMS 一致） |
| **汉化版 `vodka.exe`**（Release 附件） | 36,516,352 字节 | `6f046965703a4b4c230de486efc1c76a775c085b680adab984ff0f75561f0018` |

> 汉化版由上游 v0.8.1 源码 `cargo build --release --locked -p larp` 自编译（`-C target-cpu=x86-64-v3`），
> 未使用官方 PGO，所以比官方 exe 小约 1.2 MB；功能与 0.8.1 的 `vodka.exe` 一致。

## 替换 / 回滚

1. 解压官方 `vodka-win64.zip`（0.8.1，含 0.8.1 的 `vodka-launcher.exe`、`shader-replace\` 等）到 VODKA 目录；
   **0.8.1 的启动器修复在 `vodka-launcher.exe` 里，必须保留官方 0.8.1 的 launcher。**
2. 把解压出的 `vodka.exe` 备份为 `vodka.exe.orig`，再用汉化版 `vodka.exe` 覆盖 `vodka.exe`。
   其它文件（launcher、shader-replace、缓存、settings.ini / bindings.ini）都不需要动。
3. 回滚：把 `vodka.exe.orig` 改回 `vodka.exe`（或用官方 zip 重新解压）。

## 本次汉化做了什么

### 1. 中文字体（新增）

- `crates/larp-overlay/assets/NotoSansSC.ttf`：**Noto Sans SC Medium**（可变字体 `wght=500` 静态实例，
  子集化到界面用到的 810 个字符：汉字 + 全角标点），217,332 字节；来自 Google Fonts（SIL OFL 1.1，可再分发）。
- `crates/larp-overlay/src/text.rs`：
  - Archivo 有字形（拉丁、数字、`° × … “” – ↑↓ ←→` 等）→ 仍用 Archivo 6 个字重；缺字（CJK/全角标点）→ 回退 Noto Sans SC。
  - 字形缓存键增加 `cjk` 标记；advance/kerning 按字体 `units_per_em()` 归一（两字体均为 1000）。
  - `wrap()` 允许在宽字符前断行（中文无空格也能自动换行），`fit()` / `measure()` 自动适配中文宽度。
  - 中文不使用斜体 tracking；箭头仍走原有手绘箭头路径。

### 2. 全部可见文案（41 个文件，936 增 / 986 删）

- **F10 设置菜单**（新版 5 个分页）：
  - `settings/menu/catalog.rs`：全部 **129 个设置项**的新标签与说明（0.8.0 全部重写过）、17 个分组标题与说明
    （画质 / 流畅度与响应 / 细节 / 画面效果 / 实验性 / 屏幕 / 亮度与 HDR / 视角 / 覆盖层 / 手柄 / 渲染 /
    阴影与光线追踪 / 光照与雾 / 水面与反射 / 纹理与距离 / 世界、载具与人物 / 引擎覆盖项；鼠标 / 键盘 / 驾驶 /
    步行 / 战斗 / 载具 / 飞行器 / 手机与菜单 / 小游戏 / 默认值）、分页名（画面 / 显示 / 操控 / 按键绑定 / 高级）、
    取值显示（关/开/加速/完整/原生/极高画质/质量/均衡/性能/超高性能/无边框/窗口/线性/二次曲线/自动/总是/低/中/高/超高/左上 等）。
  - `settings/menu/view.rs`、`change.rs`、`controls.rs`（操控页 12 项 + 39 项改键标签与说明）、`framegen.rs`
    （帧生成的状态/警告/上限/不可用原因全部中文）、`input.rs`（改键提示）、`panels.rs`（新增的
    **性能面板位置 / 设置菜单大小 / 覆盖层不透明度** 三项）、`file.rs`（生效时机、settings.ini 注释模板）。
  - `settings.rs`（HDR/雨修复/摇杆状态、生效原因）、`larp-game/src/settings.rs`（默认值说明文案补翻）、
    `mnk.rs`（按键表 39 项标签/说明、`(关闭)`/`(未绑定)`）。
- **F9 性能面板（0.8.1 全新 HUD）**：
  - `larp-overlay/src/perf/layout.rs`：GPU / CPU / 整机 / 最忙线程 / 内存 / 每帧拷贝 / Windows 预算 / 共享显存 /
    Reflex 帧扭曲 / 输入延迟 / 扭曲 GPU 耗时 / 管线 / 就绪 / 进行中（构建中·排队）。
  - `perf/draw.rs`：实际 FPS、帧生成、`→ 分辨率`、1% 低帧 / 0.1% 低帧 / 最长帧（1 分钟）、显存 `x / y GB`。
  - `perf/graph.rs`：实际帧时间 / 帧时间 / 1% 低帧。
  - `larp-gpu/overlay/perf.rs`：12 个显存池名（流式纹理 / 纹理对象 / 几何部件 / 光线追踪 / 内存拷贝 / 绑定暂存 /
    帧生成 / 锐化 / 光线重建 / 上传 / 回读 / 其他）与 FrameWarp 备注（就绪 / 缺少帧扭曲运行库 / NVIDIA 特性失败 /
    与帧生成同开已关闭 / 帧生成不兼容 / 扭曲被拒 / 画面拉伸时关闭 / 正在校准鼠标）。
- **顶部通知与限帧条**：
  - `larp-gpu/overlay/advisor.rs`：GPU 是瓶颈 / CPU 是瓶颈、占用 %、显存已满 / 即将耗尽、系统内存不足、共享显存、
    正在准备着色器、完成前卡顿、F10 提高帧率上限、降画质无效等建议、通知标题与详情、`F10 设置` / `F11 关闭提示`
    键帽动作、状态提示。
  - `larp-overlay/src/notice.rs`（进度条 `x / y 条管线就绪`）、`settings/layout.rs`（恢复默认）、
    `settings/draw.rs`（关闭 / 已用显存）。
  - `larp-gpu/src/pipeline/make.rs`：正在检查着色器缓存 / 正在收尾 / 正在编译缺失的着色器 / 正在准备着色器 /
    正在从缓存加载着色器 / 正在编译着色器、虚拟内存不足·可用内存不足（最多 N 个线程）。
  - `larp-gpu/src/hostmem.rs`：14 个内存池名。
- **F10 状态行（跟踪 0.7.7 第二批，按新结构重新翻译）**：
  - `dlss.rs`（DLSS/FSR/XeSS 生效中、不可用原因、等待帧重置、下次启动、Series S 质量回退、prepare 错误）、
    `dlss/nr.rs`（已生效 N% 分辨率、待切换、等待深度/运动矢量、显存暂停 300 帧、openNR 与 MFG Unlocker 冲突、
    需先开超分、失败后重试、give_up 原因）、`rr.rs`（光线重建状态与回退）、`sharpen.rs`（RCAS/CAS/NIS、
    线性 HDR/SDR、失败原因、FSR 自带 RCAS、游戏自带超分不锐化）、`hdr.rs`、`host.rs`（无边框全屏/窗口）、
    `dlssfg.rs`（DLSS/FSR/XeSS 帧生成配置、平均倍率、上限、Streamline 返回码建议、缺相机钩子等）、
    `framewarp.rs`（帧扭曲状态全部 10 条）、`reflex.rs`（下一帧交给驱动、驱动拒绝、XeLL 暂停、nvapi 缺失）、
    `cardmem.rs`（纹理分级未生效）、`xefg.rs`、`streamline.rs`、`xess.rs`（含 18 个结果码）、`fsr.rs`、`ffx.rs`、
    `larp-hle/population.rs`（人群/交通密度钩子）、`apps/larp/src/run.rs` / `hooks.rs`（启动期未启用原因）。

### 3. 预览

`preview/` 内为本版 `larp-overlay` 实际渲染函数生成的中文样张（`cargo run --release -p larp-overlay --example preview -- ember 1.0 <目录>`，
来自已汉化的 `examples/preview.rs`）。

| | |
|---|---|
| ![F10 画面](preview/F10-画面.png) | ![F10 显示](preview/F10-显示.png) |
| ![F10 操控](preview/F10-操控.png) | ![F10 按键绑定](preview/F10-按键绑定.png) |
| ![F10 高级](preview/F10-高级.png) | ![F10 帧生成阻塞提示](preview/F10-帧生成阻塞提示.png) |
| ![F9 完整面板](preview/F9-完整面板.png) | ![通知-显存告警](preview/通知-显存告警.png) |
| ![通知-限帧条](preview/通知-限帧条.png) | ![通知-着色器进度](preview/通知-着色器进度.png) |

> 样张脚注中的 `VODKA 0.7.8-beta.4` 是上游示例程序里写死的 `VERSION` 常量，真实 exe 显示 `0.8.1`。

## 未汉化 / 已知事项

- 日志（tracing）与命令行输出仍为英文；部分 `Blocked::Unsupported(advice)` 由 GPU 模块透传的底层英文建议保留原文。
- `settings.ini` 的键、取值（`default` / `off` / `on` / `dlss` / `rcas`…）与 `bindings.ini` 保持英文以兼容官方与 launcher；
  只有显示层译为中文。
- 官方 `vodka-launcher.exe` 界面本身已自带 13 种语言（含简体中文），本汉化不涉及。
- 源码内大量单元测试仍断言英文文案，未修改测试（只做 release 构建）。
- 自编译版未使用官方 PGO（与 0.7.7 汉化同理）。

## 复现 / 后续维护

- 补丁：`v0.8.1/vodka-zh-0.8.1.patch`（41 个文件，936 增 / 986 删，含 `NotoSansSC.ttf` 二进制；`git apply --binary`）。
- 一键构建（在仓库根目录执行；需自备 `v0.8.1` 源码目录，传入目录后首次自动套补丁，之后增量编译）：

  ```bash
  VODKA_RUST_TOOLCHAIN=stable bash build.sh 0.8.1 /path/to/vodka-0.8.1
  # 已经有一份打好补丁的源码树时，直接指定目录：
  VODKA_RUST_TOOLCHAIN=stable bash build.sh 0.8.1 /path/to/vodka-zh-081
  ```

  构建脚本环境变量：`RUSTFLAGS`（默认 `-C target-cpu=x86-64-v3`）、`DXC`（默认自动找 Windows Kits 10 下最新 `dxc.exe`）、
  `VODKA_UPSTREAM_URL`（自备可用的源码仓库地址，需自动克隆时使用）。
- 字库工具：`tools/mk_cjk_font.py <源码目录> <NotoSansSC[wght].ttf>`（`wght=500` 静态实例 → 扫描 `crates/*/src` + `apps/larp/src` 中的非 ASCII 字符 → 输出 `crates/larp-overlay/assets/NotoSansSC.ttf`）。新增中文文案后重跑一次即可补字。
