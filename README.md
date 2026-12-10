# GNU/Linux 常用命令中文 man 手册

把常用的 GNU/Linux 系统、网络运维命令的英文 man 页翻译成中文 roff 源，
并提供一键安装脚本。

## 章节约定（重要）

中文页统一放在 **man 第 9 节**（系统 man9 只有 `vmxnet.9.gz`，与本项目无任何同名冲突）：

| 命令 | 结果 |
| --- | --- |
| `man ls` | 系统英文页（原样不变） |
| `man 9 ls` | 本项目的中文页 |
| `man ls.9` | 本项目的中文页 |
| `zman ls` | 本项目的中文页（安装脚本提供的便捷命令） |

这样既不覆盖系统英文手册，也不会让 `man <命令>` 的默认行为被中文页抢走。

## 目录结构

    zh/man9/      中文译文 roff 源（统一第 9 节，文件名 <命令>.9）
    tools/        构建与校验脚本
    build/        编译产物（<命令>.9.gz）
    install.sh    一键安装脚本
    TRANSLATE.md  翻译规范

## 安装

    ./install.sh                # 安装到 /usr/local/share/man（推荐，不覆盖系统文件）
    ./install.sh --dest DIR     # 安装到指定目录
    ./install.sh --system       # 安装到 /usr/share/man（需 root）
    ./install.sh --no-zman      # 不安装 zman 便捷命令

安装后若提示不在 MANPATH 中，执行：

    export MANPATH=/usr/local/share/man:\$MANPATH

并确保有中文 locale：`locale-gen zh_CN.UTF-8`。

## 构建与校验

    tools/build.sh     # 编译成 build/<命令>.9.gz
    tools/check.sh     # 校验节号一致、groff 渲染无错、NAME 段存在
    tools/regroup.sh   # 若译文的 .TH 节号需要重新归一到某节号（SEC=9 默认）

## 当前进度

已完成 71 个常用命令的中文页，覆盖：文件与目录、文本处理、查找、进程与性能、
用户与权限、服务与日志、网络、磁盘文件系统、计划任务与远程终端等常用运维命令。

待补：awk、find、gzip、xargs、curl、wget、ssh、rsync、fdisk、userdel、groupdel、
journalctl、ping、dig、file、timeout、nice、nohup、uptime、who、groups、users 等。

## 说明

- 英文原页保留在 `/usr/share/man` 下，本项目不动系统文件。
- 译文为 roff 源文件（未压缩、可直接编辑），安装时 gzip 后放入 `man9/`。
- 翻译规范见 `TRANSLATE.md`：选项名与参数不译、保留 .TP/.PP 结构、
  章节标题用中文加引号、禁止用裸单引号包裹英文（需写成 \\&'）。
