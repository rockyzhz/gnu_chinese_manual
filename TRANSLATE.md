# 中文 man 页翻译规范

## 目标
把 GNU/Linux 命令的英文 man 页翻译成中文 roff 源文件，输出到 `zh/man9/<cmd>.9`。

## 子代理与模型约定
- 所有 subagent 必须显式指定 `provider="amd"`、`model="DeepSeek-V4.1-Flash"`（用户 2026-12-11 要求后续子代理全部走 amd，之前的 minimax-cn 约定作废）。
- 并发 3 个，每个代理 5~8 个命令；做完一个并校验通过再做下一个。

## 章节约定（重要）
中文页统一放 **第 9 节**，因此：
- `man <命令>` 仍显示系统英文页
- `man 9 <命令>` 显示中文页
- 译文 `.TH` 行的节号必须写 `9`，与文件名后缀一致

## 输入
英文原文在系统上：`zcat /usr/share/man/man1/<cmd>.1.gz` 或
`zcat /usr/share/man/man8/<cmd>.8.gz`（用 bash 读取，不要用 cat 直接读 gz）。

## 输出
每个命令写一个文件到 `zh/man9/<cmd>.9`，纯 UTF-8 文本 roff 源码。
若目标文件已存在，说明该命令已翻译过，**不要覆盖**，直接汇报并停止。

## 格式要求
1. 首行保留原文的版权/生成注释（如 `." DO NOT MODIFY...`）可删。
2. `.TH <NAME> "9" "<日期>" "<包与版本>" "<中文分类>"` —— 分类用中文，如"用户命令"、"系统管理命令"。
3. `.SH NAME` 内容格式：`<name> \\- <中文简短说明>`（单个反斜杠减号，如 `mkdir \\- 创建目录`）。
4. 保留原有章节结构与顺序：NAME / SYNOPSIS / DESCRIPTION / OPTIONS / EXIT STATUS / SEE ALSO / BUGS 等，
   章节标题翻译成中文并加引号，如 `.SH "退出状态"`、`.SH "相关命令"`。
5. **选项名、命令行参数、文件名、宏名、环境变量、函数名一律不翻译**，保持原样。
   例如 `-l\fR, \fB\-\-long\fR`。
6. 正文散文翻译成中文，技术术语可保留英文原词，如"文件系统"、"符号链接"、"扩展属性"。
7. 保留 roff 转义：\fB \fI \fR \\-\ 等；中文段落用 `.PP` 分段，选项说明用 `.TP`。
8. 不要输出 Markdown 代码围栏，不要任何解释性文字，直接写文件。
9. 英文原文若含 \fR 之类结尾标记请成对保留。
10. 内容要完整：不要省略英文原文中的选项、示例、环境变量、退出状态、参见部分。
    篇幅可以略作压缩（合并冗余表述），但不得漏项。

## 中文排版要点（踩坑记录）
- **中文段落必须折行**：roff 只在空格处断行，一整行中文会导致渲染溢出。
- **禁止裸单引号包裹英文**：`'word'` 会被 groff 当作宏请求，报
  `macro 'file'' not defined (possibly missing space after 'fi')`。
  改用 \\&' 形式；注意若在转义序列参数里则需写 \\(aq 而非 \\&'。
- **文件头加 `.ll 140`**：可显著减少 `cannot adjust line` / `cannot break line` 提示。
  某些含大量表格的行需要更小的宽度（如 printf 用 32），否则行会被截断或告警。
- 原文里的表格（`.TS`/`.TE`）建议改写为 `.TP` 列表，否则校验时会报
  `tbl preprocessor failed`（该提示本身不算错误）。
- 不要出现裸控制字符（如 \\fP 被误写为 0x0C），写完用
  `grep -nP '[\\x00-\\x08\\x0b\\x0c\\x0e-\\x1f]' zh/man9/<cmd>.9` 自查。

## 校验
写完后必须自检到 stderr 无错误（`cannot adjust line` / `cannot break line` 属排版提示，可忽略）：

    groff -man -Tutf8 -c zh/man9/<cmd>.9 > /dev/null

项目级全量校验：`tools/check.sh`（节号一致 + groff 无错 + NAME 段存在）。
