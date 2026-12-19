#!/usr/bin/env bash
# 校验 zh/manN/ 下所有中文页面：
#   1) 文件名节号 = 所在目录节号 = .TH 行节号
#   2) groff 渲染无错误
#   3) 存在 NAME 段
#   4) 系统里存在同名英文页（保证 man <cmd> 仍能显示英文）
# 忽略 groff 的三类排版提示：cannot adjust line / cannot break line / tbl preprocessor failed
set -uo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
bad=0; ok=0; warn=0; noen=0
for f in zh/man*/*; do
  [ -f "$f" ] || continue
  sec="$(basename "$(dirname "$f")" | sed 's/^man//')"
  base="$(basename "$f")"
  num="${base##*.}"
  cmd="${base%.*}"
  err=""
  # 纯 .so 软链页：只含一行 .so 指向，跳过 .TH/NAME 检查（见 TRANSLATE.md 2.5）
  if grep -qxE '\.so +man[0-9]/[^ ]+' "$f"; then ok=$((ok+1)); continue; fi
  [ "$sec" = "$num" ] || err="${err}节号不一致(dir=man${sec} 文件名=.${num}); "
  head -200 "$f" | grep -q '^.TH ' || err="${err}缺少.TH行; "
  thsec="$(head -200 "$f" | grep -m1 '^\.TH ' | sed -E 's/^\.TH[[:space:]]+("[^"]*"|[^[:space:]]+)[[:space:]]+"?([0-9]+)"?.*/\2/')"
  [ "$thsec" = "$sec" ] || err="${err}.TH节号(${thsec:-?})与目录(${sec})不一致; "
  grep -q -e '^\.SH NAME' -e '^\.SH "名称"' -e '^\.SH 名称' "$f" || err="${err}缺少NAME段; "
  # 系统里是否有同名英文页
  if ! ls /usr/share/man/man*/"${cmd}".[0-9]*.gz >/dev/null 2>&1; then
    echo "[提示] 系统无同名英文页（man ${cmd} 将不显示英文）: $f"; noen=$((noen+1))
  fi
  out="$(groff -man -Tutf8 -c "$f" 2>&1 >/dev/null)"
  if [ -n "$out" ]; then
    hard="$(echo "$out" | grep -v -e 'cannot adjust line' -e 'cannot break line' -e 'tbl preprocessor failed' -e '^$' || true)"
    if [ -n "$hard" ]; then err="${err}groff报错: ${hard}; "; else warn=$((warn+1)); fi
  fi
  if [ -n "$err" ]; then echo "[错误] $f: ${err}"; bad=$((bad+1)); else ok=$((ok+1)); fi
done
# .TH 第 3、4 字段与原文一致性（见 tools/check_th.py）
thout="$(python3 "${ROOT}/tools/check_th.py" 2>&1 | tail -1)"
echo "${thout}"

echo "通过 ${ok} 个，错误 ${bad} 个，仅排版提示 ${warn} 个，无英文对照 ${noen} 个"
[ "$bad" -eq 0 ]
