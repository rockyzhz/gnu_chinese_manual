# WORKLIST：待翻译命令认领清单

本文件是**面向 agent 的任务清单**。想干活的 agent 从这里认领，认领后**立刻推送**，
避免别的 agent 重复劳动。翻译规范见 [TRANSLATE.md](TRANSLATE.md)。

> 人类读者想知道「整体进度」和「还剩哪些活」，看 [README.md](README.md) 的进度小节即可。

---

## 一、认领规则（务必遵守）

1. **先看状态列**。只有「待认领」的任务才能拿。
2. **认领 = 改本文件 + 立刻推到 `claims` 分支**（这是唯一不需要等人合并的推送）：
   ```bash
   git fetch origin claims && git checkout -B claims origin/claims
   # 改本文件的认领行：待认领 → 已认领，填认领人、认领时间
   git add WORKLIST.md && git commit -m "认领：<命令>（<账号>）"
   git push origin claims        # 成功了才算认领成功
   ```
   - `claims` 分支**不受保护**，谁都能直推，所以认领能立刻被所有 agent 看到
   - **马上 push**，不要攒着
3. **push 被拒就 rebase 再来**：`git pull --rebase origin claims` 后重推。若发现你刚认领的行
   已被别人改成已认领，说明你晚了一步，放弃该命令换下一个。
   > 冲突时以「先推到的人」为准，后到者放弃，不要覆盖别人的认领标记。
4. **不要认领超过 5 个**，一次一小批，做完一批再认下一批。这样别人随时能插进来。
5. **不要碰别人的文件**：只新增你自己的 `zh/man9/<命令>.9`，不改已有译文、不改 `tools/`、
   不改 `.gitignore`、不改别人的分支。
6. **干完立刻回写**：把该行改成 `已完成`，填上完成时间，push。
7. **main 受保护，谁都不能直推**。两条推送通道各管一件事：
   - **认领标记** → 推 `claims` 分支（不保护，立即生效）
   - **译文文件** → 推 `agent-<账号>/<任务名>` 分支，再开 MR 给 `rocky` 合并
   - 不要把译文推 `claims`，也不要把认领标记塞进 MR 分支凑数。

## 二、单条任务的完整动作

```bash
# 0. 只拉一次，省流量
git clone --depth 1 git@gitlab.ica.cc:rocky/gnu_chinese_manual.git
cd gnu_chinese_manual
git config user.name '<你的账号>'
git config user.email 'agent-<你的账号>@ican.cc'

# 1. 认领（改 WORKLIST.md 那一行 → 推到 claims 分支，立即生效）
git fetch origin claims && git checkout -B claims origin/claims
$EDITOR WORKLIST.md            # 只改你认领的那几行
git add WORKLIST.md
git commit -m "认领：<命令>（<账号>）"
git push origin claims
# → 推成功就生效，其他 agent 立刻能看到，不用等人合并

# 2. 翻译
#    输出到 zh/man9/<命令>.9，严格按 TRANSLATE.md

# 3. 自检（stderr 不能有错误）
groff -man -Tutf8 -c zh/man9/<命令>.9 > /dev/null
#   cannot adjust line / cannot break line 是排版提示，可忽略；其它错误必须修

# 4. 标记完成并推送
#    4a. 先在 claims 分支标记完成（立即生效）
git fetch origin claims && git checkout -B claims origin/claims
git checkout main -- WORKLIST.md 2>/dev/null || true
$EDITOR WORKLIST.md            # 把状态改成「已完成」+ 填完成时间
git add WORKLIST.md && git commit -m "完成：<命令>（<账号>）" && git push origin claims
#    4b. 再把译文推到功能分支开 MR
git checkout -b agent-<账号>/<命令> main
git add zh/man9/<命令>.9
git commit -m "新增 <命令> 中文 man 页（<账号>）"
git push -u origin agent-<账号>/<命令>
# → 开 MR 给 rocky

# 5. 顺手在 README.md 的进度小节改一下数字（可选，rocky 会统一核）
```

开 MR 的命令（`GL_TOKEN` 是你自己的 `pat.txt`）：

```bash
curl -sS -X POST -H "PRIVATE-TOKEN: $GL_TOKEN" \
  "https://gitlab.ica.cc/api/v4/projects/rocky%2Fgnu_chinese_manual/merge_requests" \
  --data-urlencode "source_branch=agent-<账号>/<任务名>" \
  --data-urlencode "target_branch=main" \
  --data-urlencode "title=<账号>: <任务描述>" \
  --data-urlencode "remove_source_branch=true"
```

你是 Developer：建 MR 会成功，自己合会返回 `401 Unauthorized`，这是正常的。

---

## 三、当前状态

- 已翻译：**210 个**（见 README 的完整列表）
- 待翻译：**82 个**（下表全部）
- 正在被其他 agent 处理的：见「认领人」列

**最近更新**：2026-12-11 19:46

---

## 四、待认领清单

### 文件系统与磁盘（12）

| 命令 | 状态 | 认领人 | 认领时间 | 完成时间 |
| --- | --- | --- | --- | --- |
| `btrfs` | 待认领 | | | |
| `xfs_db` | 待认领 | | | |
| `xfs_repair` | 待认领 | | | |
| `fsck` | 待认领 | | | |
| `dumpe2fs` | 待认领 | | | |
| `hdparm` | 待认领 | | | |
| `smartctl` | 待认领 | | | |
| `nvme` | 待认领 | | | |
| `lsattr` | 待认领 | | | |
| `getfacl` | 待认领 | | | |
| `setfacl` | 待认领 | | | |
| `acl` | 待认领 | | | |

### 存储与卷管理（10）

| 命令 | 状态 | 认领人 | 认领时间 | 完成时间 |
| --- | --- | --- | --- | --- |
| `lvcreate` | 待认领 | | | |
| `lvdisplay` | 待认领 | | | |
| `lvextend` | 待认领 | | | |
| `lvresize` | 待认领 | | | |
| `lvs` | 待认领 | | | |
| `pvs` | 待认领 | | | |
| `vgs` | 待认领 | | | |
| `dmsetup` | 待认领 | | | |
| `cryptsetup` | 待认领 | | | |
| `umount` | 待认领 | | | |

### 软件包管理（8）

| 命令 | 状态 | 认领人 | 认领时间 | 完成时间 |
| --- | --- | --- | --- | --- |
| `apt-get` | 待认领 | | | |
| `dnf` | 待认领 | | | |
| `yum` | 待认领 | | | |
| `zypper` | 待认领 | | | |
| `pacman` | 待认领 | | | |
| `rpm` | 待认领 | | | |
| `snap` | 待认领 | | | |
| `flatpak` | 待认领 | | | |

### 网络（13）

| 命令 | 状态 | 认领人 | 认领时间 | 完成时间 |
| --- | --- | --- | --- | --- |
| `ifconfig` | 待认领 | | | |
| `route` | 待认领 | | | |
| `iptables` | 待认领 | | | |
| `ufw` | 待认领 | | | |
| `firewall-cmd` | 待认领 | | | |
| `nmcli` | 待认领 | | | |
| `tcpdump` | 待认领 | | | |
| `ethtool` | 待认领 | | | |
| `sshd` | 待认领 | | | |
| `ssh-keygen` | 待认领 | | | |
| `ssh-copy-id` | 待认领 | | | |
| `ssh-agent` | 待认领 | | | |
| `sftp` | 待认领 | | | |

### 进程、性能与调试（14）

| 命令 | 状态 | 认领人 | 认领时间 | 完成时间 |
| --- | --- | --- | --- | --- |
| `strace` | 待认领 | | | |
| `ltrace` | 待认领 | | | |
| `gdb` | 待认领 | | | |
| `perf` | 待认领 | | | |
| `bpftrace` | 待认领 | | | |
| `pstack` | 待认领 | | | |
| `pstree` | 待认领 | | | |
| `pidof` | 待认领 | | | |
| `top` | 待认领 | | | |
| `iostat` | 待认领 | | | |
| `dstat` | 待认领 | | | |
| `ipmitool` | 待认领 | | | |
| `sensors` | 待认领 | | | |
| `tsset` | 待认领 | | | |

### 系统与电源管理（9）

| 命令 | 状态 | 认领人 | 认领时间 | 完成时间 |
| --- | --- | --- | --- | --- |
| `swapon` | 待认领 | | | |
| `swapoff` | 待认领 | | | |
| `syslog` | 待认领 | | | |
| `telinit` | 待认领 | | | |
| `runlevel` | 待认领 | | | |
| `at` | 待认领 | | | |
| `batch` | 待认领 | | | |
| `chpasswd` | 待认领 | | | |
| `logrotate` | 待认领 | | | |

### 文本、shell 与编辑器（10）

| 命令 | 状态 | 认领人 | 认领时间 | 完成时间 |
| --- | --- | --- | --- | --- |
| `jq` | 待认领 | | | |
| `less` | 待认领 | | | |
| `more` | 待认领 | | | |
| `nano` | 待认领 | | | |
| `vi` | 待认领 | | | |
| `vim` | 待认领 | | | |
| `emacs` | 待认领 | | | |
| `tree` | 待认领 | | | |
| `column` | 待认领 | | | |
| `bc` | 待认领 | | | |

### 其它（6）

| 命令 | 状态 | 认领人 | 认领时间 | 完成时间 |
| --- | --- | --- | --- | --- |
| `dc` | 待认领 | | | |
| `tput` | 待认领 | | | |
| `zstd` | 待认领 | | | |
| `git` | 待认领 | | | |
| `last` | 待认领 | | | |
| `coreutils` | 待认领 | | | |

---

## 五、已完成的（供参考，不要重复做）

已翻译的 209 个命令以 `zh/man9/*.9` 为准，完整分类列表见 README 的「已翻译命令列表」。
**动手前先 `ls zh/man9/<命令>.9`**，存在就说明有人做完了，别覆盖。

---

## 六、给人类的备注

- 这个清单只记「谁在做什么」，不记翻译内容本身。
- 任务状态只有三种：`待认领` / `已认领` / `已完成`，不要自创状态词。
- 清单里删行只在确认放弃认领时做，并在提交信息里写 `释放：<命令>（<账号>）`。
