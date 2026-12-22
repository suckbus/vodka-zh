#!/usr/bin/env bash
# 从官方源码 + 本仓库补丁重建 VODKA 覆盖层汉化版 vodka.exe（Windows x64）
#
# 用法：
#   bash build.sh 0.9.0 [源码目录]
#   bash build.sh 0.8.1 [源码目录]
#   bash build.sh 0.7.7 [源码目录]
#
# 源码目录默认 .build/vodka-<版本>（已被 .gitignore 忽略）：
#   不存在则自动 git clone 对应 tag，并 git apply --binary 补丁；
#   已存在且是打过补丁的源码树，则直接增量编译（保留 target/，约 5–7 分钟）。
#
# 环境变量（均可选）：
#   VODKA_MIRROR         克隆 GitHub 时使用的前缀，如 https://gh-proxy.com/ （默认直连，直连失败自动改用 gh-proxy）
#   VODKA_RUST_TOOLCHAIN 覆盖 rust-toolchain.toml 锁定的版本，如 stable
#   RUSTFLAGS            默认 "-C target-cpu=x86-64-v3"，可覆盖为 "-C target-cpu=native" 等
#   DXC                  dxc.exe 路径；未设置时自动在 Windows Kits\10\bin 下查找
#
# 依赖：Git、Rust（rustup）、VS 2022 Build Tools（C++ x64）、Windows SDK（含 dxc.exe）。
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"
VER="${1:-}"
if [ "$VER" != "0.9.0" ] && [ "$VER" != "0.8.1" ] && [ "$VER" != "0.7.7" ]; then
  echo "用法：bash build.sh <0.9.0|0.8.1|0.7.7> [源码目录]" >&2
  exit 2
fi

PATCH="$ROOT/v$VER/vodka-zh-$VER.patch"
[ -f "$PATCH" ] || { echo "缺少补丁：$PATCH" >&2; exit 1; }

REPO="${2:-$ROOT/.build/vodka-$VER}"
UPSTREAM="https://github.com/skuza-oss/vodka.git"
TAG="v$VER"

if [ ! -f "$REPO/Cargo.toml" ]; then
  echo "==> 克隆 VODKA $TAG 到 $REPO"
  rm -rf "$REPO"
  mkdir -p "$(dirname "$REPO")"
  if [ -n "${VODKA_MIRROR:-}" ]; then
    git clone --depth 1 --branch "$TAG" "${VODKA_MIRROR%/}/$UPSTREAM" "$REPO"
  else
    git clone --depth 1 --branch "$TAG" "$UPSTREAM" "$REPO" || {
      echo "==> 直连 GitHub 失败，改用 gh-proxy 镜像重试" >&2
      rm -rf "$REPO"
      git clone --depth 1 --branch "$TAG" "https://gh-proxy.com/$UPSTREAM" "$REPO"
    }
  fi
fi

REPO="$(cd "$REPO" && pwd)"
cd "$REPO"
if git apply --reverse --check "$PATCH" >/dev/null 2>&1; then
  echo "==> 补丁已应用，跳过"
else
  echo "==> 应用补丁 $(basename "$PATCH")"
  git apply --binary --whitespace=nowarn "$PATCH"
fi

# 仓库 rust-toolchain.toml 锁定的版本若本机没有，可用 VODKA_RUST_TOOLCHAIN=stable 覆盖
if [ -n "${VODKA_RUST_TOOLCHAIN:-}" ]; then
  export RUSTUP_TOOLCHAIN="$VODKA_RUST_TOOLCHAIN"
fi
export RUSTFLAGS="${RUSTFLAGS:--C target-cpu=x86-64-v3}"
export VODKA_BUILD_ID="zh-$VER-$(date +%Y%m%d%H%M%S)"

# 自动定位 dxc.exe（取版本号最大的 Windows Kits 10）
if [ -z "${DXC:-}" ]; then
  for cand in "/c/Program Files (x86)/Windows Kits/10/bin"/10.*/x64/dxc.exe \
              "/c/Program Files/Windows Kits/10/bin"/10.*/x64/dxc.exe; do
    [ -f "$cand" ] && DXC="$cand"
  done
  if [ -z "${DXC:-}" ]; then
    echo "警告：未找到 dxc.exe，请设置 DXC=<路径>；若构建报缺少 dxc 再补装 Windows SDK。" >&2
  fi
fi
[ -n "${DXC:-}" ] && export DXC

echo "==> cargo build --release --locked -p larp --target x86_64-pc-windows-msvc"
echo "    DXC=$DXC  RUSTUP_TOOLCHAIN=${RUSTUP_TOOLCHAIN:-（仓库锁定）}  RUSTFLAGS=$RUSTFLAGS"
cargo build --release --locked -p larp --target x86_64-pc-windows-msvc

OUT="$REPO/target/x86_64-pc-windows-msvc/release/vodka.exe"
echo "==> 产物：$OUT"
ls -l "$OUT"
sha256sum "$OUT" 2>/dev/null || true
echo
echo "部署：把 $OUT 复制为 VODKA 目录下的 vodka.exe（先备份官方 vodka.exe 为 vodka.exe.orig）。"
