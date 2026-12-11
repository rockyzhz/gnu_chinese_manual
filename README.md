# GNU/Linux 常用命令中文 man 手册

把常用的 GNU/Linux 系统、网络运维命令的英文 man 页翻译成中文 roff 源，
并提供一键安装脚本。适配 **Ubuntu 26.04 LTS**（Debian/Ubuntu 系，man-db + groff）。

## 一句话安装

```bash
curl -fsSL https://raw.githubusercontent.com/rockyzhz/gnu_chinese_manual/main/install-remote.sh | bash
```

无需 root，装到当前用户目录，默认装**全部已翻译页面**，装完立即可用：

```bash
man ls        # 系统英文手册（保持原样）
man 9 ls      # 中文手册
zman ls       # 中文手册（便捷命令）
```

只想装一部分（省磁盘、也想先看看质量）时，把参数接在后面：

```bash
curl -fsSL https://raw.githubusercontent.com/rockyzhz/gnu_chinese_manual/main/install-remote.sh \
  | bash -s -- --list                    # 看有哪些分类
curl -fsSL https://raw.githubusercontent.com/rockyzhz/gnu_chinese_manual/main/install-remote.sh \
  | bash -s -- --category network,disk   # 只装网络和磁盘两类
```

### 环境说明

在 **Ubuntu 26.04 LTS**（含官方 Docker 镜像 `ubuntu:26.04`）实测通过：

- **最小化镜像**：Ubuntu 官方 docker 镜像和部分云镜像用 `dpkg-divert` 把真正的 `man`
  换成了 "This system has been minimized…" 提示脚本。安装脚本会自动装 `man-db` 并把
  真 `man` 恢复到位，无需手工处理；若自动恢复失败，执行 `sudo unminimize` 后重跑即可。
- **没有 curl**：先 `sudo apt-get install -y curl`，再执行上面的命令。
- **中文显示**：容器里默认 locale 可能不是 UTF-8，脚本会提示；`export LANG=C.UTF-8` 即可
  正常显示中文，想要完整中文 locale 可执行 `sudo locale-gen zh_CN.UTF-8`。

## 翻译进度

目前已有 **214 个命令**的中文手册，全部落在 `zh/man9/`，`tools/check.sh` 校验 0 错误。

说白了：日常最常敲的那批命令基本齐了——文件和目录操作、文本处理、进程查看、用户管理、
网络排查、压缩解压、磁盘挂载、终端复用，都能 `man 9 <命令>` 看到中文。

**还差什么？** 按安装来源分，剩下的活约 2000 条，但绝大多数是冷门角落（eBPF 工具组、
SCSI 设备工具、容器 CLI 的子命令、systemd 的几十个 `.service` 手册页）。真正日常还缺的，就这么几块：

- **包管理**：`apt` `dpkg` 有了，`apt-get` `apt-cache` `dpkg-query` `snap` 还没做；
  而 `dnf` `yum` `rpm` `zypper` `pacman` 在 Debian 系里没有英文原页，得靠官方文档翻。
- **性能与调试**：`strace` `perf` `sar` `iostat` `mpstat` `tcpdump` `ethtool` `tc` 还没做。
  （`lsof` `pidstat` `iotop` `vmstat` `free` `ps` 都已译）
- **防火墙**：`nft` `iptables` `ufw` 有了，`ip6tables` `arptables` `ebtables` 还空着。
- **磁盘高级操作**：`btrfs` `xfs_repair` `xfs_db` `smartctl` `nvme` `hdparm` `cryptsetup`
  —— 这类出事就是丢数据，翻得慢一点、准一点更好。（`fdisk` `parted` `mkfs` `fsck.ext*` 已译）
- **编辑器与分页**：`less` `vim` `nano` `jq` `tree` 还没翻。

## 剩余工作量与认领

剩多少、怎么认领，都写在 [WORKLIST.md](WORKLIST.md) 里。那份清单按**安装来源（deb 包）**
归类，类内按**使用热度**排序，每一类都有自己的子清单（`worklist/` 目录），可以只认领一类，
也可以只认领一个包里的几条。

认领规则一句话：**先在子清单里把状态改成「已认领」并立刻推到 `claims` 分支**，再去翻译；
干完把状态改成「已完成」再推一次。这样多个 agent 并行干活不会撞车、不会重复翻。

本小节只讲「整体到哪一步了」，谁在做什么、哪条被谁拿走了，都看 WORKLIST。

---

## 章节约定

中文页统一放在 **man 第 9 节**（系统 man9 只有 `vmxnet.9.gz`，与本项目无任何同名冲突）：

| 命令 | 结果 |
| --- | --- |
| `man ls` | 系统英文页（原样不变） |
| `man 9 ls` | 本项目的中文页 |
| `man ls.9` | 本项目的中文页 |
| `zman ls` | 本项目的中文页（便捷命令） |

这样既不覆盖系统英文手册，也不会让 `man <命令>` 的默认行为被中文页抢走。

## 已翻译命令列表（214 个）

| 分类 | 命令 |
| --- | --- |
| 文件与目录 | `basename` `chgrp` `chmod` `chown` `cp` `dirname` `find` `install` `link` `ln` `ls` `mkdir` `mkfifo` `mknod` `mktemp` `mv` `pwd` `readlink` `realpath` `rm` `rmdir` `stat` `sync` `touch` `truncate` `unlink` |
| 文本处理与查找 | `awk` `cat` `cksum` `clear` `cmp` `comm` `csplit` `cut` `diff` `echo` `expand` `factor` `file` `fmt` `fold` `grep` `head` `join` `nl` `od` `paste` `pathchk` `pr` `printf` `ptx` `sed` `shred` `shuf` `sort` `split` `sum` `tac` `tail` `tee` `test` `tr` `tsort` `unexpand` `uniq` `wc` `xargs` |
| 校验与编码 | `base32` `base64` `basenc` `md5sum` `sha1sum` `sha224sum` `sha256sum` `sha384sum` `sha512sum` |
| 进程与系统信息 | `arch` `date` `dd` `dircolors` `dmesg` `env` `expr` `false` `free` `groups` `hostid` `hostnamectl` `id` `iotop` `kill` `localectl` `loginctl` `lscpu` `lsmem` `lsmod` `lsof` `lspci` `lsusb` `nice` `nohup` `nproc` `numfmt` `pgrep` `pidstat` `pkill` `printenv` `ps` `seq` `sleep` `stdbuf` `stty` `sysctl` `timeout` `true` `tty` `uname` `uptime` `users` `vmstat` `w` `watch` `which` `who` `whoami` `yes` |
| 用户与权限 | `chfn` `chroot` `chsh` `getent` `groupadd` `groupdel` `logname` `passwd` `su` `sudo` `useradd` `userdel` `usermod` |
| 服务与计划任务 | `crontab` `journalctl` `logger` `service` `systemctl` |
| 网络 | `arp` `curl` `delv` `dig` `host` `hostname` `ifconfig` `ip` `mtr` `nc` `netcat` `netstat` `networkctl` `nmap` `nslookup` `nsupdate` `ping` `resolvconf` `resolvectl` `route` `rsync` `scp` `ss` `ssh` `telnet` `tracepath` `traceroute` `wget` |
| 安全与过滤 | `chattr` `chcon` `iptables` `nft` `runcon` `ufw` |
| 磁盘与文件系统 | `blkid` `debugfs` `df` `dmidecode` `du` `e2fsck` `fdisk` `fsck.ext2` `fsck.ext3` `fsck.ext4` `gdisk` `lsblk` `mdadm` `mke2fs` `mkfs` `mksquashfs` `mount` `parted` `sfdisk` `sgdisk` `tune2fs` |
| LVM 与卷管理 | `lvm` `pvcreate` `vgchange` `vgcreate` |
| 压缩归档 | `bzip2` `gzip` `tar` `unzip` `xz` `zip` |
| 终端复用 | `screen` `tmux` |
| 软件包管理 | `apt` `dpkg` |
| 时间与主机名 | `hostname` `timedatectl` |

## 目录结构

    zh/man9/           中文译文 roff 源（统一第 9 节，文件名 <命令>.9）
    tools/select.sh    按分类 / 单命令挑页面（--list --category --only --all）
    tools/categories.tsv  命令 → 分类映射（由 gen_categories.py 生成）
    tools/gen_categories.py  从本机 dpkg 数据库重新生成分类与 worklist/
    tools/build.sh     编译成 build/<命令>.9.gz
    tools/check.sh     校验节号一致 / groff 无错 / NAME 段存在
    worklist/          20 份分类子清单（每条命令的认领状态）
    install-remote.sh  远程一键安装入口（curl | bash）
    install-user.sh    用户级安装（无需 root）
    install.sh         系统级安装（/usr/local/share/man，需 root）
    TRANSLATE.md       翻译规范
    WORKLIST.md        待翻译命令认领总表（面向 agent）

## 其它安装方式

```bash
git clone --depth 1 https://github.com/rockyzhz/gnu_chinese_manual.git
cd gnu_chinese_manual

./install-user.sh --list                     # 列出分类（中文类别名 + 该类已翻译数量）
./install-user.sh                            # 用户级安装，默认只装 coreutils 类（111 个，最常用）
./install-user.sh --all                      # 用户级安装全部（214 个）
./install-user.sh --category network,disk    # 按分类装
./install-user.sh --only ls,grep,tar         # 按命令装

./install.sh                                 # 系统级，装到 /usr/local/share/man（需 root，默认 coreutils 类）
./install.sh --all --system                  # 装全部到 /usr/share/man（需 root）
```

**本地安装默认只装 coreutils 类**是有意的：`ls` `cp` `mv` `chmod` `ps` `df` 这批每天都会敲的命令
占全部译文的一半价值，装完立刻就够用；剩下的按分类或按命令再补，不会一次性塞满磁盘。
（远程一句话安装是例外，它默认装全部——多数人跑一次就不想再管了。）

`--category` 与 `--only` 可与其他参数自由组合；分类清单由 `tools/categories.tsv` 提供，
由 `tools/gen_categories.py` 从本机 dpkg 数据库生成，命令归属以**可执行文件所属的包**为准。

用户级安装会：

1. 把中文页 gzip 后放进 `~/.local/share/man/man9/`；
2. 写入 `~/.manpath`（追加一行 `MANDATORY_MANPATH <目录>`，man-db 会自动把它加入 MANPATH）；
3. 在 `~/.bashrc` / `~/.profile` 追加幂等的 `export MANPATH=...`；
4. 安装 `~/.local/bin/zman` 便捷命令。

## 备注

- 中文显示需要 UTF-8 locale：`export LANG=en_US.UTF-8` 或 `C.UTF-8`；
  想要中文 locale 可 `sudo locale-gen zh_CN.UTF-8`。
- 英文原页保留在 `/usr/share/man` 下，本项目不动系统文件。
- 翻译规范见 [TRANSLATE.md](TRANSLATE.md)。