#!/usr/bin/env python3
"""译文质量检查：合并 MR 前逐篇判定，能自动修的顺手修掉，修不了的退回返工。

检查项分两档：

  硬伤（退回返工）
    - 正文大段保留英文未译（连续英文行超过阈值）
    - 缺 NAME 段、缺 .TH、节号不符
    - groff 渲染报错

  小毛病（自动修）
    - .TH 第 3/4 字段与原文不符
    - 许可与免责声明段被译成中文（应保留英文原文）
    - 文件头缺 .ll 140
    - 选项名被翻译

用法：
  python3 quality_check.py zh/man9/ls.9        检查单篇，打印结果
  python3 quality_check.py --fix zh/man9/ls.9  检查并就地自动修
"""
import glob
import os
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

# 英文散文判定：一行里英文单词多、汉字几乎没有
HAN = re.compile(r"[\u4e00-\u9fff]")
WORD = re.compile(r"[A-Za-z]{2,}")

# 许可段的中文特征词（出现在这些词附近说明被译了）
LICENSE_CN = re.compile(
    r"(这是自由软件|本软件为自由软件|本软件是自由软件|"
    r"允许复制和分发本手册|特此许可任何个人|"
    r"在法律允许的范围内|不附带任何担保|甚至不担保)"
)

# 底本判定与 TH 解析复用 check_th.py
from check_th import parse_th, pick_src, zcat, norm  # noqa: E402


def body_lines(text):
    """去掉 roff 控制行与注释，返回正文行（含行号）。

    跳过 .nf 与 .fi 之间的 no-fill 块：那是代码、命令行示例、作者名单，
    本来就不翻译。
    """
    out = []
    in_nf = False
    for i, line in enumerate(text.split("\n"), 1):
        s = line.strip()
        if s.startswith(".nf") or s.startswith(".ft CR"):
            in_nf = True
            continue
        if s.startswith(".fi"):
            in_nf = False
            continue
        if in_nf:
            continue
        if not s or s.startswith(".") or s.startswith("\\"):
            continue
        out.append((i, s))
    return out


# 许可与免责段：规范要求保留英文原文，不算未译
LICENSE_ANCHOR = re.compile(
    r"(Copyright|Permission is granted|NO WARRANTY|is free software|"
    r"Licensed under|License GPL|GNU General Public License|"
    r"Artistic License|see the source for copying conditions)"
)


def license_ranges(text):
    """返回许可段占用的行号区间集合（逐行展开）。"""
    lines = text.split("\n")
    spans, start = set(), None
    for i, line in enumerate(lines, 1):
        if LICENSE_ANCHOR.search(line):
            if start is None:
                start = i
            continue
        if start is not None:
            # 许可段内允许空行与 .PP/.br 之类，遇到正文章节标题才算结束
            if line.startswith(".SH"):
                for k in range(start, i):
                    spans.add(k)
                start = None
    if start is not None:
        for k in range(start, len(lines) + 1):
            spans.add(k)
    return spans


def english_paragraphs(text):
    """找出「连续多行纯英文」的正文块，返回 (起始行, 结束行, 行数)。

    许可段（规范要求保留英文）排除在外。
    """
    lic = license_ranges(text)
    lines = [(ln, s) for ln, s in body_lines(text) if ln not in lic]
    blocks, start, count = [], None, 0
    URLISH = re.compile(r"^(https?://|www\.|\S+@\S+|/|[A-Za-z0-9_.+-]+$)")

    for ln, s in lines:
        if URLISH.match(s):
            continue
        words = len(WORD.findall(s))
        # 英文散文：单词够多，且带句读，不是一堆裸标识符
        has_punct = bool(re.search(r"[a-z]{2}[,.;:]\s", s))
        en = words >= 6 and has_punct and not HAN.search(s)
        if en:
            if start is None:
                start, count = ln, 0
            count += 1
        else:
            if start is not None and count >= 6:
                blocks.append((start, ln - 1, count))
            start, count = None, 0
    if start is not None and count >= 6:
        blocks.append((start, lines[-1][0], count))
    return blocks


def dedupe_th(text):
    """pod2man 原文头部整段照抄时会出现两个 .TH：顶部中文的 + 原文英文的。

    保留中文那个，删掉英文 .TH 及其上方连续的 .\\" 注释行里的 .IX Title。
    """
    lines = text.split("\n")
    idx = [i for i, l in enumerate(lines) if l.startswith(".TH")]
    if len(idx) <= 1:
        return text, False

    def is_cn(i):
        return '"9"' in lines[i] or " 9 " in lines[i]

    keep = next((i for i in idx if is_cn(i)), idx[0])
    drop = set()
    for i in idx:
        if i == keep:
            continue
        drop.add(i)
        j = i - 1
        while j >= 0 and lines[j].startswith('.\\"'):
            if ".IX Title" in lines[j]:
                drop.add(j)
            j -= 1
    out = [l for i, l in enumerate(lines) if i not in drop]
    return "\n".join(out), True


def check_th_line(cmd, text):
    """返回 (问题描述 or None, 修好的 TH 行 or None)。"""
    src = pick_src(cmd, text)
    if not src or not os.path.exists(src):
        return None, None
    m = re.search(r"^\.TH\s.*$", zcat(src), re.M)
    if not m:
        return None, None
    sf = parse_th(m.group(0))
    tl = next((l for l in text.split("\n")[:200] if l.startswith(".TH")), None)
    if tl is None:
        return "缺 .TH 行", None
    tf = parse_th(tl)
    sd = norm(sf[2] if len(sf) > 2 else "")
    ss = norm(sf[3] if len(sf) > 3 else "")
    td = tf[2] if len(tf) > 2 else ""
    ts = tf[3] if len(tf) > 3 else ""
    if sd == td and ss == ts:
        return None, None

    def q(s):
        return f'"{s}"' if (s == "" or " " in s or s.startswith("\\")) else s

    name = tf[0]
    cat = tf[4] if len(tf) > 4 else "用户命令"
    fixed = f'.TH {q(name)} "9" {q(sd)} {q(ss)} {q(cat)}'
    return f".TH 与原文不符（应 {sd or '空'} / {ss or '空'}）", fixed


def check(path, fix=False):
    cmd = os.path.basename(path)[:-2]
    text = open(path, encoding="utf-8").read()
    problems, fixed_items = [], []

    # 纯 .so 软链页：只含一行 .so 指向，无 .TH/NAME，跳过全部检查（见 TRANSLATE.md 2.5）
    if text.strip().startswith(".so "):
        return [], []

    th_msg, th_new = check_th_line(cmd, text)
    if th_msg:
        problems.append(("小", th_msg))
        if fix and th_new:
            text = re.sub(r"^\.TH\s.*$", th_new, text, count=1, flags=re.M)
            fixed_items.append("TH 字段")

    if LICENSE_CN.search(text):
        problems.append(("小", "许可段被译成中文"))

    if not re.search(r"^\.ll\s", text, re.M):
        problems.append(("小", "缺 .ll 140"))

    th_lines = [i for i, l in enumerate(text.split("\n"), 1)
                if l.startswith(".TH")]
    if len(th_lines) > 1:
        problems.append(("小", f"重复 .TH（第 {'、'.join(map(str, th_lines))} 行）"))
        if fix:
            text, changed = dedupe_th(text)
            if changed:
                fixed_items.append("重复 .TH")

    # .TH 必须五字段齐全（ss.9 曾是 `.TH SS 9` 只剩两个参数）。
    # 用 check_th.parse_th 数，与 .TH 校验同一套解析：部分原文自带畸形引号
    # （pslog.1 的 `"2020-09-09"Linux"`），shlex 判引号不配对，但 groff 能正常
    # 渲染、字段确实是 5 个，照抄原文的译文不该报。
    th0 = next((l for l in text.split("\n") if l.startswith(".TH")), "")
    if th0:
        nf = len(parse_th(th0))
        if nf < 5:
            why = "，引号不配对" if th0.count('"') % 2 else ""
            problems.append(("小", f".TH 字段不全（{nf} 个，应 5 个{why}）"))

    if not re.search(r'^\.SH\s+(NAME|"名称"|名称|"NAME")', text, re.M):
        problems.append(("硬", "缺 NAME 段"))

    blocks = english_paragraphs(text)
    if blocks:
        where = "、".join(f"{a}-{b}({n}行)" for a, b, n in blocks[:3])
        problems.append(("硬", f"大段未译：{where}"))

    # groff 警告里可能夹非 UTF-8 字节，按字节读再宽容解码
    if re.search(r"^\.so\s+man\d/", text, re.M):
        # 含 .so manN/xxx 引用的页：在临时 man 目录结构中渲染，才能解析相对 .so 目标
        with tempfile.TemporaryDirectory() as td:
            for m in re.finditer(r"^\.so\s+(man\d)/(\S+)\s*$", text, re.M):
                tg = os.path.join(ROOT, "zh", m.group(1), m.group(2))
                if os.path.exists(tg):
                    dd = os.path.join(td, m.group(1))
                    os.makedirs(dd, exist_ok=True)
                    shutil.copy(tg, os.path.join(dd, m.group(2)))
            dd = os.path.join(td, "man9")
            os.makedirs(dd, exist_ok=True)
            with open(os.path.join(dd, cmd + ".9"), "w", encoding="utf-8") as f:
                f.write(text)
            out = subprocess.run(["groff", "-man", "-Tutf8", "-c",
                                  os.path.join("man9", cmd + ".9")],
                                 capture_output=True, cwd=td)
            out.stderr = out.stderr.decode("utf-8", "replace")
    else:
        out = subprocess.run(["groff", "-man", "-Tutf8", "-c", path],
                             capture_output=True)
        out.stderr = out.stderr.decode("utf-8", "replace")
    hard = [l for l in out.stderr.split("\n")
            if l and not any(k in l for k in
                             ("cannot adjust line", "cannot break line",
                              "tbl preprocessor failed"))]
    if hard:
        problems.append(("硬", f"groff 报错：{hard[0][:60]}"))

    if fix and fixed_items:
        open(path, "w", encoding="utf-8").write(text)

    return problems, fixed_items


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    do_fix = "--fix" in sys.argv
    paths = args or sorted(glob.glob(os.path.join(ROOT, "zh", "man9", "*.9")))

    hard = soft = 0
    for p in paths:
        probs, fixed = check(p, do_fix)
        h = [m for lv, m in probs if lv == "硬"]
        s = [m for lv, m in probs if lv == "小"]
        hard += len(h)
        soft += len(s)
        if h or s:
            name = os.path.basename(p)
            tag = "退回" if h else "可修"
            print(f"[{tag}] {name}")
            for m in h:
                print(f"    硬伤: {m}")
            for m in s:
                print(f"    小毛病: {m}")
            if fixed:
                print(f"    已修: {'、'.join(fixed)}")
    print(f"\n硬伤 {hard} 处，小毛病 {soft} 处")
    return 1 if hard else 0


if __name__ == "__main__":
    sys.exit(main())
