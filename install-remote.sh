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
SUDO=""; [ "$(id -u)" -eq 0 ] || SUDO="sudo"

# 真 man 的判据：man --version 首行形如 "man, version 2.13.1"
have_man() { man --version 2>/dev/null | head -1 | grep -q '^man'; }

need_apt=0
command -v curl >/dev/null 2>&1 || need_apt=1
have_man || need_apt=1
if [ "$need_apt" -eq 1 ]; then
  echo "缺少 curl 或 man，正在尝试安装依赖…"
  if command -v apt-get >/dev/null 2>&1; then
    $SUDO apt-get update -qq && $SUDO apt-get install -y -qq curl man-db groff-base
  else
    echo "请先安装 curl 与 man-db / groff-base" >&2
    exit 1
  fi
fi

# Ubuntu 最小化镜像（docker 官方镜像、云镜像）用 dpkg-divert 把真正的 man
# 换成了提示脚本 /usr/bin/man，真身留在 /usr/bin/man.REAL，需要换回来。
if [ -x /usr/bin/man.REAL ] && ! have_man; then
  echo "检测到最小化镜像的 man 占位脚本，正在恢复真正的 man…"
  if $SUDO rm -f /usr/bin/man && $SUDO dpkg-divert --local --rename --remove /usr/bin/man; then
    :
  else
    echo "自动恢复失败，请手动执行: $SUDO unminimize" >&2
  fi
fi

have_man || echo "警告: man 仍不可用，可执行 $SUDO unminimize 后再试" >&2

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
