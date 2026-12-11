# GNU/Linux 常用命令中文 man 手册

把常用的 GNU/Linux 系统、网络运维命令的英文 man 页翻译成中文 roff 源，
并提供一键安装脚本。适配 **Ubuntu 26.04 LTS**（Debian/Ubuntu 系，man-db + groff）。

## 一句话安装

```bash
curl -fsSL https://raw.githubusercontent.com/rockyzhz/gnu_chinese_manual/main/install-remote.sh | bash
```

无需 root，装到当前用户目录，装完立即可用：

```bash
man ls        # 系统英文手册（保持原样）
man 9 ls      # 中文手册
zman ls       # 中文手册（便捷命令）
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

目前有 210 个命令的中文手册，还有 82 个常用命令没做。**

说白了：日常最常敲的那批命令基本齐了——文件和目录操作、文本处理、进程查看、用户管理、
网络排查、压缩解压、磁盘挂载、终端复用，都能 `man 9 <命令>` 看到中文。

**还没做的，主要是这几类：**

- **装软件用的**：`apt-get` `dnf` `yum` `zypper` `pacman` `rpm` `snap` `flatpak`
  （它们分属不同发行版，不装对应系统就看不了英文原页，翻译时靠的是网上文档）
- **磁盘高级操作**：`fsck` `mkfs` `xfs_repair` `btrfs` `smartctl` `nvme` `hdparm`
  （这类出事就是丢数据，所以想翻得慢一点、准一点）
- **LVM 那套**：`lvcreate` `lvextend` `lvs` `pvs` `vgs` `dmsetup` `cryptsetup`
- **调试和性能**：`strace` `ltrace` `gdb` `perf` `bpftrace` `iostat` `dstat`
- **防火墙和网络配置**：`iptables` `ufw` `firewall-cmd` `nmcli` `tcpdump` `ifconfig` `route`
- **系统电源**：`swapon` `swapoff` `sysctl` `telinit` `runlevel`
- **编辑器和分页**：`vim` `vi` `nano` `emacs` `less` `more` `jq` `tree`

**这些活怎么认领？** 看 [WORKLIST.md](WORKLIST.md)。想出一份力的人（或 agent）在清单里
挑一个没被认领的命令，把状态改成「已认领」并**立刻推送**，然后翻译、自检、推送、开 MR。
这样几个 agent 并行干活不会撞车。

认领的进度、谁在做什么，都记在那份清单里；本小节只讲「整体到哪一步了」。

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

## 已翻译命令列表（210 个）

| 分类 | 命令 |
| --- | --- |
| 文件与目录 | `basename` `chgrp` `chmod` `chown` `cp` `dirname` `find` `install` `link` `ln` `ls` `mkdir` `mkfifo` `mknod` `mktemp` `mv` `pwd` `readlink` `realpath` `rm` `rmdir` `stat` `sync` `touch` `truncate` `unlink` |
| 文本处理与查找 | `awk` `cat` `cksum` `clear` `cmp` `comm` `csplit` `cut` `diff` `echo` `expand` `factor` `file` `fmt` `fold` `grep` `head` `join` `nl` `od` `paste` `pr` `printf` `ptx` `sed` `shred` `shuf` `sort` `split` `sum` `tac` `tail` `tee` `test` `tr` `tsort` `unexpand` `uniq` `wc` `xargs` |
| 校验与编码 | `base32` `base64` `basenc` `md5sum` `sha1sum` `sha224sum` `sha256sum` `sha384sum` `sha512sum` |
| 进程与系统信息 | `arch` `date` `dd` `dircolors` `dmesg` `env` `expr` `false` `free` `groups` `hostid` `hostnamectl` `id` `iotop` `kill` `localectl` `loginctl` `lscpu` `lsmem` `lsmod` `lsof` `lspci` `lsusb` `nice` `nohup` `nproc` `numfmt` `pgrep` `pidstat` `pkill` `printenv` `ps` `seq` `sleep` `stty` `timeout` `true` `tty` `uname` `uptime` `users` `vmstat` `w` `watch` `which` `who` `whoami` `yes` |
| 用户与权限 | `chfn` `chroot` `chsh` `getent` `groupadd` `groupdel` `logname` `passwd` `su` `sudo` `useradd` `userdel` `usermod` |
| 服务与计划任务 | `crontab` `journalctl` `logger` `service` `systemctl` |
| 网络 | `arp` `curl` `delv` `dig` `host` `ip` `mtr` `nc` `netcat` `netstat` `networkctl` `nmap` `nslookup` `nsupdate` `ping` `resolvconf` `resolvectl` `rsync` `scp` `ss` `ssh` `telnet` `tracepath` `traceroute` `wget` |
| 安全与过滤 | `chattr` `chcon` `nft` `runcon` |
| 磁盘与文件系统 | `blkid` `debugfs` `df` `dmidecode` `du` `e2fsck` `fdisk` `fsck.ext2` `fsck.ext3` `fsck.ext4` `gdisk` `lsblk` `mdadm` `mke2fs` `mkfs` `mksquashfs` `mount` `parted` `sfdisk` `sgdisk` `tune2fs` |
| LVM 与卷管理 | `lvm` `pvcreate` `vgchange` `vgcreate` |
| 压缩归档 | `bzip2` `gzip` `tar` `unzip` `xz` `zip` |
| 终端复用 | `screen` `tmux` |
| 软件包管理 | `apt` `dpkg` |
| 时间与主机名 | `hostname` `timedatectl` |

## 目录结构

    zh/man9/          中文译文 roff 源（统一第 9 节，文件名 <命令>.9）
    tools/build.sh    编译成 build/<命令>.9.gz
    tools/check.sh    校验节号一致 / groff 无错 / NAME 段存在
    install-remote.sh 远程一键安装入口（curl | bash）
    install-user.sh   用户级安装（无需 root）
    install.sh        系统级安装（/usr/local/share/man，需 root）
    TRANSLATE.md      翻译规范
    WORKLIST.md       待翻译命令认领清单（面向 agent）

## 其它安装方式

```bash
git clone --depth 1 https://github.com/rockyzhz/gnu_chinese_manual.git
cd gnu_chinese_manual
./install-user.sh              # 用户级，装到 ~/.local/share/man
./install.sh                   # 系统级，装到 /usr/local/share/man（需 root）
./install.sh --system          # 装到 /usr/share/man（需 root）
```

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
