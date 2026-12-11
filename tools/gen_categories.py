#!/usr/bin/env python3
"""生成命令分类与热度排序表（categories.json + CATEGORIES.md）。
来源：本机 dpkg info/*.list -> 命令->deb 包；tools/hotness.txt -> 常用度评分；
man 页全文统计 -> 命令被引用次数（次级排序）。"""
import os, glob, json, re, collections, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAN_DIRS = ['/usr/share/man']

PKG_CATEGORY = {
  'coreutils':'coreutils', 'findutils':'文件查找', 'grep':'文本搜索', 'sed':'文本处理',
  'gawk':'文本处理', 'mawk':'文本处理', 'diffutils':'文本处理', 'jq':'文本处理',
  'tar':'压缩归档', 'gzip':'压缩归档', 'bzip2':'压缩归档', 'xz-utils':'压缩归档',
  'zip':'压缩归档', 'cpio':'压缩归档', 'zstd':'压缩归档',
  'util-linux':'系统工具', 'psmisc':'进程管理', 'procps':'进程管理', 'plocate':'文件查找',
  'mlocate':'文件查找',
  'iproute2':'网络工具', 'net-tools':'网络工具', 'dnsutils':'网络工具',
  'iputils-ping':'网络工具', 'inetutils':'网络工具', 'ethtool':'网络工具',
  'bind9-dnsutils':'网络工具', 'wireshark-common':'网络工具',
  'shadow':'用户与权限', 'passwd':'用户与权限', 'sudo':'用户与权限', 'acl':'用户与权限',
  'systemd':'服务与日志', 'logrotate':'服务与日志', 'systemd-sysv':'服务与日志',
  'cron':'计划任务', 'anacron':'计划任务',
  'kmod':'内核与硬件', 'pciutils':'内核与硬件', 'usbutils':'内核与硬件',
  'lshw':'内核与硬件', 'lm-sensors':'内核与硬件', 'nvme-cli':'内核与硬件',
  'hdparm':'内核与硬件', 'smartmontools':'内核与硬件', 'dmidecode':'内核与硬件',
  'e2fsprogs':'文件系统', 'xfsprogs':'文件系统', 'btrfs-progs':'文件系统',
  'dosfstools':'文件系统', 'ntfs-3g':'文件系统', 'exfatprogs':'文件系统',
  'gdisk':'磁盘分区', 'parted':'磁盘分区', 'fdisk':'磁盘分区',
  'lvm2':'存储管理', 'dmsetup':'存储管理', 'mdadm':'存储管理', 'cryptsetup':'存储管理',
  'nftables':'防火墙', 'iptables':'防火墙', 'ebtables':'防火墙', 'ufw':'防火墙',
  'openssh-client':'远程登录', 'openssh-server':'远程登录', 'openssh-sftp-server':'远程登录',
  'curl':'网络传输', 'wget':'网络传输', 'rsync':'网络传输', 'openssh-client':'网络传输',
  'lsof':'排障调试', 'strace':'排障调试', 'gdb':'排障调试', 'bpftrace':'排障调试',
  'linux-perf':'排障调试', 'sysstat':'排障调试',
  'vim':'编辑器', 'nano':'编辑器', 'emacs':'编辑器',
  'less':'文本查看', 'tree':'文本查看', 'file':'文本查看', 'bsdextrautils':'文本查看',
  'bc':'计算器', 'dc':'计算器',
  'openssl':'安全', 'gnupg':'安全', 'ca-certificates':'安全',
  'screen':'终端复用', 'tmux':'终端复用',
  'bash':'Shell', 'zsh':'Shell', 'dash':'Shell', 'fish':'Shell',
  'dpkg':'软件包管理', 'apt':'软件包管理', 'apt-utils':'软件包管理',
  'man-db':'文档与帮助', 'manpages':'文档与帮助', 'groff':'文档与帮助',
}

def cmd2pkg():
    m = {}
    for lf in glob.glob('/var/lib/dpkg/info/*.list'):
        pkg = os.path.basename(lf)[:-5]
        try:
            data = open(lf, 'rb').read().split(b'\n')
        except Exception:
            continue
        for raw in data:
            if raw.startswith(b'/usr/share/man/man'):
                base = os.path.basename(raw.decode().strip()).replace('.gz', '')
                if '.' not in base:
                    continue
                name, sec = base.rsplit('.', 1)
                m.setdefault(name, (sec, pkg))
    return m

def hotness():
    h = {}
    p = os.path.join(ROOT, 'tools', 'hotness.txt')
    for line in open(p, encoding='utf-8'):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        parts = line.split()
        if len(parts) == 2:
            try:
                h[parts[0]] = int(parts[1])
            except ValueError:
                pass
    return h

def refcount(names):
    c = collections.Counter()
    pat = {n: re.compile(r'(?<![-\w.])' + re.escape(n) + r'(?![-\w.])') for n in names}
    for d in MAN_DIRS:
        for lf in glob.glob(os.path.join(d, 'man*', '*.[0-9]')) + glob.glob(os.path.join(d, 'man*', '*.[0-9].gz')):
            try:
                if lf.endswith('.gz'):
                    import gzip
                    data = gzip.open(lf, 'rb').read().decode('utf8', 'replace')
                else:
                    data = open(lf, 'rb').read().decode('utf8', 'replace')
            except Exception:
                continue
            for n, rx in pat.items():
                c[n] += len(rx.findall(data))
    return c

def main():
    m = cmd2pkg()
    hot = hotness()
    names = sorted(m)
    refs = refcount(names)
    translated = set()
    zh = os.path.join(ROOT, 'zh', 'man9')
    if os.path.isdir(zh):
        translated = {f[:-2] for f in os.listdir(zh) if f.endswith('.9')}
    cats = collections.defaultdict(list)
    for name, (sec, pkg) in m.items():
        cat = PKG_CATEGORY.get(pkg, '开发与其它')
        cats[cat].append({'name': name, 'sec': sec, 'pkg': pkg,
                          'hot': hot.get(name, 0), 'refs': refs.get(name, 0),
                          'done': name in translated})
    for c in cats:
        cats[c].sort(key=lambda x: (-x['hot'], -x['refs'], x['name']))
    out = {'generated': 'auto', 'categories': {c: cats[c] for c in sorted(cats)}}
    with open(os.path.join(ROOT, 'categories.json'), 'w', encoding='utf-8') as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    # markdown
    lines = ['# 命令分类与热度排序', '',
             '由 `tools/gen_categories.py` 自动生成：类别按 deb 包归并，类内按「运维常用度评分 + man 页引用次数」降序。',
             '评分表见 `tools/hotness.txt`。`man` 页已译标记为 ✅。', '']
    for c in sorted(cats):
        items = cats[c]
        done = sum(1 for i in items if i['done'])
        lines.append('## %s（%d 个命令，已译 %d）' % (c, len(items), done))
        lines.append('')
        lines.append('| # | 命令 | 节号 | 来源包 | 常用度 | 已译 |')
        lines.append('|---|------|------|--------|--------|------|')
        for i, it in enumerate(items, 1):
            lines.append('| %d | %s | %s | %s | %s | %s |' % (
                i, it['name'], it['sec'], it['pkg'], it['hot'] or '-', '✅' if it['done'] else ''))
        lines.append('')
    with open(os.path.join(ROOT, 'CATEGORIES.md'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(lines))
    print('categories=%d commands=%d translated=%d' % (len(cats), len(m), len(translated)))

if __name__ == '__main__':
    main()