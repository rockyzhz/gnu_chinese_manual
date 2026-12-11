#!/usr/bin/env bash
# 一键安装中文 man 页（系统级）
#
# 约定：中文页统一放在 man 第 9 节（系统 man9 只有 vmxnet.9.gz，无同名冲突），因此：
#         man <命令>      → 仍是系统英文页
#         man 9 <命令>    → 本项目的中文页
#         man <命令>.9    → 同样是中文页
#
# 用法: ./install.sh [选项]
#   --category LIST  只装指定分类，逗号分隔（默认 coreutils，可用 --list 查看全部）
#   --only LIST      只装指定命令，逗号分隔（如 --only ls,grep,tar）
#   --all            装全部已翻译页面
#   --list           列出分类与各类已翻译数量后退出
#   --prefix DIR     安装前缀，默认 /usr/local/share/man
#   --dest DIR       直接指定安装目标 man 根目录
#   --system         安装到 /usr/share/man（需 root）
#   --no-zman        不安装 zman 便捷命令
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PREFIX="/usr/local/share/man"
DEST=""
WANT_ZMAN=1
SEL_ARGS=()
while [ $# -gt 0 ]; do
  case "$1" in
    --category) shift; SEL_ARGS+=(--category "${1:?--category 需要参数}");;
    --only)     shift; SEL_ARGS+=(--only "${1:?--only 需要参数}");;
    --all)      SEL_ARGS=(--all);;
    --list)     "$ROOT/tools/select.sh" --list; exit 0;;
    --prefix)   shift; PREFIX="${1:?--prefix 需要参数}";;
    --dest)     shift; DEST="${1:?--dest 需要参数}";;
    --system)   DEST="/usr/share/man";;
    --no-zman)  WANT_ZMAN=0;;
    -h|--help)  sed -n '2,22p' "$0" | sed 's/^# \{0,1\}//'; exit 0;;
    *) echo "未知参数: $1"; exit 1;;
  esac
  shift
done
[ -n "$DEST" ] || DEST="$PREFIX"
[ -d "$ROOT/zh" ] || { echo "找不到 $ROOT/zh"; exit 1; }
[ -x "$ROOT/tools/select.sh" ] || { echo "缺少 $ROOT/tools/select.sh"; exit 1; }

SECNUM=""
for d in "$ROOT"/zh/man*/; do
  [ -d "$d" ] || continue
  SECNUM="$(basename "$d")"; break
done
[ -n "$SECNUM" ] || { echo "找不到 $ROOT/zh/man* 目录"; exit 1; }
SEC="${SECNUM#man}"

# 选择器调用：无参数时默认 coreutils 类，避免空数组在 set -u 下的展开坑
sel_pages() {
  if [ "${#SEL_ARGS[@]}" -gt 0 ]; then
    "$ROOT/tools/select.sh" "${SEL_ARGS[@]}"
  else
    "$ROOT/tools/select.sh"
  fi
}

mkdir -p "$DEST/$SECNUM"
n=0
while IFS= read -r f; do
  [ -f "$f" ] || continue
  gzip -9 -c "$f" > "$DEST/$SECNUM/$(basename "$f").gz"
  n=$((n+1))
done < <(sel_pages)
if [ "$n" -eq 0 ]; then
  echo "没有选中任何页面（默认只装 coreutils 类，可用 --all 装全部，或 --list 查看分类）" >&2
  exit 1
fi
echo "已安装 $n 个中文 man 页面到 $DEST/$SECNUM"

# 便捷命令 zman <命令>  →  man 9 <命令>
if [ "$WANT_ZMAN" -eq 1 ]; then
  bindir="/usr/local/bin"
  if [ -w "$bindir" ] || [ -w "$(dirname "$bindir")" ]; then
    cat > "$bindir/zman" <<EOF
#!/usr/bin/env bash
# 查看中文 man 页：zman <命令>
exec man $SEC "\$@"
EOF
    chmod +x "$bindir/zman"
    echo "已安装便捷命令 $bindir/zman（zman find 等价于 man $SEC find）"
  else
    echo "提示: 无权写 $bindir，未安装 zman。可自行 alias zman='man $SEC'"
  fi
fi

if ! manpath 2>/dev/null | tr ':' '\n' | grep -qx "$DEST"; then
  echo "提示: $DEST 不在 MANPATH 中，请执行 export MANPATH=$DEST:\$MANPATH"
fi
if ! locale -a 2>/dev/null | grep -qi '^zh_CN'; then
  echo "提示: 系统未生成 zh_CN.UTF-8 locale，可执行 locale-gen zh_CN.UTF-8（需 root）"
fi
echo "完成。使用方式："
echo "  man <命令>      查看系统英文手册"
echo "  man $SEC <命令>    查看中文手册"
echo "  zman <命令>     查看中文手册（便捷命令）"
