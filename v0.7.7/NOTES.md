# VODKA v0.7.7 覆盖层汉化说明（F9 / F10）— 第一批 + 第二批

适用版本：VODKA **v0.7.7**（上游 tag `v0.7.7`，commit `6a4f304`，2026-12-16 的 main）。
> v0.8.x 起覆盖层重写为独立 crate `larp-overlay`，请改用 [`../v0.8.1/NOTES.md`](../v0.8.1/NOTES.md)。

| 文件 | 大小 | SHA-256 |
|---|---|---|
| 官方 `vodka.exe`（0.7.7 `vodka-win64.zip` 内） | 36,607,488 字节 | `185f9c0a669d08fd0c0a15d0c1cee5bc3661d1eeae5aaadb870fb01c43a14185` |
| **汉化版 `vodka.exe`**（Release 附件，第一批 + 第二批） | 34,551,808 字节 | `fedf3c82833814938e853b73e1393fe4cdfd1db0670212321381586f9760abce` |

## 替换与回滚

1. 先把原版 `vodka.exe` 改名备份为 `vodka.exe.orig`（或另存）。
2. 把汉化版 `vodka.exe` 复制到游戏用的 VODKA 目录，与 `vodka-launcher.exe`、`shader-replace\` 同级。
3. 只替换 `vodka.exe`，不需要动 `shader-replace\`、缓存或 `settings.ini`。
4. 回滚：把 `vodka.exe.orig` 改回 `vodka.exe` 即可；或用上表官方 SHA-256 核对。
5. 官方更新/校验和会覆盖或不再匹配此文件；这是自编译版本，`LARP_*` 环境变量、命令行、配置文件完全兼容原版。

## 已汉化

### 第一批（框架 + F9/F10 主界面）

- **F10 设置菜单**：标题、四个分页标签（画面 / HDR 与特效 / 未验证 / 操控）、分页副标题、全部 45 个设置项的名称、当前值（开/关/自动/质量/性能/降 1 级…）、生效时机列（立即 / 立即·重置 / 下次启动 / 环境变量 / 改键）、两行说明、底部生效说明与状态行、限帧行、底部操作提示、改键/保存提示。
- **操控页**：全部鼠标键盘项、按键绑定表 39 项的标签与说明、改键提示与默认值说明。
- **F9 性能面板**：渲染、1% / 0.1% 低帧、最长帧、限制器、最忙线程、内存、显存（已用/目标）、DXGI 预算、共享显存、管线、后台构建、帧扭曲（Reflex 2）、输入延迟、14 个显存池名称。
- **限帧与性能告警**：显存已满、内存不足、共享显存不足、正在准备管线、帧率上限、GPU / CPU 瓶颈建议（summary / F9 短句 / tip）、顶部 3 行告警（含“F11 关闭提示 | F10 → HDR 与特效 → 性能告警 可禁用”）。
- **启动着色器进度条**：正在检查着色器缓存、编译着色器、构建管线、从缓存加载、Windows 提交内存不足 / 可用内存不足等。
- **中文字形**：`overlay/font.rs` 内嵌 16×16 宋体点阵子集（`cjk16.bin`，711 字，25 KB）；全角字符占 2 列、西文保持原 5×9 点阵，行宽、列对齐、换行、截断都按显示列宽计算。

### 第二批（F10 底部状态行，约 100+ 条）

- **超分**：`dlss::status`（由 DLSS / FSR（含版本）/ XeSS 输出、不可用原因、等待帧重置、下次启动生效、Series S 原生模式回退质量档）、`fsr::prepare` / `ffx::prepare` / `xess::prepare` / `dlss::prepare` 的错误原因（缺 NGX 核心、NGX 初始化被拒、需要更新驱动、缺 D3D12 设备、缺 FidelityFX 加载器、未设置 LARP_FSR_PATH、XeSS 无法创建上下文及结果名等）。
- **DLSS 神经渲染**：`dlss::nr::status`（已生效 N% 分辨率、待切换、等待深度/运动矢量、显存不足暂停 300 帧、openNR 冲突、需先开超分、失败原因 + “重启后重试”）。
- **光线重建**：`rr::status`（不可用原因、驱动拒绝回退超分、已关闭/已生效计数）。
- **超分锐化**：`sharpen::status`（RCAS/CAS 作用于 DLSS 画面、线性 HDR / SDR、失败原因、FSR 自带 RCAS、游戏自带超分不锐化）。
- **帧生成**：`dlssfg::status`（DLSS 已配置 Nx / 近期平均 / 请求与上限、FSR 每帧生成张数与版本、Intel XeSS 帧生成及非 Intel 显卡上限提示、Streamline 未初始化与 `slIsFeatureSupported` 各返回码建议、缺相机钩子、AMD 运行库缺失等）。
- **Reflex 2 帧扭曲**：`framewarp::status`（缺 nvngx_latewarp.dll、NGX 特性 15 失败、与帧生成/FSR/XeSS/拉伸冲突的暂停原因、校准鼠标中、就绪、实时 NGX 指标）。
- **Reflex**：`reflex::status`（XeSS 帧生成占用 XeLL 期间暂停、将在下一帧交给驱动、驱动拒绝、缺 nvapi64.dll / 非 NVIDIA 显卡等）。
- **HDR10 / 窗口模式 / 纹理细节 / 人群与交通密度**：`hdr::status`、`display_mode_status`、`texture_drop_status`、`crowd_status` / `traffic_status`，以及操控页 `文件：<路径>`。
- **启动期未启用原因**：`dlss::not_used` 的 4 条（无可用钩子、缺少导入函数、DLSS/FSR/XeSS 都不可用、超分钩子未挂上）。

## 预览

![F10 菜单](preview/F10菜单-渲染预览.png)

![F9 性能面板](preview/F9性能面板-渲染预览.png)

## 未汉化

- 日志（tracing）与命令行输出（仍是英文；`not_used` 的原因串已中文化，会同时出现在日志里）。
- 游戏内覆盖层以外的启动器界面（本身已有中文）。
- “未验证”分页目前没有选项（原版即为空）。
- 极深层的技术错误详情（如 NGX 返回码、驱动原始状态）保留原始数值/英文标识，但主句与建议均为中文。

## 已知注意事项

- 显示层文本已改中文，但 `settings.ini` / `bindings.ini` 的键名与值保持英文（选项值的翻译只发生在显示层），与官方配置文件、启动器 100% 兼容。
- 源码内部分单元测试断言英文界面文案，汉化后这些断言会失败；本版只做 `cargo build --release`，未改测试。`preview_zh_panels`（`#[ignore]`）是字体/排版预览测试，可通过 `ZH_PREVIEW_DIR=<目录> cargo test -p larp-gpu --lib preview_zh_panels -- --ignored` 重新生成 PPM 预览。
- 自编译版**未使用官方 PGO 配置**（PGO profile 未随仓库分发），功能一致。
- 状态行超出 74 列时沿用原版的尾部截断（`...` 保留尾部）；带 Intel 上限说明的 XeSS 帧生成长句与原版英文一样会被截断。
- 字形为 16 px 宋体点阵，面板放大到 2× 是整像素放大，保持清晰；75%–200% 面板缩放下均按 grid 列宽布局。

## 复现 / 后续维护

- 补丁：`v0.7.7/vodka-zh-0.7.7.patch`（31 个文件，884 增 / 577 删，含 `cjk16.bin` 二进制；`git apply --binary`）。
- 一键构建（在仓库根目录执行；需自备 `v0.7.7` 源码目录，传入目录后首次自动套补丁，之后增量编译）：

  ```bash
  VODKA_RUST_TOOLCHAIN=stable bash build.sh 0.7.7 /path/to/vodka-0.7.7
  # 已经有一份打好补丁的源码树时，直接指定目录：
  VODKA_RUST_TOOLCHAIN=stable bash build.sh 0.7.7 /path/to/vodka-zh
  ```

  仓库 `rust-toolchain.toml` 锁定 Rust 1.98.1；本机工具链更新时用 `VODKA_RUST_TOOLCHAIN=stable` 覆盖。
- 字库工具：`tools/gen_cjk_font.py <源码目录> [simsun.ttc]`（扫描 `crates/*/src` 与 `apps/larp/src` 中全部非 ASCII 字符，用系统宋体 16 px 生成 `cjk16.bin`）。后续新增中文文案后重跑一次即可补字。
