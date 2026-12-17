# GNU/Linux 常用命令中文 man 手册

把常用的 GNU/Linux 命令英文 man 页翻译成中文，装在 `man 9` 下，一键安装即可用。

适配 **Ubuntu 26.04 LTS**（Debian/Ubuntu 系，man-db + groff）。

## 安装

```bash
curl -fsSL https://raw.githubusercontent.com/rockyzhz/gnu_chinese_manual/main/install-remote.sh | bash
```

不需要 root，装到当前用户目录，装完立即可用：

```bash
man ls        # 系统英文手册（原样不变）
man 9 ls      # 中文手册
zman ls       # 中文手册（便捷命令）
```

只想装一部分时，把参数接在后面：

```bash
# 看有哪些分类
curl -fsSL .../install-remote.sh | bash -s -- --list
# 只装网络和磁盘两类
curl -fsSL .../install-remote.sh | bash -s -- --category network,disk
```

本地克隆后也可以按分类或按命令挑着装：

```bash
./install-user.sh                          # 默认只装最常用的 coreutils 类（232 个）
./install-user.sh --all                    # 装全部（1526 个）
./install-user.sh --category network,disk  # 按分类
./install-user.sh --only ls,grep,tar       # 按命令
./install.sh --all                         # 装到 /usr/local/share/man（需 root）
```

默认只装 coreutils 类是有意的：`ls` `cp` `mv` `chmod` `ps` `df` 这批每天都会敲的命令占了
全部译文一半的价值，装完就够日常用；其余按需再补，不会一次塞满磁盘。远程一句话安装是例外，
它默认装全部。

用户级安装会做四件事：把中文页放进 `~/.local/share/man/man9/`、写入 `~/.manpath`、
在 shell 配置里追加 `MANPATH`、装一个 `zman` 便捷命令。系统级安装不动系统原有的英文页。

## 用了第 9 节的原因

系统 `man9` 里只有一个 `vmxnet.9.gz`，跟本项目没有任何重名冲突。所以中文页统一放第 9 节：

| 命令 | 看到什么 |
| --- | --- |
| `man ls` | 系统英文页，原样保留 |
| `man 9 ls` | 本项目的中文页 |
| `zman ls` | 本项目的中文页 |

这样既不覆盖系统英文手册，也不会让 `man <命令>` 的默认行为被中文页抢走。

## 现在有哪些

<!-- stats:begin -->

**1526 个命令**的中文手册，全部在 `zh/man9/` 下。

清单共 2295 个命令，已译 1526，还剩 769（66% 完成）。

日常最常敲的那批基本齐了：文件和目录操作、文本处理、进程查看、用户管理、网络排查、压缩解压、磁盘挂载、终端复用，都能看到中文。

按分类看，缺口最大的是这几类（完整清单见下文「参与翻译」）：

- **磁盘分区与文件系统**（268 条里还缺 248）：`badblocks` `btrfs` `btrfs-balance` `btrfs-check` `btrfs-convert` `btrfs-device` `btrfs-filesystem` `btrfs-find-root` `btrfs-image` `btrfs-inspect-internal` 等
- **容器与虚拟化**（180 条里还缺 180）：`docker` `docker-attach` `docker-bake` `docker-build` `docker-builder` `docker-builder-build` `docker-builder-prune` `docker-checkpoint` `docker-checkpoint-create` `docker-checkpoint-ls` 等
- **服务、日志与 systemd**（153 条里还缺 143）：`30-systemd-environment-d-generator` `aa-enabled` `aa-exec` `aa-features-abi` `aa-load` `aa-remove-unknown` `aa-status` `aa-teardown` `apparmor_parser` `apparmor_status` 等
- **其它系统工具**（154 条里还缺 136）：`ModemManager` `activate-global-python-argcomplete` `add-apt-repository` `apport-bug` `apport-cli` `apport-collect` `apport-unpack` `apt-add-repository` `apt-extracttemplates` `apt-ftparchive` 等
- **服务器、数据库与文件共享**（114 条里还缺 55）：`dbwrap_tool` `expect_autoexpect` `expect_cryptdir` `expect_decryptdir` `expect_dislocate` `expect_kibitz` `expect_multixterm` `expect_passmass` `expect_tknewsbiff` `expect_unbuffer` 等

<!-- stats:end -->

## 环境说明

在 **Ubuntu 26.04 LTS**（含官方 Docker 镜像 `ubuntu:26.04`）实测通过。

- **最小化镜像**：Ubuntu 官方 docker 镜像和部分云镜像用 `dpkg-divert` 把真正的 `man`
  换成了 "This system has been minimized…" 提示脚本。安装脚本会自动装 `man-db` 并恢复
  真 `man`；若自动恢复失败，执行 `sudo unminimize` 后重跑即可。
- **没有 curl**：先 `sudo apt-get install -y curl` 再执行。
- **中文显示**：容器里默认 locale 可能不是 UTF-8。`export LANG=C.UTF-8` 即可正常显示，
  想要完整中文 locale 可 `sudo locale-gen zh_CN.UTF-8`。

## 参与翻译

还有 769 个命令没翻。任务清单和翻译规范在 `agent` 分支：

```bash
git fetch origin agent && git checkout agent
```

清单按安装来源（deb 包）分成 20 类，挑一条没被认领的标上名字，翻完提交，再开个
pull request 就行。

## 目录结构

    zh/man9/           中文译文 roff 源（第 9 节，文件名 <命令>.9）
    tools/select.sh    按分类或单命令挑页面
    tools/categories.tsv   命令 → 分类映射
    tools/build.sh     编译成 build/<命令>.9.gz
    tools/check.sh     校验节号、groff、NAME 段
    install-remote.sh  远程一键安装入口
    install-user.sh    用户级安装（无需 root）
    install.sh         系统级安装（需 root）

## 备注

- 中文显示需要 UTF-8 locale：`export LANG=en_US.UTF-8` 或 `C.UTF-8`。
- 英文原页保留在 `/usr/share/man` 下，本项目不动系统文件。
