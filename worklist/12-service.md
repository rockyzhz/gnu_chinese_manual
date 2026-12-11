# 服务、日志与 systemd

所属总表：[WORKLIST.md](../WORKLIST.md)　|　本类共 **155** 个命令，已译 **10**，待译 **145**。

规则见总表。认领时把「状态」改成 已认领 并填认领人与时间，**立即推到 claims 分支**。

> 形如 `docker-ps`、`systemd-analyze` 的子命令页已折算到主命令名下，
> 「子页」列是该命令附带的手册页数量，翻译主命令时可一并参考。

## 来源包 `systemd`（99 个待译）

| 命令 | 节 | 热度 | 子页 | 状态 | 认领人 | 时间 |
| --- | --- | --- | --- | --- | --- | --- |
| `systemd-analyze` | 1 | ⭐⭐⭐ |  | 待认领 | | |
| `systemd-run` | 1 | ⭐⭐⭐ | +1 | 待认领 | | |
| `busctl` | 1 | ⭐⭐ |  | 待认领 | | |
| `systemd-cat` | 1 | ⭐⭐ |  | 待认领 | | |
| `systemd-cgls` | 1 | ⭐⭐ |  | 待认领 | | |
| `systemd-cgtop` | 1 | ⭐⭐ |  | 待认领 | | |
| `systemd-detect-virt` | 1 | ⭐⭐ |  | 待认领 | | |
| `systemd-mount` | 1 | ⭐⭐ |  | 待认领 | | |
| `systemd-tmpfiles` | 8 | ⭐⭐ | +1 | 待认领 | | |
| `systemd-umount` | 1 | ⭐⭐ |  | 待认领 | | |
| `systemd-confext` | 8 | ⭐ |  | 待认领 | | |
| `systemd-creds` | 1 | ⭐ |  | 待认领 | | |
| `systemd-escape` | 1 | ⭐ |  | 待认领 | | |
| `systemd-firstboot` | 1 | ⭐ |  | 待认领 | | |
| `systemd-id128` | 1 | ⭐ |  | 待认领 | | |
| `systemd-sysext` | 8 | ⭐ |  | 待认领 | | |
| `30-systemd-environment-d-generator` | 8 | — |  | 待认领 | | |
| `kernel-install` | 8 | — |  | 待认领 | | |
| `pam_systemd_loadkey` | 8 | — |  | 待认领 | | |
| `run0` | 1 | — |  | 待认领 | | |
| `systemd` | 1 | — | +91 | 待认领 | | |
| `systemd-ac-power` | 1 | — |  | 待认领 | | |
| `systemd-ask-password` | 1 | — | +2 | 待认领 | | |
| `systemd-ask-password-console.path` | 8 | — |  | 待认领 | | |
| `systemd-ask-password-wall.path` | 8 | — |  | 待认领 | | |
| `systemd-backlight` | 8 | — |  | 待认领 | | |
| `systemd-battery-check` | 8 | — |  | 待认领 | | |
| `systemd-binfmt` | 8 | — |  | 待认领 | | |
| `systemd-boot-check-no-failures` | 8 | — |  | 待认领 | | |
| `systemd-bsod` | 8 | — |  | 待认领 | | |
| `systemd-debug-generator` | 8 | — |  | 待认领 | | |
| `systemd-delta` | 1 | — |  | 待认领 | | |
| `systemd-environment-d-generator` | 8 | — |  | 待认领 | | |
| `systemd-factory-reset` | 8 | — | +1 | 待认领 | | |
| `systemd-factory-reset-generator` | 8 | — |  | 待认领 | | |
| `systemd-factory-reset.socket` | 8 | — |  | 待认领 | | |
| `systemd-fsck` | 8 | — |  | 待认领 | | |
| `systemd-fstab-generator` | 8 | — |  | 待认领 | | |
| `systemd-getty-generator` | 8 | — |  | 待认领 | | |
| `systemd-gpt-auto-generator` | 8 | — |  | 待认领 | | |
| `systemd-growfs` | 8 | — |  | 待认领 | | |
| `systemd-hibernate-resume` | 8 | — | +1 | 待认领 | | |
| `systemd-hibernate-resume-generator` | 8 | — |  | 待认领 | | |
| `systemd-hostnamed` | 8 | — |  | 待认领 | | |
| `systemd-inhibit` | 1 | — |  | 待认领 | | |
| `systemd-journald` | 8 | — | +3 | 待认领 | | |
| `systemd-journald-audit.socket` | 8 | — |  | 待认领 | | |
| `systemd-journald-dev-log.socket` | 8 | — |  | 待认领 | | |
| `systemd-journald-varlink@.socket` | 8 | — |  | 待认领 | | |
| `systemd-journald.socket` | 8 | — |  | 待认领 | | |
| `systemd-journald@.socket` | 8 | — |  | 待认领 | | |
| `systemd-localed` | 8 | — |  | 待认领 | | |
| `systemd-logind` | 8 | — |  | 待认领 | | |
| `systemd-machine-id-setup` | 1 | — |  | 待认领 | | |
| `systemd-makefs` | 8 | — |  | 待认领 | | |
| `systemd-measure` | 1 | — |  | 待认领 | | |
| `systemd-modules-load` | 8 | — |  | 待认领 | | |
| `systemd-mute-console` | 1 | — |  | 待认领 | | |
| `systemd-mute-console.socket` | 1 | — |  | 待认领 | | |
| `systemd-network-generator` | 8 | — |  | 待认领 | | |
| `systemd-networkd` | 8 | — | +1 | 待认领 | | |
| `systemd-networkd-wait-online` | 8 | — |  | 待认领 | | |
| `systemd-notify` | 1 | — |  | 待认领 | | |
| `systemd-path` | 1 | — |  | 待认领 | | |
| `systemd-pcrextend` | 8 | — |  | 待认领 | | |
| `systemd-pcrlock` | 8 | — |  | 待认领 | | |
| `systemd-pstore` | 8 | — |  | 待认领 | | |
| `systemd-pty-forward` | 1 | — |  | 待认领 | | |
| `systemd-quotacheck` | 8 | — |  | 待认领 | | |
| `systemd-random-seed` | 8 | — |  | 待认领 | | |
| `systemd-rc-local-generator` | 8 | — |  | 待认领 | | |
| `systemd-remount-fs` | 8 | — |  | 待认领 | | |
| `systemd-rfkill` | 8 | — |  | 待认领 | | |
| `systemd-rfkill.socket` | 8 | — |  | 待认领 | | |
| `systemd-run-generator` | 8 | — |  | 待认领 | | |
| `systemd-shutdown` | 8 | — |  | 待认领 | | |
| `systemd-sleep` | 8 | — |  | 待认领 | | |
| `systemd-socket-activate` | 1 | — |  | 待认领 | | |
| `systemd-socket-proxyd` | 8 | — |  | 待认领 | | |
| `systemd-ssh-generator` | 8 | — |  | 待认领 | | |
| `systemd-ssh-issue` | 1 | — |  | 待认领 | | |
| `systemd-ssh-proxy` | 1 | — |  | 待认领 | | |
| `systemd-stdio-bridge` | 1 | — |  | 待认领 | | |
| `systemd-storagetm` | 8 | — |  | 待认领 | | |
| `systemd-sysctl` | 8 | — |  | 待认领 | | |
| `systemd-system-update-generator` | 8 | — |  | 待认领 | | |
| `systemd-sysusers` | 8 | — |  | 待认领 | | |
| `systemd-sysv-generator` | 8 | — |  | 待认领 | | |
| `systemd-timedated` | 8 | — |  | 待认领 | | |
| `systemd-tmpfiles-clean.timer` | 8 | — |  | 待认领 | | |
| `systemd-tpm2-generator` | 8 | — |  | 待认领 | | |
| `systemd-tpm2-setup` | 8 | — |  | 待认领 | | |
| `systemd-tty-ask-password-agent` | 1 | — |  | 待认领 | | |
| `systemd-update-done` | 8 | — |  | 待认领 | | |
| `systemd-user-sessions` | 8 | — |  | 待认领 | | |
| `systemd-volatile-root` | 8 | — |  | 待认领 | | |
| `systemd-vpick` | 1 | — |  | 待认领 | | |
| `systemd-xdg-autostart-generator` | 8 | — |  | 待认领 | | |
| `varlinkctl` | 1 | — |  | 待认领 | | |

## 来源包 `apparmor`（9 个待译）

| 命令 | 节 | 热度 | 子页 | 状态 | 认领人 | 时间 |
| --- | --- | --- | --- | --- | --- | --- |
| `aa-enabled` | 1 | — |  | 待认领 | | |
| `aa-exec` | 1 | — |  | 待认领 | | |
| `aa-features-abi` | 1 | — |  | 待认领 | | |
| `aa-load` | 8 | — |  | 待认领 | | |
| `aa-remove-unknown` | 8 | — |  | 待认领 | | |
| `aa-status` | 8 | — |  | 待认领 | | |
| `aa-teardown` | 8 | — |  | 待认领 | | |
| `apparmor_parser` | 8 | — |  | 待认领 | | |
| `apparmor_status` | 8 | — |  | 待认领 | | |

## 来源包 `sos`（7 个待译）

| 命令 | 节 | 热度 | 子页 | 状态 | 认领人 | 时间 |
| --- | --- | --- | --- | --- | --- | --- |
| `sos` | 1 | — | +6 | 待认领 | | |
| `sos-clean` | 1 | — |  | 待认领 | | |
| `sos-collect` | 1 | — |  | 待认领 | | |
| `sos-help` | 1 | — |  | 待认领 | | |
| `sos-mask` | 1 | — |  | 待认领 | | |
| `sos-report` | 1 | — |  | 待认领 | | |
| `sos-upload` | 1 | — |  | 待认领 | | |

## 来源包 `systemd-cryptsetup`（7 个待译）

| 命令 | 节 | 热度 | 子页 | 状态 | 认领人 | 时间 |
| --- | --- | --- | --- | --- | --- | --- |
| `systemd-cryptenroll` | 1 | — |  | 待认领 | | |
| `systemd-cryptsetup` | 8 | — | +1 | 待认领 | | |
| `systemd-cryptsetup-generator` | 8 | — |  | 待认领 | | |
| `systemd-integritysetup` | 8 | — | +1 | 待认领 | | |
| `systemd-integritysetup-generator` | 8 | — |  | 待认领 | | |
| `systemd-veritysetup` | 8 | — | +1 | 待认领 | | |
| `systemd-veritysetup-generator` | 8 | — |  | 待认领 | | |

## 来源包 `udev`（6 个待译）

| 命令 | 节 | 热度 | 子页 | 状态 | 认领人 | 时间 |
| --- | --- | --- | --- | --- | --- | --- |
| `udevadm` | 8 | ⭐⭐⭐ |  | 待认领 | | |
| `systemd-hwdb` | 8 | — |  | 待认领 | | |
| `systemd-udevd` | 8 | — | +3 | 待认领 | | |
| `systemd-udevd-control.socket` | 8 | — |  | 待认领 | | |
| `systemd-udevd-kernel.socket` | 8 | — |  | 待认领 | | |
| `systemd-udevd-varlink.socket` | 8 | — |  | 待认领 | | |

## 来源包 `dbus-bin`（5 个待译）

| 命令 | 节 | 热度 | 子页 | 状态 | 认领人 | 时间 |
| --- | --- | --- | --- | --- | --- | --- |
| `dbus-cleanup-sockets` | 1 | — |  | 待认领 | | |
| `dbus-monitor` | 1 | — |  | 待认领 | | |
| `dbus-send` | 1 | — |  | 待认领 | | |
| `dbus-update-activation-environment` | 1 | — |  | 待认领 | | |
| `dbus-uuidgen` | 1 | — |  | 待认领 | | |

## 来源包 `systemd-sysv`（5 个待译）

| 命令 | 节 | 热度 | 子页 | 状态 | 认领人 | 时间 |
| --- | --- | --- | --- | --- | --- | --- |
| `halt` | 8 | — |  | 待认领 | | |
| `init` | 1 | — |  | 待认领 | | |
| `poweroff` | 8 | — |  | 待认领 | | |
| `reboot` | 8 | — |  | 待认领 | | |
| `shutdown` | 8 | — |  | 待认领 | | |

## 来源包 `systemd-timesyncd`（2 个待译）

| 命令 | 节 | 热度 | 子页 | 状态 | 认领人 | 时间 |
| --- | --- | --- | --- | --- | --- | --- |
| `systemd-time-wait-sync` | 8 | — |  | 待认领 | | |
| `systemd-timesyncd` | 8 | — |  | 待认领 | | |

## 来源包 `cron`（1 个待译）

| 命令 | 节 | 热度 | 子页 | 状态 | 认领人 | 时间 |
| --- | --- | --- | --- | --- | --- | --- |
| `cron` | 8 | ⭐⭐ |  | 待认领 | | |

## 来源包 `logrotate`（1 个待译）

| 命令 | 节 | 热度 | 子页 | 状态 | 认领人 | 时间 |
| --- | --- | --- | --- | --- | --- | --- |
| `logrotate` | 8 | ⭐⭐⭐ |  | 待认领 | | |

## 来源包 `needrestart`（1 个待译）

| 命令 | 节 | 热度 | 子页 | 状态 | 认领人 | 时间 |
| --- | --- | --- | --- | --- | --- | --- |
| `needrestart` | 1 | — |  | 待认领 | | |

## 来源包 `rsyslog`（1 个待译）

| 命令 | 节 | 热度 | 子页 | 状态 | 认领人 | 时间 |
| --- | --- | --- | --- | --- | --- | --- |
| `rsyslogd` | 8 | ⭐⭐ |  | 待认领 | | |

## 来源包 `systemd-resolved`（1 个待译）

| 命令 | 节 | 热度 | 子页 | 状态 | 认领人 | 时间 |
| --- | --- | --- | --- | --- | --- | --- |
| `systemd-resolved` | 8 | — |  | 待认领 | | |

## 已译（10）

`journalctl` `systemctl` `crontab` `hostnamectl` `localectl` `loginctl` `networkctl` `resolvectl` `timedatectl` `resolvconf`
