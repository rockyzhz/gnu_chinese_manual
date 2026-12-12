#!/usr/bin/env python3
"""按实际文件更新 README 的统计段。

数据源：tools/categories.tsv（全量命令 + 分类）、zh/man9/*.9（已译命令）。
脚本只替换 README 里 `<!-- stats:begin -->` 与 `<!-- stats:end -->` 之间的内容，
其余部分不动。合并译文后跑一次即可，不用手工改数字。

用法：
  python3 tools/update_readme.py          只打印，不写文件
  python3 tools/update_readme.py --apply  写回 README.md
"""
import os
import re
import subprocess
import sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
README = os.path.join(ROOT, "README.md")
CATS = os.path.join(ROOT, "tools", "categories.tsv")

_CMD_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._+-]*$")

BEGIN = "<!-- stats:begin -->"
END = "<!-- stats:end -->"

# 展示多少个分类的缺口
TOP_N = 5
# 每个分类展示多少个缺失命令
SAMPLE = 10


def load_categories():
    """返回 (按分类聚合的 {slug: (中文名, [命令...])}, 全部命令集合)。"""
    groups = defaultdict(lambda: [[], None])
    all_cmds = set()
    with open(CATS, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line or line.startswith("#"):
                continue
            parts = line.split("\t")
            if len(parts) < 3:
                continue
            cmd, slug, name = parts[0], parts[1], parts[2]
            # 表里有一行残留的 markdown 链接碎片（命令名为 `[`），跳过
            if not _CMD_RE.match(cmd):
                continue
            groups[slug][1] = name
            groups[slug][0].append(cmd)
            all_cmds.add(cmd)
    return groups, all_cmds


def translated():
    """只数版本库里的译文。

    不能用 os.listdir：工作区里可能有别人认领但还没合并的未跟踪文件，
    会把 README 的数字算大。
    """
    out = subprocess.run(["git", "ls-tree", "--name-only", "HEAD", "zh/man9/"],
                         cwd=ROOT, capture_output=True, text=True)
    if out.returncode == 0 and out.stdout.strip():
        return {os.path.basename(f)[:-2] for f in out.stdout.split()
                if f.endswith(".9")}
    d = os.path.join(ROOT, "zh", "man9")
    return {f[:-2] for f in os.listdir(d) if f.endswith(".9")}


def build():
    groups, all_cmds = load_categories()
    done = translated()
    done_here = all_cmds & done

    rows = []
    for slug, (cmds, name) in groups.items():
        total = len(cmds)
        ok = sum(1 for c in cmds if c in done)
        rows.append((total - ok, total, ok, name or slug, cmds, done))

    total_all = len(all_cmds)
    ok_all = len(done_here)
    left_all = total_all - ok_all

    # 缺口最大的几类
    rows.sort(reverse=True)
    out = []
    out.append(f"**{ok_all} 个命令**的中文手册，全部在 `zh/man9/` 下。")
    out.append("")
    out.append(
        f"清单共 {total_all} 个命令，已译 {ok_all}，"
        f"还剩 {left_all}（{ok_all * 100 // max(1, total_all)}% 完成）。"
    )
    out.append("")
    out.append(
        "日常最常敲的那批基本齐了：文件和目录操作、文本处理、进程查看、用户管理、"
        "网络排查、压缩解压、磁盘挂载、终端复用，都能看到中文。"
    )
    out.append("")
    out.append("按分类看，缺口最大的是这几类（完整清单见下文「参与翻译」）：")
    out.append("")
    for miss, total, ok, name, cmds, done in rows[:TOP_N]:
        if miss == 0:
            continue
        lack = [c for c in cmds if c not in done][:SAMPLE]
        sample = " ".join(f"`{c}`" for c in lack)
        out.append(f"- **{name}**（{total} 条里还缺 {miss}）：{sample} 等")
    return "\n".join(out)


def sync_numbers(text, ok_all, left_all, core_ok):
    """README 里另有两处随计数变化的数字，一并刷新。"""
    text = re.sub(r"默认只装最常用的 coreutils 类（\d+ 个）",
                  f"默认只装最常用的 coreutils 类（{core_ok} 个）", text)
    text = re.sub(r"装全部（\d+ 个）", f"装全部（{ok_all} 个）", text)
    text = re.sub(r"还有 \d+ 个命令没翻", f"还有 {left_all} 个命令没翻", text)
    return text


def coreutils_done(done):
    """coreutils 类里已译的条数，供 README 安装示例使用。"""
    groups, _ = load_categories()
    cmds = groups.get("coreutils", ([], None))[0]
    return sum(1 for c in cmds if c in done)


def main():
    block = build()
    groups, all_cmds = load_categories()
    done = translated()
    ok_all = len(all_cmds & done)
    left_all = len(all_cmds) - ok_all
    core_ok = coreutils_done(done)
    text = open(README, encoding="utf-8").read()
    if BEGIN not in text or END not in text:
        sys.exit(f"README.md 里缺少 {BEGIN} / {END} 标记，先手工加一次。")
    head, rest = text.split(BEGIN, 1)
    _, tail = rest.split(END, 1)
    new = f"{head}{BEGIN}\n\n{block}\n\n{END}{tail}"
    new = sync_numbers(new, ok_all, left_all, core_ok)

    if "--apply" in sys.argv:
        open(README, "w", encoding="utf-8").write(new)
        print("README 统计段已更新")
    else:
        print(new[new.index(BEGIN):new.index(END) + len(END)])
    return 0


if __name__ == "__main__":
    sys.exit(main())
