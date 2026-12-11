#!/usr/bin/env bash
# 用户级安装中文 man 页 —— 无需 root，任何用户都能用
#
#   目标：$HOME/.local/share/man/man9/
#   效果：man <命令> 仍是英文系统手册，man 9 <命令> 是中文
#
# 用法:
#   ./install-user.sh                  用户级安装（默认只装 coreutils 类）
#   ./install-user.sh --all            装全部已翻译页面
#   ./install-user.sh --category LIST  只装指定分类（逗号分隔，--list 查看全部）
#   ./install-user.sh --only LIST      只装指定命令（如 --only ls,grep,tar）
#   ./install-user.sh --list           列出分类与各类已翻译数量
#   ./install-user.sh --dest DIR       安装到指定 man 根目录
#   ./install-user.sh --system         系统级安装到 /usr/local/share/man（需 root）
#   ./install-user.sh --no-zman        不安装 zman 便捷命令
#
# 适配：Ubuntu 26.04 LTS（Debian/Ubuntu 系，man-db + groff）
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DEST=""
WANT_ZMAN=1
SEL_ARGS=()
while [ $# -gt 0 ]; do
  case "$1" in
    --category) shift; SEL_ARGS+=(--category "${1:?--category 需要参数}");;
    --only)     shift; SEL_ARGS+=(--only "${1:?--only 需要参数}");;
    --all)      SEL_ARGS=(--all);;
    --list)     "$ROOT/tools/select.sh" --list; exit 0;;
    --dest)     shift; DEST="${1:?--dest 需要参数}";;
    --system)   DEST="/usr/local/share/man";;
    --no-zman)  WANT_ZMAN=0;;
    -h|--help)  sed -n '2,20p' "$0" | sed 's/^# \{0,1\}//'; exit 0;;
    *) echo "未知参数: $1"; exit 1;;
  esac
  shift
done

[ -x "$ROOT/tools/select.sh" ] || { echo "错误：缺少 $ROOT/tools/select.sh" >&2; exit 1; }

# 1) 找到中文页源目录
SRC=""
for d in "$ROOT"/zh/man*/; do
  [ -d "$d" ] || continue
  SRC="${d%/}"; break
done
if [ -z "$SRC" ]; then
  echo "错误：在 $ROOT 下找不到 zh/man* 目录" >&2
  exit 1
fi
SECNUM="${SRC##*/}"          # man9
SEC="${SECNUM#man}"

# 选择器调用：无参数时默认 coreutils 类，避免空数组在 set -u 下的展开坑
sel_pages() {
  if [ "${#SEL_ARGS[@]}" -gt 0 ]; then
    "$ROOT/tools/select.sh" "${SEL_ARGS[@]}"
  else
    "$ROOT/tools/select.sh"
  fi
}           # 9

# 2) 目标目录（用户级时顺手把 manpath 与 MANPATH 配好）
if [ -z "$DEST" ]; then
  DEST="$HOME/.local/share/man"
  mkdir -p "$DEST"
  # ~/.manpath 不是 MANPATH 字符串，而是 man 的用户配置文件（等价于 man -C），
  # 格式同 manpath.config：每行一条指令。正确写法是追加一行 MANDATORY_MANPATH <目录>。
  entry="$(printf 'MANDATORY_MANPATH\t%s' "$DEST")"
  if [ -f "$HOME/.manpath" ] && grep -qxF "$entry" "$HOME/.manpath"; then
    :
  else
    printf '%s\n' "$entry" >> "$HOME/.manpath"
  fi
  # 兜底：在 shell 启动文件里导出 MANPATH（幂等）
  for rc in "$HOME/.bashrc" "$HOME/.profile"; do
    [ -f "$rc" ] || touch "$rc"
    grep -q 'gnu_chinese_manual' "$rc" || cat >> "$rc" <<EOF

# >>> gnu_chinese_manual 中文 man 页 >>>
export MANPATH="$DEST:\${MANPATH:-}"
# <<< gnu_chinese_manual <<<
EOF
  done
fi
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

# 3) zman 便捷命令
if [ "$WANT_ZMAN" -eq 1 ]; then
  bindir="$HOME/.local/bin"
  mkdir -p "$bindir"
  cat > "$bindir/zman" <<EOF
#!/usr/bin/env bash
# 查看中文 man 页：zman <命令>
exec man $SEC "\$@"
EOF
  chmod +x "$bindir/zman"
  echo "已安装便捷命令 $bindir/zman"
  case ":\$PATH:" in
    *":$bindir:"*) :;;
    *) echo "提示: $bindir 不在 PATH 中，请执行 export PATH=\$PATH:$bindir";;
  esac
fi

# 4) locale 检查（中文需 UTF-8 环境）
if ! locale charmap 2>/dev/null | grep -qi 'utf-\?8'; then
  echo "提示: 当前 locale 不是 UTF-8，中文可能显示为乱码。"
  echo "      建议: export LANG=en_US.UTF-8（C.UTF-8 亦可）；"
  echo "      需要中文 locale 可执行: sudo locale-gen zh_CN.UTF-8"
fi

# 5) 验证
echo
if out="$(MANPATH="$DEST:${MANPATH:-}" man "$SEC" ls 2>/dev/null | head -6)"; then
  echo "验证：man $SEC ls 正常输出"
  echo "$out" | sed 's/^/    /'
else
  echo "提示: 暂时无法直接调用 man $SEC ls，可先执行："
  echo "      export MANPATH=$DEST:\$MANPATH"
fi
echo
echo "用法："
echo "  man <命令>        系统英文手册"
echo "  man $SEC <命令>      中文手册"
echo "  zman <命令>       中文手册（便捷命令）"
