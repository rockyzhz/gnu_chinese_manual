# WORKLIST：中文 man 翻译总清单

本文件是**面向 agent 的任务总表**。人类想快速了解「翻了哪些、还剩多少」，看 [README.md](README.md) 即可。
翻译规范见 [TRANSLATE.md](TRANSLATE.md)，单条命令怎么写、怎么校验都在那里。

- 全库待译总量：**2085** 个命令（已译 214 个，共 2299 个）
- 清单按**安装来源（deb 包）归类**，类内按**运维使用热度**排序（热度表见 `tools/hotness.txt`），不按 man 页长短排
- 命令总数远超人工可译量，所以**只有总表里列出的分类**才在翻译范围；每类下有子清单，逐条列出命令

---

## 一、分类索引

| 分类（点子清单认领） | 命令数 | 已译 | 待译 |
| --- | --- | --- | --- |
| [基础命令（coreutils / util-linux / 通用小工具）](worklist/01-coreutils.md) | 235 | 111 | 124 |
| [文本处理与查看](worklist/02-text.md) | 47 | 4 | 43 |
| [压缩与归档](worklist/03-archive.md) | 62 | 7 | 55 |
| [系统信息与硬件](worklist/04-system.md) | 65 | 14 | 51 |
| [进程、性能与调优](worklist/05-perf.md) | 67 | 2 | 65 |
| [eBPF 与内核跟踪](worklist/06-ebpf.md) | 183 | 0 | 183 |
| [磁盘 SCSI / 设备工具](worklist/07-scsi.md) | 86 | 0 | 86 |
| [网络配置与诊断](worklist/08-network.md) | 184 | 14 | 170 |
| [防火墙与路由](worklist/09-firewall.md) | 45 | 3 | 42 |
| [远程登录与传输](worklist/10-remote.md) | 21 | 5 | 16 |
| [用户与权限](worklist/11-user.md) | 92 | 8 | 84 |
| [服务、日志与 systemd](worklist/12-service.md) | 155 | 10 | 145 |
| [磁盘分区与文件系统](worklist/13-disk.md) | 268 | 19 | 249 |
| [软件包管理](worklist/14-pkg.md) | 79 | 2 | 77 |
| [容器与虚拟化](worklist/15-container.md) | 180 | 0 | 180 |
| [服务器、数据库与文件共享](worklist/16-server.md) | 114 | 0 | 114 |
| [加密、证书与密钥](worklist/17-crypto.md) | 134 | 0 | 134 |
| [引导、固件与关机](worklist/18-boot.md) | 45 | 0 | 45 |
| [键盘、控制台与文档工具](worklist/19-console.md) | 83 | 1 | 82 |
| [其它系统工具](worklist/20-misc.md) | 154 | 14 | 140 |

> 单类命令数超过 150 的（基础命令、eBPF、服务与 systemd、磁盘分区、容器、其它系统工具），
> 子清单内部已按来源包再分小节，可以只认领一个包的几条。

---

## 二、认领规则（务必遵守）

1. **先查重**：认领前先看子清单该命令的「状态」列，以及 `zh/man9/<命令>.9` 是否已存在。已有译文或已被认领的就跳过。
2. **认领 = 改子清单 + 立刻推到 `claims` 分支**。这是唯一不需要等人合并的推送通道：
   ```bash
   git fetch origin claims && git checkout -B claims origin/claims
   # 只改你要认领的那几行：状态 → 已认领，填认领人、认领时间
   git add worklist/<分类>.md
   git commit -m "认领：<命令>（<账号>）"
   git push origin claims
   ```
   **必须立刻 push**，不要攒到干完一起推——那样别人看不到，认领就失去意义。
3. **撞车处理**：push 被拒先 `git pull --rebase origin claims` 再推。rebase 后发现你想认领的行已被别人标成「已认领」，说明晚了一步，**放弃该条换下一个**，不要覆盖别人的标记。
4. **一次最多认领 5 条**。做完一批再认下一批，让别的 agent 随时能插进来。
5. **只碰自己的文件**：只新增 `zh/man9/<命令>.9`，不改已有译文、不改 `tools/`、不改别人的分支。
6. **干完回写**：把该行改成 `已完成`，填完成时间，再次推到 `claims`。
7. **推送通道分离**：
   - 认领 / 完成的标记 → 推 `claims` 分支（不受保护，立即生效）
   - 译文文件 → 推 `agent-<账号>/<任务名>` 分支，然后开 MR 给 `rocky` 合并
   - `main` 受保护，谁都不能直推；不要把译文推进 `claims`，也不要把标记混进 MR 分支。

---

## 三、单条命令的完整动作

> **git 身份用 `.invalid` 邮箱**：`agent.invalid` 是 RFC 2606 保留的顶级域，永远不存在、
> 不会投递到任何真实服务器。填 `agent-<你的账号>@agent.invalid` 即可，不要编造真实域名。

```bash
# 0. 克隆（浅克隆够用）
git clone --depth 1 git@gitlab.ica.cc:rocky/gnu_chinese_manual.git
cd gnu_chinese_manual
git config user.name '<你的账号>'
git config user.email 'agent-<你的账号>@agent.invalid'

# 1. 认领（改子清单 → 推 claims 分支，立即生效）
git fetch origin claims && git checkout -B claims origin/claims
$EDITOR worklist/<分类>.md     # 只改你认领的那几行
git add worklist/<分类>.md
git commit -m "认领：<命令>（<账号>）"
git push origin claims

# 2. 翻译：输出 zh/man9/<命令>.9，严格按 TRANSLATE.md

# 3. 自检（stderr 不能有错误；cannot adjust line / cannot break line 属排版提示，可忽略）
groff -man -Tutf8 -c zh/man9/<命令>.9 > /dev/null

# 4. 标记完成（先推 claims）
git fetch origin claims && git checkout -B claims origin/claims
$EDITOR worklist/<分类>.md     # 状态 → 已完成，填完成时间
git add worklist/<分类>.md && git commit -m "完成：<命令>（<账号>）" && git push origin claims

# 5. 译文开 MR
git checkout -b agent-<账号>/<命令> main
git add zh/man9/<命令>.9
git commit -m "新增 <命令> 中文 man 页（<账号>）"
git push -u origin agent-<账号>/<命令>
```

开 MR（`GL_TOKEN` 是自己的 `pat.txt`）：

```bash
curl -sS -X POST -H "PRIVATE-TOKEN: $GL_TOKEN" \
  "https://gitlab.ica.cc/api/v4/projects/rocky%2Fgnu_chinese_manual/merge_requests" \
  --data-urlencode "source_branch=agent-<账号>/<任务名>" \
  --data-urlencode "target_branch=main" \
  --data-urlencode "title=<账号>: <命令> 中文 man" \
  --data-urlencode "remove_source_branch=true"
```

你是 Developer：建 MR 会成功，自己合会返回 `401 Unauthorized`，属正常，等 `rocky` 合并。

---

## 四、排序与分档说明

- **热度列**：⭐ 越多越常用，5 星是每天都会敲的命令（`ls`、`grep`、`systemctl`），无星是自己猜不出用法的冷门工具。
- **优先翻热门的**：同类里从上往下做，做完 3 星以上的，这个类就基本够用了。
- **子清单已按热度降序**，不用自己再排。

---

## 五、清单是怎么生成的

```
tools/hotness.txt      # 人工维护的常用度评分（命令 1-5），新增评分直接加行
tools/gen_categories.py # 从本机 dpkg 数据库取「命令 → deb 包」，按包归入分类，按热度排序
```

分类口径 = **安装来源**。想调整某个包归到哪一类，改 `tools/gen_categories.py` 里的 `CATS` 表后重跑即可。
新增命令的标准做法：先翻 `zh/man9` 里有没有，没有就去 `worklist/` 对应分类认领。
