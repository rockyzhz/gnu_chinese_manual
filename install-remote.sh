#!/usr/bin/env bash
# 远程一键安装（无需下载仓库，先拉取最新源码再用户级安装）
#
# 一句话用法（公开仓库，Ubuntu 26.04 / Debian 系）：
#
#   curl -fsSL https://raw.githubusercontent.com/rockyzhz/gnu_chinese_manual/main/install-remote.sh | bash
#
# 装完后：
#   man <命令>      系统英文手册
#   man 9 <命令>    中文手册
#   zman <命令>     中文手册（便捷命令）
#
# 可选环境变量：
#   REPO=用户名/仓库   BRANCH=main   安装到别处：DEST=...
set -euo pipefail

REPO="${REPO:-rockyzhz/gnu_chinese_manual}"
BRANCH="${BRANCH:-main}"

# 依赖检查（Ubuntu 26.04）
# 注意：Ubuntu 最小化镜像里的 /usr/bin/man 可能只是提示卸载内容的占位脚本，
# 因此不能只用 command -v man 判断，要确认 man --version 真的能报出 man-db 版本。
need_apt=0
command -v curl >/dev/null 2>&1 || need_apt=1
if ! man --version 2>/dev/null | grep -qi 'version'; then need_apt=1; fi
if [ "$need_apt" -eq 1 ]; then
  echo "缺少 curl 或 man，正在尝试安装依赖…"
  if command -v apt-get >/dev/null 2>&1; then
    # root 用户（如容器、服务器）通常没有 sudo，直接执行
    SUDO=""; [ "$(id -u)" -eq 0 ] || SUDO="sudo"
    $SUDO apt-get update -qq && $SUDO apt-get install -y -qq curl man-db groff-base
  else
    echo "请先安装 curl 与 man-db / groff-base" >&2
    exit 1
  fi
fi

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

URL="https://github.com/$REPO/archive/refs/heads/$BRANCH.tar.gz"
echo "下载源码：$URL"
if ! curl -fsSL "$URL" | tar -xz -C "$TMP"; then
  echo "下载失败。请确认仓库 $REPO 可公开访问，或改用：" >&2
  echo "  git clone --depth 1 https://github.com/$REPO.git && cd gnu_chinese_manual && ./install-user.sh" >&2
  exit 1
fi

DIR="$(find "$TMP" -maxdepth 1 -mindepth 1 -type d | head -1)"
[ -n "$DIR" ] || { echo "解压失败" >&2; exit 1; }

echo
exec "$DIR/install-user.sh" "$@"
