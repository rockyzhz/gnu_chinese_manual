#!/usr/bin/env bash
# 把 zh/manN/ 下按英文原节号存放的译文，统一重排到 zh/man9/：
#   - 文件名统一为 <cmd>.9
#   - .TH 行的节号统一改为 9
# 这样 man <cmd> 仍显示系统英文页，man 9 <cmd> 显示中文页。
# 幂等：已经是 man9/ 的文件不会被再次处理。
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
SEC="${SEC:-9}"
mkdir -p "zh/man${SEC}"
n=0; skip=0
for f in zh/man*/*; do
  [ -f "$f" ] || continue
  d="$(basename "$(dirname "$f")")"
  [ "$d" = "man${SEC}" ] && { skip=$((skip+1)); continue; }
  base="$(basename "$f")"
  cmd="${base%.*}"
  out="zh/man${SEC}/${cmd}.${SEC}"
  if [ -e "$out" ]; then
    echo "重复命令，已保留先译版本: ${cmd}"
    rm -f "$f"; skip=$((skip+1)); continue
  fi
  sed -E \
    -e "s/^(\.TH[[:space:]]+[^[:space:]]+[[:space:]]+)"[0-9]+"/\1"${SEC}"/" \
    -e "s/^(\.TH[[:space:]]+[^[:space:]]+[[:space:]]+)[0-9]+/\1${SEC}/" \
    "$f" > "$out"
  rm -f "$f"
  n=$((n+1))
done
for d in zh/man*; do
  [ -d "$d" ] || continue
  [ "$(basename "$d")" = "man${SEC}" ] && continue
  rmdir "$d" 2>/dev/null || true
done
echo "已重排 ${n} 个文件到 zh/man${SEC}/（跳过 ${skip} 个）"
