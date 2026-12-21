#!/usr/bin/env python3
"""校验 zh/man9/*.9 的 .TH 第 3、4 字段是否与原文一致。

底本判定：系统里同时装了 GNU 与 uutils 两套 coreutils，
同一个命令可能有两个英文页。译文译自哪一套，用正文特征判定：

  - SYNOPSIS 里出现 `\\fB\\-X\\fR|` 紧凑写法（至少一处）→ uutils 页
  - 出现 `\\fI\\,OPTION\\/` → GNU 页
  - 两套都没有 → 用 man -w 解析到的页

规范（TRANSLATE.md 格式第 1 条）：第 3 字段照抄原文日期，第 4 字段照抄
原文第 4 字段并保留转义；原文该字段为 `-*-`、`\\"` 或缺失时写空串。
"""
import glob
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def parse_th(line):
    """把 .TH 行拆成字段，正确处理引号与反斜杠转义。"""
    body = line[4:].strip()
    fields, cur, i, n = [], [], 0, len(body)
    inq = False
    started = False
    while i < n:
        ch = body[i]
        if ch == "\\" and i + 1 < n:
            cur.append(body[i:i + 2])
            started = True
            i += 2
            continue
        if ch == '"':
            inq = not inq
            started = True
            i += 1
            continue
        if ch in " \t" and not inq:
            if started:
                fields.append("".join(cur))
                cur = []
                started = False
            i += 1
            continue
        cur.append(ch)
        started = True
        i += 1
    if started:
        fields.append("".join(cur))
    return fields


def zcat(path):
    return subprocess.run(["zcat", path], capture_output=True, text=True).stdout


INVALID = ("-*-", '\\"', "", "-*- nroff -*-", '\\ \\&')


def norm(value):
    return "" if value in INVALID else value


def pick_src(cmd, body):
    g = sorted(glob.glob(f"/usr/share/man/man*/gnu{cmd}.[0-9]*.gz"))
    r = sorted(glob.glob(f"/usr/share/man/man*/rust-{cmd}.[0-9]*.gz"))
    if g and r:
        uu = len(re.findall(r"\\fB\\-[A-Za-z]\\fR\|", body))
        gn = body.count("\\fI\\,OPTION\\/")
        if uu >= 1 and gn == 0:
            return r[0]
        if gn >= 1:
            return g[0]
    if g:
        return g[0]
    out = subprocess.run(["man", "-w", cmd], capture_output=True, text=True).stdout.strip()
    return out or None


def main():
    verbose = "-v" in sys.argv
    bad = checked = 0
    for f in sorted(glob.glob(os.path.join(ROOT, "zh", "man9", "*.9"))):
        cmd = os.path.basename(f)[:-2]
        body = open(f, encoding="utf-8").read()
        if body.strip().startswith(".so "):  # 纯 .so 软链页，无 .TH
            continue
        src = pick_src(cmd, body)
        if not src or not os.path.exists(src):
            continue
        m = re.search(r"^\.TH\s.*$", zcat(src), re.M)
        if not m:
            continue
        sf = parse_th(m.group(0))
        # 原文首字段含空格（如 `.TH LVM FULLREPORT 8 ...`）会被拆成两词，合并回首字段
        if len(sf) > 1 and not re.match(r"^\d", sf[1]):
            sf = [" ".join(sf[:2])] + sf[2:]
        tl = next((l for l in body.split("\n")[:200] if l.startswith(".TH")), None)
        if tl is None:
            continue
        tf = parse_th(tl)
        sd = norm(sf[2] if len(sf) > 2 else "")
        ss = norm(sf[3] if len(sf) > 3 else "")
        td = tf[2] if len(tf) > 2 else ""
        ts = tf[3] if len(tf) > 3 else ""
        checked += 1
        if sd != td or ss != ts:
            bad += 1
            if verbose:
                print(f"{cmd}: 日期 应[{sd}] 实[{td}]  来源 应[{ss}] 实[{ts}]")
    print(f".TH 校验 {checked} 篇，不符 {bad} 篇")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
