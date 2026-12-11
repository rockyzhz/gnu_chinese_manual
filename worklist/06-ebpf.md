# eBPF 与内核跟踪

所属总表：[WORKLIST.md](../WORKLIST.md)　|　本类共 **183** 个命令，已译 **0**，待译 **183**。

规则见总表。认领时把「状态」改成 已认领 并填认领人与时间，**立即推到 claims 分支**。

> 形如 `docker-ps`、`systemd-analyze` 的子命令页已折算到主命令名下，
> 「子页」列是该命令附带的手册页数量，翻译主命令时可一并参考。

## 来源包 `bpfcc-tools`（141 个待译）

| 命令 | 节 | 热度 | 子页 | 状态 | 认领人 | 时间 |
| --- | --- | --- | --- | --- | --- | --- |
| `argdist-bpfcc` | 8 | — |  | 待认领 | | |
| `bashreadline-bpfcc` | 8 | — |  | 待认领 | | |
| `bindsnoop-bpfcc` | 8 | — |  | 待认领 | | |
| `biolatency-bpfcc` | 8 | — |  | 待认领 | | |
| `biolatpcts-bpfcc` | 8 | — |  | 待认领 | | |
| `biopattern-bpfcc` | 8 | — |  | 待认领 | | |
| `biosnoop-bpfcc` | 8 | — |  | 待认领 | | |
| `biotop-bpfcc` | 8 | — |  | 待认领 | | |
| `bitesize-bpfcc` | 8 | — |  | 待认领 | | |
| `bpflist-bpfcc` | 8 | — |  | 待认领 | | |
| `btrfsdist-bpfcc` | 8 | — |  | 待认领 | | |
| `btrfsslower-bpfcc` | 8 | — |  | 待认领 | | |
| `cachestat-bpfcc` | 8 | — |  | 待认领 | | |
| `cachetop-bpfcc` | 8 | — |  | 待认领 | | |
| `capable-bpfcc` | 8 | — |  | 待认领 | | |
| `cobjnew-bpfcc` | 8 | — |  | 待认领 | | |
| `compactsnoop-bpfcc` | 8 | — |  | 待认领 | | |
| `cpudist-bpfcc` | 8 | — |  | 待认领 | | |
| `cpuunclaimed-bpfcc` | 8 | — |  | 待认领 | | |
| `criticalstat-bpfcc` | 8 | — |  | 待认领 | | |
| `cthreads-bpfcc` | 8 | — |  | 待认领 | | |
| `dbslower-bpfcc` | 8 | — |  | 待认领 | | |
| `dbstat-bpfcc` | 8 | — |  | 待认领 | | |
| `dcsnoop-bpfcc` | 8 | — |  | 待认领 | | |
| `dcstat-bpfcc` | 8 | — |  | 待认领 | | |
| `deadlock-bpfcc` | 8 | — |  | 待认领 | | |
| `dirtop-bpfcc` | 8 | — |  | 待认领 | | |
| `drsnoop-bpfcc` | 8 | — |  | 待认领 | | |
| `execsnoop-bpfcc` | 8 | — |  | 待认领 | | |
| `exitsnoop-bpfcc` | 8 | — |  | 待认领 | | |
| `ext4dist-bpfcc` | 8 | — |  | 待认领 | | |
| `ext4slower-bpfcc` | 8 | — |  | 待认领 | | |
| `f2fsslower-bpfcc` | 8 | — |  | 待认领 | | |
| `filegone-bpfcc` | 8 | — |  | 待认领 | | |
| `filelife-bpfcc` | 8 | — |  | 待认领 | | |
| `fileslower-bpfcc` | 8 | — |  | 待认领 | | |
| `filetop-bpfcc` | 8 | — |  | 待认领 | | |
| `funccount-bpfcc` | 8 | — |  | 待认领 | | |
| `funcinterval-bpfcc` | 8 | — |  | 待认领 | | |
| `funclatency-bpfcc` | 8 | — |  | 待认领 | | |
| `funcslower-bpfcc` | 8 | — |  | 待认领 | | |
| `gethostlatency-bpfcc` | 8 | — |  | 待认领 | | |
| `hardirqs-bpfcc` | 8 | — |  | 待认领 | | |
| `inject-bpfcc` | 8 | — |  | 待认领 | | |
| `javacalls-bpfcc` | 8 | — |  | 待认领 | | |
| `javaflow-bpfcc` | 8 | — |  | 待认领 | | |
| `javagc-bpfcc` | 8 | — |  | 待认领 | | |
| `javaobjnew-bpfcc` | 8 | — |  | 待认领 | | |
| `javastat-bpfcc` | 8 | — |  | 待认领 | | |
| `javathreads-bpfcc` | 8 | — |  | 待认领 | | |
| `killsnoop-bpfcc` | 8 | — |  | 待认领 | | |
| `klockstat-bpfcc` | 8 | — |  | 待认领 | | |
| `ksnoop-bpfcc` | 8 | — |  | 待认领 | | |
| `kvmexit-bpfcc` | 8 | — |  | 待认领 | | |
| `llcstat-bpfcc` | 8 | — |  | 待认领 | | |
| `mdflush-bpfcc` | 8 | — |  | 待认领 | | |
| `memleak-bpfcc` | 8 | — |  | 待认领 | | |
| `mountsnoop-bpfcc` | 8 | — |  | 待认领 | | |
| `mysqld_qslower-bpfcc` | 8 | — |  | 待认领 | | |
| `netqtop-bpfcc` | 8 | — |  | 待认领 | | |
| `nfsdist-bpfcc` | 8 | — |  | 待认领 | | |
| `nfsslower-bpfcc` | 8 | — |  | 待认领 | | |
| `nodegc-bpfcc` | 8 | — |  | 待认领 | | |
| `nodestat-bpfcc` | 8 | — |  | 待认领 | | |
| `numasched-bpfcc` | 8 | — |  | 待认领 | | |
| `offcputime-bpfcc` | 8 | — |  | 待认领 | | |
| `offwaketime-bpfcc` | 8 | — |  | 待认领 | | |
| `oomkill-bpfcc` | 8 | — |  | 待认领 | | |
| `opensnoop-bpfcc` | 8 | — |  | 待认领 | | |
| `perlcalls-bpfcc` | 8 | — |  | 待认领 | | |
| `perlflow-bpfcc` | 8 | — |  | 待认领 | | |
| `perlstat-bpfcc` | 8 | — |  | 待认领 | | |
| `phpcalls-bpfcc` | 8 | — |  | 待认领 | | |
| `phpflow-bpfcc` | 8 | — |  | 待认领 | | |
| `phpstat-bpfcc` | 8 | — |  | 待认领 | | |
| `pidpersec-bpfcc` | 8 | — |  | 待认领 | | |
| `ppchcalls-bpfcc` | 8 | — |  | 待认领 | | |
| `profile-bpfcc` | 8 | — |  | 待认领 | | |
| `pythoncalls-bpfcc` | 8 | — |  | 待认领 | | |
| `pythonflow-bpfcc` | 8 | — |  | 待认领 | | |
| `pythongc-bpfcc` | 8 | — |  | 待认领 | | |
| `pythonstat-bpfcc` | 8 | — |  | 待认领 | | |
| `rdmaucma-bpfcc` | 8 | — |  | 待认领 | | |
| `readahead-bpfcc` | 8 | — |  | 待认领 | | |
| `reset-trace-bpfcc` | 8 | — |  | 待认领 | | |
| `rubycalls-bpfcc` | 8 | — |  | 待认领 | | |
| `rubyflow-bpfcc` | 8 | — |  | 待认领 | | |
| `rubygc-bpfcc` | 8 | — |  | 待认领 | | |
| `rubyobjnew-bpfcc` | 8 | — |  | 待认领 | | |
| `rubystat-bpfcc` | 8 | — |  | 待认领 | | |
| `runqlat-bpfcc` | 8 | — |  | 待认领 | | |
| `runqlen-bpfcc` | 8 | — |  | 待认领 | | |
| `runqslower-bpfcc` | 8 | — |  | 待认领 | | |
| `shmsnoop-bpfcc` | 8 | — |  | 待认领 | | |
| `slabratetop-bpfcc` | 8 | — |  | 待认领 | | |
| `sofdsnoop-bpfcc` | 8 | — |  | 待认领 | | |
| `softirqs-bpfcc` | 8 | — |  | 待认领 | | |
| `solisten-bpfcc` | 8 | — |  | 待认领 | | |
| `spfdsnoop-bpfcc` | 8 | — |  | 待认领 | | |
| `sslsniff-bpfcc` | 8 | — |  | 待认领 | | |
| `stackcount-bpfcc` | 8 | — |  | 待认领 | | |
| `statsnoop-bpfcc` | 8 | — |  | 待认领 | | |
| `swapin-bpfcc` | 8 | — |  | 待认领 | | |
| `syncsnoop-bpfcc` | 8 | — |  | 待认领 | | |
| `syscount-bpfcc` | 8 | — |  | 待认领 | | |
| `tclcalls-bpfcc` | 8 | — |  | 待认领 | | |
| `tclflow-bpfcc` | 8 | — |  | 待认领 | | |
| `tclobjnew-bpfcc` | 8 | — |  | 待认领 | | |
| `tclstat-bpfcc` | 8 | — |  | 待认领 | | |
| `tcpaccept-bpfcc` | 8 | — |  | 待认领 | | |
| `tcpcong-bpfcc` | 8 | — |  | 待认领 | | |
| `tcpconnect-bpfcc` | 8 | — |  | 待认领 | | |
| `tcpconnlat-bpfcc` | 8 | — |  | 待认领 | | |
| `tcpdrop-bpfcc` | 8 | — |  | 待认领 | | |
| `tcplife-bpfcc` | 8 | — |  | 待认领 | | |
| `tcpretrans-bpfcc` | 8 | — |  | 待认领 | | |
| `tcprtt-bpfcc` | 8 | — |  | 待认领 | | |
| `tcpstates-bpfcc` | 8 | — |  | 待认领 | | |
| `tcpsubnet-bpfcc` | 8 | — |  | 待认领 | | |
| `tcpsynbl-bpfcc` | 8 | — |  | 待认领 | | |
| `tcptop-bpfcc` | 8 | — |  | 待认领 | | |
| `tcptracer-bpfcc` | 8 | — |  | 待认领 | | |
| `threadsnoop-bpfcc` | 8 | — |  | 待认领 | | |
| `tplist-bpfcc` | 8 | — |  | 待认领 | | |
| `trace-bpfcc` | 8 | — |  | 待认领 | | |
| `ttysnoop-bpfcc` | 8 | — |  | 待认领 | | |
| `ucalls` | 8 | — |  | 待认领 | | |
| `uflow` | 8 | — |  | 待认领 | | |
| `ugc` | 8 | — |  | 待认领 | | |
| `uobjnew` | 8 | — |  | 待认领 | | |
| `ustat` | 8 | — |  | 待认领 | | |
| `uthreads` | 8 | — |  | 待认领 | | |
| `vfscount-bpfcc` | 8 | — |  | 待认领 | | |
| `vfsstat-bpfcc` | 8 | — |  | 待认领 | | |
| `virtiostat-bpfcc` | 8 | — |  | 待认领 | | |
| `wakeuptime-bpfcc` | 8 | — |  | 待认领 | | |
| `wqlat-bpfcc` | 8 | — |  | 待认领 | | |
| `xfsdist-bpfcc` | 8 | — |  | 待认领 | | |
| `xfsslower-bpfcc` | 8 | — |  | 待认领 | | |
| `zfsdist-bpfcc` | 8 | — |  | 待认领 | | |
| `zfsslower-bpfcc` | 8 | — |  | 待认领 | | |

## 来源包 `trace-cmd`（28 个待译）

| 命令 | 节 | 热度 | 子页 | 状态 | 认领人 | 时间 |
| --- | --- | --- | --- | --- | --- | --- |
| `trace-cmd` | 1 | — | +27 | 待认领 | | |
| `trace-cmd-agent` | 1 | — |  | 待认领 | | |
| `trace-cmd-attach` | 1 | — |  | 待认领 | | |
| `trace-cmd-check-events` | 1 | — |  | 待认领 | | |
| `trace-cmd-clear` | 1 | — |  | 待认领 | | |
| `trace-cmd-convert` | 1 | — |  | 待认领 | | |
| `trace-cmd-dump` | 1 | — |  | 待认领 | | |
| `trace-cmd-extract` | 1 | — |  | 待认领 | | |
| `trace-cmd-hist` | 1 | — |  | 待认领 | | |
| `trace-cmd-list` | 1 | — |  | 待认领 | | |
| `trace-cmd-listen` | 1 | — |  | 待认领 | | |
| `trace-cmd-mem` | 1 | — |  | 待认领 | | |
| `trace-cmd-options` | 1 | — |  | 待认领 | | |
| `trace-cmd-profile` | 1 | — |  | 待认领 | | |
| `trace-cmd-record` | 1 | — |  | 待认领 | | |
| `trace-cmd-report` | 1 | — |  | 待认领 | | |
| `trace-cmd-reset` | 1 | — |  | 待认领 | | |
| `trace-cmd-restore` | 1 | — |  | 待认领 | | |
| `trace-cmd-set` | 1 | — |  | 待认领 | | |
| `trace-cmd-show` | 1 | — |  | 待认领 | | |
| `trace-cmd-snapshot` | 1 | — |  | 待认领 | | |
| `trace-cmd-split` | 1 | — |  | 待认领 | | |
| `trace-cmd-sqlhist` | 1 | — |  | 待认领 | | |
| `trace-cmd-stack` | 1 | — |  | 待认领 | | |
| `trace-cmd-start` | 1 | — |  | 待认领 | | |
| `trace-cmd-stat` | 1 | — |  | 待认领 | | |
| `trace-cmd-stop` | 1 | — |  | 待认领 | | |
| `trace-cmd-stream` | 1 | — |  | 待认领 | | |

## 来源包 `bpftool`（13 个待译）

| 命令 | 节 | 热度 | 子页 | 状态 | 认领人 | 时间 |
| --- | --- | --- | --- | --- | --- | --- |
| `bpftool` | 8 | — | +12 | 待认领 | | |
| `bpftool-btf` | 8 | — |  | 待认领 | | |
| `bpftool-cgroup` | 8 | — |  | 待认领 | | |
| `bpftool-feature` | 8 | — |  | 待认领 | | |
| `bpftool-gen` | 8 | — |  | 待认领 | | |
| `bpftool-iter` | 8 | — |  | 待认领 | | |
| `bpftool-link` | 8 | — |  | 待认领 | | |
| `bpftool-map` | 8 | — |  | 待认领 | | |
| `bpftool-net` | 8 | — |  | 待认领 | | |
| `bpftool-perf` | 8 | — |  | 待认领 | | |
| `bpftool-prog` | 8 | — |  | 待认领 | | |
| `bpftool-struct_ops` | 8 | — |  | 待认领 | | |
| `bpftool-token` | 8 | — |  | 待认领 | | |

## 来源包 `bpftrace`（1 个待译）

| 命令 | 节 | 热度 | 子页 | 状态 | 认领人 | 时间 |
| --- | --- | --- | --- | --- | --- | --- |
| `bpftrace` | 8 | ⭐⭐ |  | 待认领 | | |
