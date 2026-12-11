# 基础命令（coreutils / util-linux / 通用小工具）

所属总表：[WORKLIST.md](../WORKLIST.md)　|　本类共 **235** 个命令，已译 **111**，待译 **124**。

规则见总表。认领时把「状态」改成 已认领 并填认领人与时间，**立即推到 claims 分支**。

> 形如 `docker-ps`、`systemd-analyze` 的子命令页已折算到主命令名下，
> 「子页」列是该命令附带的手册页数量，翻译主命令时可一并参考。

## 来源包 `util-linux`（48 个待译）

| 命令 | 节 | 热度 | 子页 | 状态 | 认领人 | 时间 |
| --- | --- | --- | --- | --- | --- | --- |
| `fsck` | 8 | ⭐⭐⭐⭐ |  | 待认领 | | |
| `findmnt` | 8 | ⭐⭐⭐ |  | 待认领 | | |
| `mkswap` | 8 | ⭐⭐⭐ |  | 待认领 | | |
| `more` | 1 | ⭐⭐⭐ |  | 待认领 | | |
| `blkdiscard` | 8 | ⭐⭐ |  | 待认领 | | |
| `blockdev` | 8 | ⭐⭐ |  | 待认领 | | |
| `chrt` | 1 | ⭐⭐ |  | 待认领 | | |
| `taskset` | 1 | ⭐⭐ |  | 待认领 | | |
| `wipefs` | 8 | ⭐⭐ |  | 待认领 | | |
| `sulogin` | 8 | ⭐ |  | 待认领 | | |
| `agetty` | 8 | — |  | 待认领 | | |
| `choom` | 1 | — |  | 待认领 | | |
| `fallocate` | 1 | — |  | 待认领 | | |
| `findfs` | 8 | — |  | 待认领 | | |
| `flock` | 1 | — |  | 待认领 | | |
| `fsfreeze` | 8 | — |  | 待认领 | | |
| `fstrim` | 8 | — |  | 待认领 | | |
| `getopt` | 1 | — |  | 待认领 | | |
| `getty` | 8 | — |  | 待认领 | | |
| `hardlink` | 1 | — |  | 待认领 | | |
| `i386` | 8 | — |  | 待认领 | | |
| `ionice` | 1 | — |  | 待认领 | | |
| `ipcmk` | 1 | — |  | 待认领 | | |
| `ipcrm` | 1 | — |  | 待认领 | | |
| `ipcs` | 1 | — |  | 待认领 | | |
| `linux32` | 8 | — |  | 待认领 | | |
| `linux64` | 8 | — |  | 待认领 | | |
| `lsipc` | 1 | — |  | 待认领 | | |
| `lslocks` | 8 | — |  | 待认领 | | |
| `lsns` | 8 | — |  | 待认领 | | |
| `mcookie` | 1 | — |  | 待认领 | | |
| `mountpoint` | 1 | — |  | 待认领 | | |
| `namei` | 1 | — |  | 待认领 | | |
| `nsenter` | 1 | — |  | 待认领 | | |
| `partx` | 8 | — |  | 待认领 | | |
| `prlimit` | 1 | — |  | 待认领 | | |
| `readprofile` | 8 | — |  | 待认领 | | |
| `rtcwake` | 8 | — |  | 待认领 | | |
| `runuser` | 1 | — |  | 待认领 | | |
| `setarch` | 8 | — |  | 待认领 | | |
| `setpriv` | 1 | — |  | 待认领 | | |
| `setsid` | 1 | — |  | 待认领 | | |
| `setterm` | 1 | — |  | 待认领 | | |
| `swaplabel` | 8 | — |  | 待认领 | | |
| `uclampset` | 1 | — |  | 待认领 | | |
| `unshare` | 1 | — |  | 待认领 | | |
| `whereis` | 1 | — |  | 待认领 | | |
| `zramctl` | 8 | — |  | 待认领 | | |

## 来源包 `util-linux-extra`（33 个待译）

| 命令 | 节 | 热度 | 子页 | 状态 | 认领人 | 时间 |
| --- | --- | --- | --- | --- | --- | --- |
| `newgrp` | 1 | ⭐⭐ |  | 待认领 | | |
| `chcpu` | 8 | ⭐ |  | 待认领 | | |
| `sg` | 1 | ⭐ |  | 待认领 | | |
| `addpart` | 8 | — |  | 待认领 | | |
| `bits` | 1 | — |  | 待认领 | | |
| `blkpr` | 8 | — |  | 待认领 | | |
| `blkzone` | 8 | — |  | 待认领 | | |
| `chmem` | 8 | — |  | 待认领 | | |
| `coresched` | 1 | — |  | 待认领 | | |
| `ctrlaltdel` | 8 | — |  | 待认领 | | |
| `delpart` | 8 | — |  | 待认领 | | |
| `enosys` | 1 | — |  | 待认领 | | |
| `exch` | 1 | — |  | 待认领 | | |
| `fadvise` | 1 | — |  | 待认领 | | |
| `fincore` | 1 | — |  | 待认领 | | |
| `fsck.cramfs` | 8 | — |  | 待认领 | | |
| `fsck.minix` | 8 | — |  | 待认领 | | |
| `hwclock` | 8 | — |  | 待认领 | | |
| `isosize` | 8 | — |  | 待认领 | | |
| `ldattach` | 8 | — |  | 待认领 | | |
| `lsclocks` | 1 | — |  | 待认领 | | |
| `lsfd` | 1 | — |  | 待认领 | | |
| `lsirq` | 1 | — |  | 待认领 | | |
| `lslogins` | 1 | — |  | 待认领 | | |
| `mkfs.bfs` | 8 | — |  | 待认领 | | |
| `mkfs.cramfs` | 8 | — |  | 待认领 | | |
| `mkfs.minix` | 8 | — |  | 待认领 | | |
| `pipesz` | 1 | — |  | 待认领 | | |
| `pivot_root` | 8 | — |  | 待认领 | | |
| `resizepart` | 8 | — |  | 待认领 | | |
| `switch_root` | 8 | — |  | 待认领 | | |
| `waitpid` | 1 | — |  | 待认领 | | |
| `wdctl` | 8 | — |  | 待认领 | | |

## 来源包 `bsdextrautils`（9 个待译）

| 命令 | 节 | 热度 | 子页 | 状态 | 认领人 | 时间 |
| --- | --- | --- | --- | --- | --- | --- |
| `column` | 1 | ⭐⭐ |  | 待认领 | | |
| `hexdump` | 1 | ⭐⭐ |  | 待认领 | | |
| `col` | 1 | ⭐ |  | 待认领 | | |
| `look` | 1 | ⭐ |  | 待认领 | | |
| `ul` | 1 | ⭐ |  | 待认领 | | |
| `colcrt` | 1 | — |  | 待认领 | | |
| `colrm` | 1 | — |  | 待认领 | | |
| `hd` | 1 | — |  | 待认领 | | |
| `rev` | 1 | — |  | 待认领 | | |

## 来源包 `debianutils`（8 个待译）

| 命令 | 节 | 热度 | 子页 | 状态 | 认领人 | 时间 |
| --- | --- | --- | --- | --- | --- | --- |
| `add-shell` | 8 | — |  | 待认领 | | |
| `installkernel` | 8 | — |  | 待认领 | | |
| `ischroot` | 1 | — |  | 待认领 | | |
| `remove-shell` | 8 | — |  | 待认领 | | |
| `run-parts` | 8 | — |  | 待认领 | | |
| `savelog` | 8 | — |  | 待认领 | | |
| `tempfile` | 1 | — |  | 待认领 | | |
| `update-shells` | 8 | — |  | 待认领 | | |

## 来源包 `rust-coreutils`（7 个待译）

| 命令 | 节 | 热度 | 子页 | 状态 | 认领人 | 时间 |
| --- | --- | --- | --- | --- | --- | --- |
| `coreutils` | 1 | — |  | 待认领 | | |
| `rust-b2sum` | 1 | — |  | 待认领 | | |
| `rust-coreutils` | 1 | — |  | 待认领 | | |
| `rust-dir` | 1 | — |  | 待认领 | | |
| `rust-more` | 1 | — |  | 待认领 | | |
| `rust-pinky` | 1 | — |  | 待认领 | | |
| `rust-vdir` | 1 | — |  | 待认领 | | |

## 来源包 `bsdutils`（5 个待译）

| 命令 | 节 | 热度 | 子页 | 状态 | 认领人 | 时间 |
| --- | --- | --- | --- | --- | --- | --- |
| `renice` | 1 | ⭐⭐⭐ |  | 待认领 | | |
| `script` | 1 | ⭐⭐⭐ |  | 待认领 | | |
| `wall` | 1 | ⭐⭐ |  | 待认领 | | |
| `scriptlive` | 1 | ⭐ |  | 待认领 | | |
| `scriptreplay` | 1 | ⭐ |  | 待认领 | | |

## 来源包 `coreutils-from-uutils`（5 个待译）

| 命令 | 节 | 热度 | 子页 | 状态 | 认领人 | 时间 |
| --- | --- | --- | --- | --- | --- | --- |
| `pinky` | 1 | ⭐ |  | 待认领 | | |
| `[` | 1 | — |  | 待认领 | | |
| `dir` | 1 | — |  | 待认领 | | |
| `hashsum` | 1 | — |  | 待认领 | | |
| `vdir` | 1 | — |  | 待认领 | | |

## 来源包 `gnu-coreutils`（4 个待译）

| 命令 | 节 | 热度 | 子页 | 状态 | 认领人 | 时间 |
| --- | --- | --- | --- | --- | --- | --- |
| `gnub2sum` | 1 | — |  | 待认领 | | |
| `gnudir` | 1 | — |  | 待认领 | | |
| `gnupinky` | 1 | — |  | 待认领 | | |
| `gnuvdir` | 1 | — |  | 待认领 | | |

## 来源包 `gettext-base`（3 个待译）

| 命令 | 节 | 热度 | 子页 | 状态 | 认领人 | 时间 |
| --- | --- | --- | --- | --- | --- | --- |
| `envsubst` | 1 | — |  | 待认领 | | |
| `gettext` | 1 | — |  | 待认领 | | |
| `ngettext` | 1 | — |  | 待认领 | | |

## 来源包 `bc`（1 个待译）

| 命令 | 节 | 热度 | 子页 | 状态 | 认领人 | 时间 |
| --- | --- | --- | --- | --- | --- | --- |
| `bc` | 1 | ⭐⭐⭐ |  | 待认领 | | |

## 来源包 `xxd`（1 个待译）

| 命令 | 节 | 热度 | 子页 | 状态 | 认领人 | 时间 |
| --- | --- | --- | --- | --- | --- | --- |
| `xxd` | 1 | ⭐⭐⭐ |  | 待认领 | | |

## 已译（111）

`cat` `chmod` `chown` `cp` `cut` `date` `df` `du` `echo` `env` `find` `head` `id` `ln` `ls` `lsblk` `mkdir` `mv` `rm` `sort` `tail` `tee` `touch` `tr` `uname` `uniq` `wc` `xargs` `basename` `blkid` `dd` `dirname` `dmesg` `file` `md5sum` `mkfs` `mktemp` `nohup` `printf` `readlink` `realpath` `sha256sum` `sleep` `stat` `su` `sync` `test` `timeout` `whoami` `arch` `base64` `chgrp` `chroot` `expr` `groups` `install` `logger` `lscpu` `lsmem` `nice` `nproc` `seq` `sha1sum` `sha512sum` `split` `truncate` `who` `chcon` `cksum` `comm` `hostid` `join` `logname` `mkfifo` `mknod` `nl` `numfmt` `od` `paste` `sha224sum` `shred` `users` `base32` `basenc` `csplit` `factor` `fmt` `fold` `pr` `runcon` `sha384sum` `sum` `dircolors` `expand` `false` `link` `pathchk` `printenv` `ptx` `pwd` `rmdir` `shuf` `stdbuf` `stty` `tac` `true` `tsort` `tty` `unexpand` `unlink` `yes`
