#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 Pedro98XX (https://github.com/Pedro98XX/bmw-cic-hud-carplay)
"""Which program is the navigation in a CIC of the "Asn" variant, and is it in this flash dump?

  python3 asn_nav_files.py fs0.img [outdir]

fs0.img is your own dump ("Extract FS0" in the install menu). Everything happens on your PC: nothing is sent, the dump is
only read. Needs Python 3.6 or later, nothing else.

In a CIC for Europe and the USA the navigation is in CicHighEceUsaSecond. In the Asian variant it is a program of its own,
which the CIC starts as the package "JNAV". Its name is in etc/starter.cfg, in the packed boot image. This tool unpacks
that, prints the name, and copies into outdir (default: asn_nav_files beside the dump):
  starter.cfg    what the CIC starts, and with which arguments
  files.txt      names and sizes of the system files in the dump
  report.txt     what this tool prints
  the program(s) of the package JNAV, if they are in the dump
Only the system's own images and /mnt/EFS_RO are read, not the partitions with your data (addresses, VIN).
Do not share the dump itself. These files are BMW's and Alpine's software: pass them on privately only.
"""
import re
import struct
import sys
from pathlib import Path

STARTUP = bytes.fromhex('eb7eff00')          # the header of a boot image
UNIT = 0x40000                               # flash erase unit
UNIT_MAGIC, BOOT_MAGIC, LABEL, NONE = bytes.fromhex('10004cff'), b'QSSL_F3S', 0x48, 0xffff


def lzo1x(src, limit=1 << 20):
    """LZO1X, as in the boot image: one block, up to its end mark."""
    out = bytearray()
    i, state = 0, 0

    def more(i, base):
        while src[i] == 0:
            base += 255
            i += 1
        return i + 1, base + src[i]

    def match(dist, n):
        at = len(out) - dist
        if at < 0:
            raise ValueError('a distance before the start')
        for k in range(n):
            out.append(out[at + k])

    if src[0] > 17:
        n = src[0] - 17
        out += src[1:1 + n]
        i, state = 1 + n, 4 if n >= 4 else n
    while len(out) <= limit:
        t = src[i]
        i += 1
        if t < 16:
            if state == 0:                                   # literals
                n = t + 3
                if t == 0:
                    i, n = more(i, 18)
                out += src[i:i + n]
                i, state = i + n, 4
                continue
            if state == 4:
                dist, n = 2049 + (t >> 2) + (src[i] << 2), 3
            else:
                dist, n = 1 + (t >> 2) + (src[i] << 2), 2
            i += 1
            state = t & 3
        elif t >= 64:
            dist, n = 1 + (t >> 2 & 7) + (src[i] << 3), (t >> 5) + 1
            i += 1
            state = t & 3
        elif t >= 32:
            n = (t & 31) + 2
            if n == 2:
                i, n = more(i, 33)
            s = src[i] | src[i + 1] << 8
            i += 2
            dist, state = 1 + (s >> 2), s & 3
        else:
            n = (t & 7) + 2
            if n == 2:
                i, n = more(i, 9)
            s = src[i] | src[i + 1] << 8
            i += 2
            dist, state = 16384 + ((t & 8) << 11) + (s >> 2), s & 3
            if dist == 16384:
                return bytes(out)
        match(dist, n)
        out += src[i:i + state]
        i += state
    raise ValueError('no end')


def boot_images(d):
    """The packed boot images, unpacked."""
    for m in re.finditer(re.escape(STARTUP), d):
        b = m.start()
        if b % 0x1000 or b + 64 > len(d):
            continue
        startup, = struct.unpack_from('<I', d, b + 32)
        p, out = b + startup, bytearray()
        try:
            while p + 2 <= len(d):
                n = d[p] << 8 | d[p + 1]
                if not n:
                    break
                out += lzo1x(d[p + 2:p + 2 + n])
                p += 2 + n
        except (ValueError, IndexError) as e:
            say('the boot image at 0x%x could not be unpacked (%s)' % (b, e))
        if out:
            yield bytes(out)


def image_files(d):
    """{path: (offset, size)} of all QNX image filesystems in d."""
    r = {}
    for m in re.finditer(b'imagefs', d):
        b = m.start()
        if b + 20 > len(d):
            break
        p = b + struct.unpack_from('<I', d, b + 16)[0]
        while p + 32 <= len(d):
            size, _, _, mode = struct.unpack_from('<HHII', d, p)
            if size < 24 or p + size > len(d):
                break
            if mode & 0o170000 == 0o100000 and size > 32:
                off, length = struct.unpack_from('<II', d, p + 24)
                name = d[p + 32:p + size].split(b'\0')[0].decode('latin-1')
                if name.isprintable() and b + off + length <= len(d):
                    r.setdefault(name, (b + off, length))
            p += size
    return r


def flash_file(d, name):
    """A file of the flash filesystem /mnt/EFS_RO by its last name, or None."""
    for p in range(0, len(d) - UNIT + 1, UNIT):
        if d[p:p + 4] == UNIT_MAGIC and d[p + 0x2c:p + 0x34] == BOOT_MAGIC and d[p + LABEL:p + LABEL + 64].split(b'\0')[0] == b'/mnt/EFS_RO':
            end = min(len(d), p + struct.unpack_from('<H', d, p + 0x36)[0] * UNIT)
            break
    else:
        return None
    units = {struct.unpack_from('<H', d, u + 0x12)[0]: u for u in range(p, end, UNIT)}
    for m in re.finditer(re.escape(name) + b'\0', d[p:end]):
        o = p + m.start()
        length, unit, index = struct.unpack_from('<BHH', d, o - 5)
        if length not in (len(name), len(name) + 1):
            continue
        out, seen = [], set()
        while (unit, index) != (NONE, NONE) and unit in units and (unit, index) not in seen:
            seen.add((unit, index))
            off, size, unit2, index2 = struct.unpack_from('<HHHH', d, units[unit] + UNIT - 32 * (index + 1) + 20)
            out.append(d[units[unit] + off * 4:units[unit] + off * 4 + size])
            unit, index = unit2, index2
        if out:
            return b''.join(out)
    return None


def one(tag, text):
    m = re.search('<%s>(.*?)</%s>' % (tag, tag), text, re.S)
    return m[1].strip() if m else ''


HELPERS = ('nice', 'on', 'nohup', 'ksh', 'sh')  # programs that only start another one
KNOWN = (b'sh', b'ksh', b'slay', b'mount', b'umount', b'cp', b'mv', b'rm')
SMALL = 1 << 18
LINES = []


def say(text):
    LINES.append(text)
    print(text)


def main(argv):
    if len(argv) not in (2, 3) or argv[1].startswith('-'):
        raise SystemExit(__doc__)
    fs0 = Path(argv[1])
    outdir = Path(argv[2]) if len(argv) == 3 else fs0.parent / 'asn_nav_files'
    d = fs0.read_bytes()
    say('%s: %d bytes. Unpacking the boot image ...' % (fs0.name, len(d)))
    where = [(d, image_files(d))]
    for b in boot_images(d):
        where.append((b, image_files(b)))
    listing, cfg = [], None
    for data, files in where:
        listing += ['%9d  %s' % (n, name) for name, (_, n) in files.items()]
        if cfg is None and 'etc/starter.cfg' in files:
            o, n = files['etc/starter.cfg']
            cfg = data[o:o + n]
    if not cfg:
        say('etc/starter.cfg was not found in this dump. Please report that, with this output.')
        return 1
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / 'starter.cfg').write_bytes(cfg)
    (outdir / 'files.txt').write_text('\n'.join(sorted(set(listing), key=lambda x: x[11:])) + '\n')
    text = cfg.decode('latin-1')
    say('variant: ' + (one('VariantName', text) or '?'))
    processes = {one('Number', p): p for p in re.findall('<Process>.*?</Process>', text, re.S)}
    packages = re.findall('<Package>.*?</Package>', text, re.S)
    names, args = [], {}
    for p in packages:
        if one('Name', p) == 'JNAV' or re.search('NAV|ALPINE', one('Name', p)):
            for n in re.findall('<HostsProcess>(.*?)</HostsProcess>', p):
                x = processes.get(n, '')
                names.append((one('Name', p), one('Name', x)))
                args[names[-1]] = one('Args', x)
                say('package %s: process %s  %s %s' % (one('Name', p), n, one('Name', x), one('Args', x)[:200]))
    for x in processes.values():
        if re.search('/(hbnavi|alpine)|jnav', one('Name', x) + one('Args', x), re.I) and one('Name', x) not in [n for _, n in names]:
            names.append(('-', one('Name', x)))
            args[names[-1]] = one('Args', x)
            say('process %s  %s %s' % (one('Number', x), one('Name', x), one('Args', x)[:200]))
    if not any(p == 'JNAV' for p, _ in names):
        say('The package JNAV starts no program here.')
    # What is started may only be a helper ("nice -n2 /usr/bin/apnl6 -s"), and that program may load the real one: so the paths
    # in the arguments count too, and the ones a small program names, if such a file is there. (Found by sssssgwc-code.)
    todo, done = [], set()
    for package, n in names:
        if package == 'JNAV' or package == '-':
            paths = re.findall(r'(?:^|\s)(/\S+)', args.get((package, n), ''))
            todo += [(p, True) for p in ([] if paths and n.rsplit('/', 1)[-1] in HELPERS else [n]) + paths if p]
    while todo:
        path, wanted = todo.pop(0)
        base, found = path.rsplit('/', 1)[-1], None
        if not base or base in done:
            continue
        done.add(base)
        for data, files in where:
            for name, (o, n) in files.items():
                if name.rsplit('/', 1)[-1] == base and n:
                    found = data[o:o + n]
        if found is None:
            found = flash_file(d, base.encode('latin-1'))
        if found:
            if not wanted and found[:4] != b'\x7fELF':
                continue
            (outdir / base).write_bytes(found)
            say('copied: %s (%d bytes)' % (base, len(found)))
            if wanted and len(found) < SMALL:
                todo += [(x.decode('ascii'), False) for x in re.findall(rb'(?<![\w./-])/[\w./-]+/\w[\w.-]*(?=\0)', found) if x.rsplit(b'/', 1)[-1] not in KNOWN]
        elif wanted:
            say('not in the dump, it is on the hard disk of the CIC: %s' % path)
    (outdir / 'report.txt').write_text('\n'.join(LINES) + '\n')
    print('\nDone. The files are in %s' % outdir)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
