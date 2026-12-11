#!/usr/bin/env bash
# 中文 man 页选择器：按「分类」或「单个命令」挑出要安装的手册页。
# 由 install.sh / install-user.sh source 使用，也可单独运行做预览。
#
# 数据源：tools/categories.tsv（命令 <TAB> 分类 slug <TAB> 中文类别名）
#         生成脚本在 agent 分支（tools/gen_categories.py）；此处只管使用。
#
# 用法：
#   tools/select.sh --list                    列出全部分类及待装数量
#   tools/select.sh --list coreutils           列出某类包含的命令
#   tools/select.sh                            默认选中 coreutils 类
#   tools/select.sh --category network,disk    选中若干类
#   tools/select.sh --only ls,grep,tar         只选指定命令
#   tools/select.sh --all                      全选
# 输出：每行一个 .9 文件绝对路径（供安装脚本遍历）。
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(dirname "$HERE")"
TSV="$HERE/categories.tsv"

# 中文页源目录（zh/man9）
SRC=""
for d in "$ROOT"/zh/man*/; do
  [ -d "$d" ] || continue
  SRC="${d%/}"; break
done

declare -A CMD_CAT=()   # 命令 -> 分类
declare -A CAT_NAME=()  # 分类 -> 中文名
declare -A CAT_N=()     # 分类 -> 命令数
if [ -f "$TSV" ]; then
  while IFS=$'\t' read -r c s t; do
    [ -n "$c" ] || continue
    case "$c" in \#*) continue;; esac
    CMD_CAT["$c"]="$s"
    CAT_NAME["$s"]="$t"
    CAT_N["$s"]=$(( ${CAT_N[$s]:-0} + 1 ))
  done < "$TSV"
fi

# 已翻译的手册页命令名（去掉 .9 后缀）
pages() {
  [ -n "$SRC" ] || return 0
  local f
  for f in "$SRC"/*.9; do
    [ -f "$f" ] || continue
    f="${f##*/}"          # 去掉目录，纯 bash 展开，比 fork basename 快数十倍
    printf '%s\n' "${f%.9}"
  done
}

usage() { sed -n '2,20p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'; }

MODE="default"; CATS=""; ONLY=""
while [ $# -gt 0 ]; do
  case "$1" in
    --list)   MODE="list"; shift; [ $# -gt 0 ] && [ "${1#-}" = "$1" ] && { LIST_ONE="$1"; shift; } || true;;
    --category) shift; CATS="${1:?--category 需要参数}"; MODE="category";;
    --only)   shift; ONLY="${1:?--only 需要参数}"; MODE="only";;
    --all)    MODE="all";;
    -h|--help) usage; exit 0;;
    *) echo "未知参数: $1" >&2; exit 1;;
  esac
  [ $# -gt 0 ] && shift || true
done

case "$MODE" in
  list)
    if [ -n "${LIST_ONE:-}" ]; then
      for c in $(pages); do
        [ "${CMD_CAT[$c]:-}" = "$LIST_ONE" ] && printf '%s\n' "$c"
      done
      exit 0
    fi
    # 一次遍历统计各类已译数，避免「分类 × 页面」的重复扫描
    declare -A HAVE=()
    while IFS= read -r c; do
      HAVE["${CMD_CAT[$c]:-unknown}"]=$(( ${HAVE["${CMD_CAT[$c]:-unknown}"]:-0} + 1 ))
    done < <(pages)
    printf '%-12s %-30s %s\n' 分类 名称 已翻译
    for s in $(printf '%s\n' "${!CAT_NAME[@]}" | sort); do
      printf '%-12s %-30s %d\n' "$s" "${CAT_NAME[$s]}" "${HAVE[$s]:-0}"
    done
    exit 0;;
  all)
    while IFS= read -r c; do printf '%s\n' "$SRC/$c.9"; done < <(pages)
    exit 0;;
  only)
    # 用 IFS 拆分时必须在子 shell 里做，否则全局 IFS 被改成逗号，后面按行循环就失效
    while IFS= read -r c; do
      [ -n "$c" ] || continue
      if [ -f "$SRC/$c.9" ]; then printf '%s\n' "$SRC/$c.9"; else echo "提示: 没有 $c 的中文页" >&2; fi
    done < <(printf '%s\n' "$ONLY" | tr ',' '\n')
    exit 0;;
  category|default)
    [ -n "$CATS" ] || CATS="coreutils"
    while IFS= read -r s; do
      [ -n "$s" ] || continue
      [ -n "${CAT_NAME[$s]:-}" ] || echo "提示: 未知分类 $s（用 --list 查看）" >&2
    done < <(printf '%s\n' "$CATS" | tr ',' '\n')
    for c in $(pages); do
      cs="${CMD_CAT[$c]:-}"
      case ",$CATS," in *",$cs,"*) printf '%s\n' "$SRC/$c.9";; esac
    done; exit 0;;
esac
