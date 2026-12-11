#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 WORKLIST 分类清单（worklist/*.md + WORKLIST.md 的索引表）。

数据源全部来自本机，可重复运行：
  1. /var/lib/dpkg/info/*.list  ->  命令 -> deb 包（安装来源）
  2. /usr/share/man/man{1,8}    ->  有哪些命令有手册页
  3. tools/hotness.txt          ->  人工维护的运维常用度评分（1-5）

输出：
  worklist/<序号>-<slug>.md     每类一份子清单
  WORKLIST.md                   总表（分类索引 + 认领规则；索引表自动重写）
"""
import os, re, glob, collections, json, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BT = chr(96)  # 反引号，避免转义麻烦

# ---------- 1. 命令 -> deb 包 ----------
def load_cmd_pkg():
    """返回 {命令: (手册节号, 归属包)}。

    归属包优先取「可执行文件所属的包」（dpkg -S /usr/bin/ls），
    只有找不到可执行文件时才退回「手册页所属的包」——
    否则 chmod/stat/mkfifo 这类命令会被 manpages 包带进文本处理类。
    """
    man_of = {}    # 命令 -> (节号, 手册页包)
    bin_of = {}    # 命令 -> 可执行文件包
    for lst in glob.glob('/var/lib/dpkg/info/*.list'):
        pkg = os.path.basename(lst)[:-5].split(':')[0]
        try:
            txt = open(lst, encoding='utf8', errors='ignore').read()
        except OSError:
            continue
        for line in txt.splitlines():
            mm = re.match(r'^/usr/share/man/man([1-9])/(.+)\.gz$', line)
            if mm:
                base, sec = mm.group(2), mm.group(1)
                # 文件名形如 ls.1 / fsck.ext4.8，去掉末尾的 .<节号> 才是命令名
                if base.endswith('.' + sec):
                    base = base[:-(len(sec) + 1)]
                else:
                    base = base.rsplit('.', 1)[0]
                # 同一命令可能在 man2/man3 有开发者手册页、在 man1/man8 有命令页，
                # 有可能是「命令的手册页」的节号优先（1 > 8 > 其它）。
                old = man_of.get(base)
                if old is None or (sec in ('1', '8') and old[0] not in ('1', '8')) or (sec == '1' and old[0] == '8'):
                    man_of[base] = (sec, pkg)
                continue
            mb = re.match(r'^/(?:usr/)?s?bin/([^/]+)$', line)
            if mb:
                bin_of.setdefault(mb.group(1), pkg)
    out = {}
    for name, (sec, pkg) in man_of.items():
        out[name] = (sec, bin_of.get(name, pkg))
    return out, bin_of

# ---------- 2. 噪声包（装了只为撑依赖，手册页是开发类/图像类，与运维无关）----------
NOISE_PKG = set('''
netpbm ghostscript imagemagick-7.q16 x11-apps xfonts-utils fontconfig fontconfig-config
texinfo python3-markdown python3-pygments git-man cargo-1.93 rustc-1.93 gcc gcc-15 g++ g++-15
gcc-x86-64-linux-gnu gcc-15-x86-64-linux-gnu g++-x86-64-linux-gnu g++-15-x86-64-linux-gnu cpp cpp-15
cpp-x86-64-linux-gnu cpp-15-x86-64-linux-gnu binutils binutils-common binutils-x86-64-linux-gnu
perl perl-base tcl tcl8.6 python3-dev python3.14-minimal python3.14-dev libpython3-dev libpython3.14-dev
rpcsvc-proto xml-core libcrypt-dev libc-dev-bin zlib1g-dev python3-numpy-dev x11-xkb-utils xserver-common
xauth console-setup keyboard-configuration libsemanage-common libaudit-common libwrap0 libsasl2-2
libpaper-utils libpaper2 libmagic1t64 libfcgi-bin libgtk-3-bin libglib2.0-bin ghp-import python3-chardet
ffmpeg ffprobe xvfb python3-pytest python3-twisted mkdocs
python3-tqdm python3-netaddr python3-livereload python-is-python3 libjxr-tools ocl-icd-libopencl1
ieee-data dconf-service shared-mime-info appstream packagekit ucf 3cpio hwctl overlayroot finalrd
initramfs-tools-bin linux-base libcap2-bin libmbim-utils libqmi-utils usb-modeswitch iucode-tool
'''.split())

# ---------- 3. 分类口径 = 安装来源 ----------
CATS = [
 ('coreutils','基础命令（coreutils / util-linux / 通用小工具）',
  ['coreutils-from-uutils','gnu-coreutils','coreutils','rust-coreutils','findutils','bsdextrautils','debianutils',
   'util-linux','util-linux-extra','bsdutils','gettext-base','file','xxd','bc']),
 ('text','文本处理与查看',
  ['grep','sed','gawk','mawk','diffutils','patch','jq','less','more','most','tree','column','info','man-db','manpages']),
 ('archive','压缩与归档',
  ['tar','gzip','bzip2','xz-utils','zip','unzip','zstd','cpio','lz4','p7zip-full','squashfs-tools']),
 ('system','系统信息与硬件',
  ['procps','pciutils','usbutils','lshw','lm-sensors','hdparm','smartmontools','dmidecode','nvme-cli','kmod',
   'linux-tools-common','linux-base','fwupd','efibootmgr','mokutil','sbsigntool']),
 ('perf','进程、性能与调优',
  ['sysstat','psmisc','lsof','strace','ltrace','gdb','crash','numactl','linux-perf']),
 ('ebpf','eBPF 与内核跟踪',
  ['bpfcc-tools','bpftrace','bpftool','trace-cmd']),
 ('scsi','磁盘 SCSI / 设备工具',
  ['sg3-utils']),
 ('network','网络配置与诊断',
  ['iproute2','net-tools','iputils-ping','iputils-tracepath','bind9-dnsutils','bind9-host','ethtool',
   'mtr-tiny','traceroute','inetutils-telnet','tnftp','nmap','netplan.io','dhcpcd-base','netcat-openbsd',
   'cloud-init-base','ssh-import-id','tcpdump']),
 ('firewall','防火墙与路由',
  ['iptables','nftables','ufw','ebtables','arptables','nftables-legacy']),
 ('remote','远程登录与传输',
  ['openssh-client','openssh-server','openssh-sftp-server','curl','wget','axel','rsync']),
 ('user','用户与权限',
  ['passwd','shadow','sudo','sudo-rs','adduser','acl','libpam-runtime','libpam-systemd','polkitd']),
 ('service','服务、日志与 systemd',
  ['systemd','systemd-sysv','systemd-resolved','systemd-timesyncd','systemd-cryptsetup','udev','logrotate',
   'rsyslog','cron','anacron','apparmor','sos','needrestart','dbus-bin','elogind']),
 ('disk','磁盘分区与文件系统',
  ['mount','e2fsprogs','xfsprogs','btrfs-progs','dosfstools','exfatprogs','ntfs-3g','gdisk','parted','fdisk',
   'udisks2','kpartx','zerofree','eject','open-iscsi','multipath-tools','dmeventd','thin-provisioning-tools',
   'lvm2','mdadm','cryptsetup','cryptsetup-bin']),
 ('pkg','软件包管理',
  ['apt','dpkg','dpkg-dev','unattended-upgrades','snapd','pipx','python3-pip']),
 ('container','容器与虚拟化',
  ['docker-ce-cli','docker-ce','libvirt-daemon-system','podman','containerd']),
 ('server','服务器、数据库与文件共享',
  ['nginx','mysql-server-core','mysql-client-core','mongodb-mongosh','mongodb-org-mongos','mongodb-org-server',
   'samba','samba-common-bin','tdb-tools','expect','tcl']),
 ('crypto','加密、证书与密钥',
  ['openssl','gnupg-utils','gpg','gpgv','gpgsm','gpg-agent','gpgconf','gpg-wks-client','dirmngr',
   'ca-certificates','pinentry-curses','libpam-cap','libcap2-bin']),
 ('boot','引导、固件与关机',
  ['grub2-common','grub-efi-amd64-bin','grub-pc-bin','kexec-tools','kdump-tools','makedumpfile','plymouth',
   'initramfs-tools','initramfs-tools-core','initramfs-tools-bin','finalrd','fwupd','efibootmgr','mokutil',
   'sbsigntool','linux-base','overlayroot','hwctl','powermgmt-base','thermald','upower','bolt']),
 ('console','键盘、控制台与文档工具',
  ['kbd','console-setup','keyboard-configuration','ncurses-bin','groff-base','man-db','manpages','info',
   'vim-common','vim-runtime','nano','ed','debconf','whiptail','install-info','sgml-base','xml-core']),
 ('misc','其它系统工具',[]),
]

CAT_OF = {}
for slug, _, pkgs in CATS:
    for p in pkgs:
        CAT_OF.setdefault(p, slug)
TITLE = {s: t for s, t, _ in CATS}

# ---------- 4. 页面过滤：只留「是人敲的命令」----------
MACRO = re.compile(r'^(CIRCLEQ_|LIST_|SLIST_|STAILQ_|TAILQ_|RB_|SPLAY_|S_IS)')
ALL_CAPS = re.compile(r'^[A-Z_0-9]+$')
NOT_A_CMD = re.compile(r'(\.service$|\.so$|\.so\.|\.bt$|\.q16$|\.ul$|\.debianutils$|\.tdbtools$|\.local$|^lib|^tclsh|^x86_64)')

def main():
    m, bin_of = load_cmd_pkg()
    done = {f[:-2] for f in os.listdir(os.path.join(ROOT, 'zh/man9')) if f.endswith('.9')}
    # 已译命令里有的手册页是 update-alternatives 符号链接（awk、sudo、md5sum），
    # dpkg .list 里找不到，按可执行文件的归属包补进来，免得清单漏掉已译项。
    for n in done:
        m.setdefault(n, ('1', bin_of.get(n, 'unknown')))
    hot = {}
    for line in open(os.path.join(ROOT, 'tools/hotness.txt'), encoding='utf8'):
        p = line.split()
        if len(p) == 2 and p[1].isdigit():
            hot[p[0]] = int(p[1])

    keep = {}
    for n, (sec, pkg) in m.items():
        if sec not in ('1', '8') or pkg in NOISE_PKG: continue
        if MACRO.match(n) or ALL_CAPS.match(n) or NOT_A_CMD.search(n): continue
        # gnuarch / rust-arch 是同一命令的别名手册页（coreutils 的多实现），翻译主名即可
        for pre in ('gnu', 'rust-'):
            if n.startswith(pre) and n[len(pre):] in done:
                break
        else:
            pre = None
        if pre:
            continue
        keep[n] = (sec, pkg)

    # 子命令页折叠：docker-container-ps、systemd-analyze 之类归到主命令名下
    names = set(keep)
    def parent(n):
        parts = n.split('-')
        for k in range(len(parts) - 1, 0, -1):
            c = '-'.join(parts[:k])
            if c in names and c != n: return c
        return None
    subs = collections.defaultdict(list)
    for n in names:
        p = parent(n)
        if p: subs[p].append(n)

    rows = collections.defaultdict(list)
    for n, (sec, pkg) in keep.items():
        rows[CAT_OF.get(pkg, 'misc')].append({
            'n': n, 'sec': sec, 'pkg': pkg, 'hot': hot.get(n, 0),
            'done': n in done, 'subs': len(subs.get(n, [])),
        })

    os.makedirs(os.path.join(ROOT, 'worklist'), exist_ok=True)
    index = []
    for i, (slug, _, _) in enumerate(CATS, 1):
        v = rows.get(slug, [])
        if not v: continue
        v.sort(key=lambda r: (-r['hot'], r['done'], r['n']))
        todo = [r for r in v if not r['done']]
        dn = [r for r in v if r['done']]
        fname = '%02d-%s.md' % (i, slug)
        out = ['# ' + TITLE[slug], '',
               '所属总表：[WORKLIST.md](../WORKLIST.md)　|　本类共 **%d** 个命令，已译 **%d**，待译 **%d**。' % (len(v), len(dn), len(todo)), '',
               '规则见总表。认领时把「状态」改成 已认领 并填认领人与时间，**立即推到 claims 分支**。',
               '', '> 形如 `docker-ps`、`systemd-analyze` 的子命令页已折算到主命令名下，',
               '> 「子页」列是该命令附带的手册页数量，翻译主命令时可一并参考。', '']
        bypkg = collections.defaultdict(list)
        for r in todo: bypkg[r['pkg']].append(r)
        for pkg in sorted(bypkg, key=lambda p: (-len(bypkg[p]), p)):
            items = bypkg[pkg]
            out.append('## 来源包 ' + BT + pkg + BT + '（%d 个待译）' % len(items))
            out.append('')
            out.append('| 命令 | 节 | 热度 | 子页 | 状态 | 认领人 | 时间 |')
            out.append('| --- | --- | --- | --- | --- | --- | --- |')
            for r in items:
                h = ('⭐' * min(r['hot'], 5)) if r['hot'] else '—'
                s = ('+%d' % r['subs']) if r['subs'] else ''
                out.append('| ' + BT + r['n'] + BT + ' | %s | %s | %s | 待认领 | | |' % (r['sec'], h, s))
            out.append('')
        if dn:
            out.append('## 已译（%d）' % len(dn))
            out.append('')
            out.append(' '.join(BT + r['n'] + BT for r in dn))
            out.append('')
        open(os.path.join(ROOT, 'worklist', fname), 'w', encoding='utf8').write('\n'.join(out))
        index.append([TITLE[slug], fname, len(v), len(dn), len(todo)])

    # 输出「命令 -> 分类」映射，供 install.sh / install-user.sh 的 --category / --only 使用
    cat_lines = ['# 命令<TAB>分类 slug<TAB>中文类别名 — 由 tools/gen_categories.py 生成，勿手改']
    for slug, title, _ in CATS:
        for r in sorted(rows.get(slug, []), key=lambda r: r['n']):
            cat_lines.append('%s\t%s\t%s' % (r['n'], slug, title))
    open(os.path.join(ROOT, 'tools/categories.tsv'), 'w', encoding='utf8').write('\n'.join(cat_lines) + '\n')

    # 重写总表的分类索引表（## 一、分类索引 与下一个 --- 之间）
    wl = os.path.join(ROOT, 'WORKLIST.md')
    src = open(wl, encoding='utf8').read()
    total = sum(i[2] for i in index); donen = sum(i[3] for i in index)
    tbl = ['| 分类（点子清单认领） | 命令数 | 已译 | 待译 |', '| --- | --- | --- | --- |']
    for t, f, a, b, c in index:
        tbl.append('| [%s](worklist/%s) | %d | %d | %d |' % (t, f, a, b, c))
    tbl.append('')
    new = re.sub(r'(?s)(## 一、分类索引\n\n).*?(\n> 单类命令数)', r'\1' + '\n'.join(tbl).replace('\\', '\\\\') + r'\2', src)
    new = re.sub(r'- 全库待译总量：\*\*\d+\*\* 个命令（已译 \d+ 个，共 \d+ 个）',
                 '- 全库待译总量：**%d** 个命令（已译 %d 个，共 %d 个）' % (total - donen, donen, total), new)
    open(wl, 'w', encoding='utf8').write(new)

    print('分类 %d 类，命令 %d 个，已译 %d，待译 %d' % (len(index), total, donen, total - donen))
    for t, f, a, b, c in index:
        print('  %-34s %5d 已译%4d 待译%5d  %s' % (t, a, b, c, f))

if __name__ == '__main__':
    main()
