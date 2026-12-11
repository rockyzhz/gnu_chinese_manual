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

## 章节约定

中文页统一放在 **man 第 9 节**（系统 man9 只有 `vmxnet.9.gz`，与本项目无任何同名冲突）：

| 命令 | 结果 |
| --- | --- |
| `man ls` | 系统英文页（原样不变） |
| `man 9 ls` | 本项目的中文页 |
| `man ls.9` | 本项目的中文页 |
| `zman ls` | 本项目的中文页（便捷命令） |

这样既不覆盖系统英文手册，也不会让 `man <命令>` 的默认行为被中文页抢走。

## 已翻译命令列表（134 个）

| 分类 | 命令 |
| --- | --- |
| 文件与目录 | `ls` `cp` `mv` `rm` `ln` `mkdir` `rmdir` `mktemp` `touch` `truncate` `chmod` `chown` `install` `stat` `readlink` `realpath` `basename` `dirname` `find` |
| 文本处理与查找 | `cat` `head` `tail` `sort` `uniq` `wc` `cut` `paste` `join` `tr` `sed` `grep` `nl` `od` `split` `tee` `printf` `comm` `cmp` `diff` `xargs` `file` `awk` `cksum` `sum` `clear` |
| 进程与系统信息 | `ps` `free` `kill` `pgrep` `pkill` `vmstat` `uname` `arch` `hostid` `whoami` `id` `env` `stty` `date` `sleep` `seq` `expr` `true` `false` `dd` `nice` `nohup` `timeout` `uptime` `who` `w` `groups` `users` `base64` `watch` `lsof` `lscpu` `lsusb` `lspci` `lsmod` `lsmem` `dmesg` `hostnamectl` `localectl` `loginctl` |
| 用户与权限 | `useradd` `usermod` `userdel` `groupadd` `groupdel` `passwd` `getent` `logname` `chfn` `chsh` `chroot` `su` |
| 服务与计划任务 | `systemctl` `crontab` `journalctl` `service` |
| 网络 | `ip` `ss` `netstat` `nslookup` `host` `ping` `dig` `ssh` `scp` `curl` `wget` `rsync` `netcat` `arp` `tracepath` `mtr` `telnet` |
| 安全与过滤 | `nft` |
| 磁盘与文件系统 | `mount` `lsblk` `blkid` `df` `du` `fdisk` `sfdisk` |
| 压缩归档 | `tar` `gzip` `bzip2` `zip` `unzip` `xz` |
| 终端复用 | `screen` `tmux` |

## 目录结构

    zh/man9/          中文译文 roff 源（统一第 9 节，文件名 <命令>.9）
    tools/build.sh    编译成 build/<命令>.9.gz
    tools/check.sh    校验节号一致 / groff 无错 / NAME 段存在
    install-remote.sh 远程一键安装入口（curl | bash）
    install-user.sh   用户级安装（无需 root）
    install.sh        系统级安装（/usr/local/share/man，需 root）
    TRANSLATE.md      翻译规范
    AGENT-SETUP.md    多 agent 协作接入说明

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
