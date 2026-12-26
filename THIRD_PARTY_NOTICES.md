# Third-party notices

This project is a community Simplified Chinese localization (derivative work) of VODKA's in-game overlay, distributed under GPL-3.0-or-later (see `LICENSE`).

## VODKA

- Upstream project: VODKA (GPL-3.0-or-later)
- Patches under `v0.9.0/`, `v0.8.1/` and `v0.7.7/` apply to the corresponding upstream tags; upstream copyright belongs to skuza and VODKA contributors.

## Fonts

- **Noto Sans SC** subset (`NotoSansSC.ttf`, embedded in the v0.8.x / v0.9.x patches and binaries): SIL Open Font License 1.1, from [google/fonts](https://github.com/google/fonts/tree/main/ofl/notosanssc).
- **Archivo** (`web/fonts/` in the upstream project): SIL Open Font License 1.1, from the upstream repository.
- The v0.7.7 bitmap font (`cjk16.bin`) is generated from the system SimSun font at build time and is not distributed as a font file.

## Build tools

`build.sh` uses Git, Rust / Cargo, MSVC Build Tools and Windows SDK (`dxc.exe`); these are not distributed with this repository. Python scripts under `tools/` optionally use `fonttools` or `Pillow`, as noted in `tools/README.md`.

## 致谢 / Acknowledgements

感谢 VODKA 作者 skuza 及 VODKA 项目贡献者。Thanks to skuza and the VODKA project contributors for the upstream overlay and source.
