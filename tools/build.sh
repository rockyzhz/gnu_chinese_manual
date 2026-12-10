#!/usr/bin/env bash
# 把 zh/ 下的 roff 源编译成 build/ 下的 .gz
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
rm -rf build
mkdir -p build
ok=0; fail=0
for f in zh/man*/*; do
  [ -f "$f" ] || continue
  base="$(basename "$f")"
  if groff -man -Tutf8 -c "$f" > /dev/null 2>/tmp/groff.err; then
    if [ -s /tmp/groff.err ]; then echo "警告 $f:"; cat /tmp/groff.err; fi
    gzip -9 -c "$f" > "build/$base.gz"
    ok=$((ok+1))
  else
    echo "失败 $f"; cat /tmp/groff.err; fail=$((fail+1))
  fi
done
echo "已生成 $ok 个页面，失败 $fail 个"
