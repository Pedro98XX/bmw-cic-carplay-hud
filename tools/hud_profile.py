#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 Pedro98XX (https://github.com/Pedro98XX/bmw-cic-hud-carplay)
"""Does the head-up display part know this CIC software, and if not, where is everything in it?

  hud_profile.py HmiMain CicHighEceUsaSecond

Both files come from your own car (cpl/tools/extract_fs0.py of bmw-cic-mmi, "Extract FS0" in the install menu).
They stay on your PC: this tool only prints addresses and check sums. Send its output, never the files.

HmiMain: the 12 functions the plugin calls or wraps have to be there with the same code as in B1107-501-1121A. Words of
the code that only hold addresses are left out of the comparison where there are any.
CicHighEceUsaSecond (BMW's navigation): the class that draws into the display is found by the shape of its three vtables,
and the members the plugin reads by the code that uses them. If one of these differs, nothing is printed for the plugin.
"""
import re
import struct
import sys

BAD = []


def fnv(b):
    h = 2166136261
    for x in b:
        h = ((h ^ x) * 16777619) & 0xffffffff
    return h


class Elf:
    def __init__(self, path):
        d = self.d = open(path, 'rb').read()
        if d[:6] != b'\x7fELF\x01\x01' or struct.unpack_from('<H', d, 18)[0] != 42:
            sys.exit(f'{path}: not a program for the CIC (32-bit SH ELF expected)')
        off, = struct.unpack_from('<I', d, 28)
        size, n = struct.unpack_from('<HH', d, 42)
        self.load, self.dyn = [], {}
        for i in range(n):
            t, o, va, _, fs, _, fl, _ = struct.unpack_from('<8I', d, off + i * size)
            if t == 1:
                if o + fs > len(d):
                    sys.exit(f'{path}: cut off ({len(d)} bytes, {o + fs} needed)')
                self.load.append((va, o, fs, fl))
            elif t == 2:
                for k in range(o, o + fs, 8):
                    tag, v = struct.unpack_from('<iI', d, k)
                    if not tag:
                        break
                    self.dyn[tag] = v
        self.text = next(x for x in self.load if x[3] & 1)

    def off(self, va, n=1):
        for a, o, s, _ in self.load:
            if a <= va and va + n <= a + s:
                return o + va - a

    def va(self, off):
        for a, o, s, _ in self.load:
            if o <= off < o + s:
                return a + off - o

    def u32(self, va):
        o = self.off(va, 4)
        return None if o is None else struct.unpack_from('<I', self.d, o)[0]

    def get(self, va, n):
        o = self.off(va, n)
        return None if o is None else self.d[o:o + n]

    def find(self, b, align=1, text=False):
        a, e = (self.text[1], self.text[1] + self.text[2]) if text else (0, len(self.d))
        while True:
            a = self.d.find(b, a, e)
            if a < 0:
                return
            v = self.va(a)
            if v is not None and v % align == 0:
                yield v
            a += 1

    def symbol(self, name):
        n = self.u32(self.dyn[4] + 4)                      # DT_HASH: as many symbols as chains
        for i in range(n):
            s = self.dyn[6] + 16 * i
            o = self.off(self.dyn[5] + self.u32(s))
            if self.d.startswith(name.encode() + b'\0', o):
                return self.u32(s + 4)


# lead bytes, length, check sum; of B1107-501-1121A
CODE = [
    ('proxy of the display', 0x3a, 0xf3ddadc0, 'c62fe62f224f0dc7'),
    ('message: make', 0x2a, 0x8bc69e75, None),
    ('message: address', 0xc2, 0xa4112d55, None),
    ('message: add 16 bits', 0x20, 0x86584b49, None),
    ('message: add 8 bits', 0x20, 0x16478591, None),
    ('message: send', 0xa6, 0xe98ef3e2, None),
    ('message: end', 0x14, 0xed2848d2, None),
    ('a message comes in', 0xe8, 0xed3900e7, None),
    ('proxy of the navigation', 0x3a, 0xc10c1b1e, None),
    ('to the gateway', 0x3ac, None, None),
    ('gateway channel: open?', 0x52, 0xd9eec5fa, None),
    ('gateway channel: write', 0x90, 0x0e9fcb70, None),
]
LEADS = [bytes.fromhex(x) for x in 'c62fe62f224f0dc7 862f962fc62fe62f 862f962fa62fc62f c62fe62f224f06c7 c62fe62f224f07c7 862f962fc62fe62f e62f224ff36e03d1 862f962fa62fb62f c62fe62f224f0dc7 862f962fa62fb62f 862fc62fe62f224f 862f962fa62fb62f'.split()]
GATE_MASKED, GATE_POOL = 0xa5b4a0db, (0x1d8, 0x220)            # its address words
GATE_CALLS = ((0x86, 0x1ec, 10), (0x366, 0x3e0, 11))      # bsrf at, its word at, calls number
UNKNOWN_BYTES, UNKNOWN_SUM = 0x7e, 0x5b1e511b
# BMW's navigation: text the function logs, bytes of its code before the pool, check sum with the pool words left out
MEMBERS = [
    ('setVisibilityTopFrame %d', 148, 148, 0xcb00ffa5),
    ('setVisibilityTopFrame2 %d', 152, 152, 0x0e3f19fc),
    ('setVisibilityComingInfo %d', 116, 116, 0x7a203cc3),
    ('setVisibilityDistance %d', 116, 116, 0xcc87972c),
    ('setVisibilityDistance2 %d', 120, 120, 0x934ea1e4),
    ('setVisibilityGuideIcon %d', 116, 116, 0x71b03bdc),
    ('setVisibilityGuideIcon2 %d', 116, 116, 0xcf3db477),
    ('setVisibilityGuideIcon2_1 %d', 120, 120, 0xdee58564),
    ('setVisibilityGuideIcon2_2 %d', 120, 120, 0xa32d41c0),
    ('setVisibilityUnit %d', 128, 128, 0xc79648bb),
    ('setVisibilityUnit2 %d', 128, 128, 0xa8c43a72),
]
NAV_CODE, NAV_BYTES, NAV_SUM = bytes.fromhex('862f5368962f6369'), 0x48, 0xed6795dc


def literal_words(code):
    """Offsets of the 4-byte words that mov.l @(disp,pc) in this code reads."""
    r = set()
    for i in range(0, len(code) - 1, 2):
        w = code[i] | code[i + 1] << 8
        if w >> 12 == 13:
            r.add((i & ~3) + 4 + 4 * (w & 255))
    return r


def masked_sum(code):
    """Check sum of the code; words read as 4-byte literals and mova/bsr distances do not count."""
    b = bytearray(code)
    for o in literal_words(code):
        if o + 4 <= len(b):
            b[o:o + 4] = bytes(4)
    return fnv(b)


def hmimain(e):
    at = [None] * 12
    for i, (what, n, want, _) in enumerate(CODE):
        hits = []
        for v in e.find(LEADS[i], 4, True):
            b = e.get(v, n)
            if not b:
                continue
            if i == 9:
                b = b[:GATE_POOL[0]] + b[GATE_POOL[1]:]
                ok = fnv(b) == GATE_MASKED
            else:
                ok = fnv(b) == want
            if ok and i == 0:                              # one such function for every block: this is the one for 0x82
                ok = e.get(v + 0x3a, 2) == b'\x82\0'
            if ok:
                hits.append(v)
        if len(hits) > 1 and i in (3, 4) and at[1]:        # the same code twice; ours comes first, at the same distance
            hits = [v for v in hits if at[1] - v == (0x980, 0xad0)[i - 3]]
        if len(hits) == 1:
            at[i] = hits[0]
        else:
            BAD.append(f'HmiMain: "{what}" found {len(hits)} times')
    if at[9]:
        for bsrf, word, i in GATE_CALLS:
            to = (at[9] + bsrf + 4 + e.u32(at[9] + word)) & 0xffffffff
            if at[i] != to:
                BAD.append(f'HmiMain: the gateway calls 0x{to:08x} for "{CODE[i][0]}"')
    vt, gt = e.symbol('_ZTV16CPxyHUD_Terminal'), e.symbol('_ZTV14CSvcPlatformHB')
    unknown = e.u32(vt + 44) if vt else None
    if not vt or not gt or not e.symbol('_ZTVN14CPxyNavigation18CRG_GuidanceActiveE'):
        BAD.append('HmiMain: a class of the display, the gateway or the guidance is missing')
    elif e.u32(gt + 72) != at[9]:
        BAD.append('HmiMain: the gateway function is not the one in its class')
    if unknown and masked_sum(e.get(unknown, UNKNOWN_BYTES) or b'') != UNKNOWN_SUM:
        BAD.append('HmiMain: the entry for unknown answers is different')
    return at, unknown


def navigation(e):
    lo, hi = e.text[0], e.text[0] + e.text[2]
    d, o0, n = e.d, e.text[1], e.text[2] // 4
    w = memoryview(d)[o0:o0 + 4 * n].cast('I')
    trip = set()
    for i in range(n - 2):
        a, b, c = w[i], w[i + 1], w[i + 2]
        if lo + 8 <= a < b < c < hi and c - a < 0x1000 and not (a | b | c) & 3:
            x, y, z = (a - 8 - lo) // 4, (b - 8 - lo) // 4, (c - 8 - lo) // 4
            if w[x] == 0 and w[x + 1] == 0 and w[y] == 0xffffffe8 and w[y + 1] == 0 and w[z] == 0xffffffb4 and w[z + 1] == 0:
                trip.add((a, b, c))
    refs = {}
    for name, before, n, want in MEMBERS:
        got = 0
        for s in e.find(name.encode() + b'\0'):
            for r in e.find(struct.pack('<I', s), 4, True):
                b = e.get(r - before, n)
                if b and masked_sum(b) == want:
                    got += 1
                    refs[name] = r - before
        if got != 1:
            BAD.append(f'navigation: the code of "{name}" is ' + ('different' if not got else 'not clear'))
    # the class whose code this is: its functions are where the members' code is
    if refs:
        a0, a1 = min(refs.values()) - 0x20000, max(refs.values()) + 0x20000
        trip = {t for t in trip if a0 < e.u32(t[0]) < a1}
    if len(trip) != 1:
        BAD.append(f'navigation: the display class found {len(trip)} times')
    # its drawer: made with middle 42, 42 and size 160, 160
    draw = set()
    for v in e.find(bytes.fromhex('2ae11229') + bytes.fromhex('1119'), 2, True):
        f = next((x for x in range(v, v - 0x80, -2) if e.get(x, 6) == bytes.fromhex('862f4368962f')), None)
        for r in e.find(struct.pack('<I', f), 4, True) if f else ():
            to = e.u32(r + 4)                              # the pool of the function that makes the one object
            if to and to >= hi and e.off(to):
                draw.add(to)
    if len(draw) != 1:
        BAD.append(f'navigation: the drawer found {len(draw)} times')
    mark = [v for v in e.find(NAV_CODE, 4, True) if masked_sum(e.get(v, NAV_BYTES) or b'') == NAV_SUM]
    if len(mark) != 1:
        BAD.append(f'navigation: the mark found {len(mark)} times')
    return next(iter(trip), None), next(iter(draw), None), mark[0] if mark else None


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    h, n = Elf(sys.argv[1]), Elf(sys.argv[2])
    m = re.search(rb'CIC_L6_\w+ (B\d{4}-\d{3}-\w+[^\0]{0,60})', h.d)
    name = m[1].decode('latin-1').strip() if m else 'unknown build'
    print('HmiMain:', name)
    at, unknown = hmimain(h)
    trip, draw, mark = navigation(n)
    if BAD:
        print('\nNot the same code, the display part would stay off:')
        for x in BAD:
            print(' -', x)
        return 1
    short = name.split()[0]
    print('\nEverything found. For the plugin:\n')
    print(f'static const HudCode kHudCode{short.split("-")[-1]}[] = {{')
    for (what, size, _, _), a in zip(CODE, at):
        print(f'    {{0x{a:08x}UL, 0x{size:x}, 0x{fnv(h.get(a, size)):08x}u}},'.ljust(44) + f'/* {what} */')
    print('};')
    print(f'    {{"{short}", kHudCode{short.split("-")[-1]}, 0x{unknown:08x}UL,')
    print('     {%s}},' % ', '.join(f'0x{x:08x}UL' for x in (mark, *trip, draw + 556, draw + 616)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
