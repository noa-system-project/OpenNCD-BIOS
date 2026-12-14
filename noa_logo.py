# SPDX-License-Identifier: Zlib
# Copyright (c) 2026 NOA System
"""NOA System fork: loading-screen logo and gauge from assets/noa/.

This file is code under the zlib License like the rest of the BIOS.  The
artwork it reads (assets/noa/) is not; see assets/noa/README.md.  Without
that folder the build makes the plain OpenNCD loading screen.

Inputs (16-colour indexed PNG, standard library only):
  noa-loading-soft.png  logo, 96 x 64 (12 x 8 tiles)
  noa-gauge.png         gauge parts, 8 x 8 tiles in a row (part 0, 1, ...)
  noa-gauge.csv         33 rows (progress 0..32) of 18 part numbers
All three must use the same palette; it becomes the loading-screen palette.
"""
import csv, os, struct, zlib
from font import tile_from_pixels

ROOT = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(ROOT, 'assets', 'noa')
LOGO, GAUGE, TABLE = 'noa-loading-soft.png', 'noa-gauge.png', 'noa-gauge.csv'
LOGO_W, LOGO_H = 12, 8              # tiles; the layout in bios.s expects these
BAR_LEN, BAR_STEPS = 18, 33
FIRST_TILE = 0x60                   # after the text tiles 0x00-0x5F
MAX_TILES = 0x60                    # fix tiles 0x60-0xBF at most
BLANK_TILE = 0x20                   # the text-layer space

def read_png(path):
    """16-colour indexed PNG -> (width, height, rows of colour indexes, palette)"""
    d = open(path, 'rb').read()
    assert d[:8] == b'\x89PNG\r\n\x1a\n', path + ': not a PNG'
    p, idat, pal = 8, b'', None
    while p < len(d):
        n, = struct.unpack('>I', d[p:p+4]); t = d[p+4:p+8]; c = d[p+8:p+8+n]; p += 12 + n
        if t == b'IHDR':
            w, h, depth, ctype, _, _, inter = struct.unpack('>IIBBBBB', c)
        elif t == b'PLTE':
            pal = [tuple(c[i:i+3]) for i in range(0, len(c), 3)]
        elif t == b'IDAT':
            idat += c
    assert ctype == 3 and depth in (1, 2, 4, 8) and inter == 0, path + ': needs an indexed, non-interlaced PNG'
    assert pal and len(pal) <= 16, path + ': needs a palette of 16 colours or fewer'
    raw = zlib.decompress(idat); stride = (w * depth + 7) // 8
    rows, prev, i = [], bytearray(stride), 0
    for _ in range(h):
        f = raw[i]; line = bytearray(raw[i+1:i+1+stride]); i += 1 + stride
        for x in range(stride):
            a = line[x-1] if x else 0; b = prev[x]; c = prev[x-1] if x else 0
            if f == 1: line[x] = (line[x] + a) & 255
            elif f == 2: line[x] = (line[x] + b) & 255
            elif f == 3: line[x] = (line[x] + (a + b) // 2) & 255
            elif f == 4:
                q = a + b - c; pa, pb, pc = abs(q - a), abs(q - b), abs(q - c)
                line[x] = (line[x] + (a if pa <= pb and pa <= pc else b if pb <= pc else c)) & 255
            else:
                assert f == 0, path + ': bad filter'
        rows.append([(line[x*depth//8] >> (8 - depth - x*depth % 8)) & ((1 << depth) - 1) for x in range(w)])
        prev = line
    return w, h, rows, pal + [(0, 0, 0)] * (16 - len(pal))

def tiles_of(path, tw, th):
    w, h, rows, pal = read_png(path)
    assert (w, h) == (tw * 8, th * 8), '%s: must be %d x %d' % (path, tw * 8, th * 8)
    out = []
    for ty in range(th):
        for tx in range(tw):
            out.append(tuple(tuple(rows[ty*8+y][tx*8:tx*8+8]) for y in range(8)))
    return out, pal

def neogeo_colour(rgb):
    """8-bit RGB -> NeoGeo colour word; each channel must be an exact 5-bit level"""
    word = 0
    for ch, v in zip((0, 1, 2), rgb):
        c5 = (v * 31 + 127) // 255
        # paint programs widen 5 bits to 8 either by rounding or by bit copy
        assert v in ((c5 * 255 + 15) // 31, (c5 << 3) | (c5 >> 2)), \
            'colour %02X%02X%02X is not an exact NeoGeo level' % rgb
        word |= (c5 & 1) << (14 - ch) | (c5 >> 1) << (8 - 4 * ch)
    return word

def make_noa_logo():
    """-> None without assets/noa, else a dict for build.py"""
    if not os.path.isdir(ASSETS):
        return None
    logo, pal = tiles_of(os.path.join(ASSETS, LOGO), LOGO_W, LOGO_H)
    gw, gh, _, _ = read_png(os.path.join(ASSETS, GAUGE))
    assert gh == 8 and gw % 8 == 0, GAUGE + ': must be one row of 8 x 8 tiles'
    parts, gpal = tiles_of(os.path.join(ASSETS, GAUGE), gw // 8, 1)
    assert gpal == pal, GAUGE + ': palette differs from ' + LOGO
    with open(os.path.join(ASSETS, TABLE), newline='') as f:
        table = [[int(v) for v in row] for row in csv.reader(f) if row]
    assert len(table) == BAR_STEPS and all(len(r) == BAR_LEN for r in table), TABLE + ': must be 33 rows of 18'
    assert all(0 <= v < len(parts) for r in table for v in r), TABLE + ': part number out of range'

    blank = tuple((0,) * 8 for _ in range(8))
    codes, tiles = {blank: BLANK_TILE}, []
    def code(t):
        if t not in codes:
            codes[t] = FIRST_TILE + len(tiles); tiles.append(t)
        return codes[t]
    logo_map = [code(t) for t in logo]
    part_codes = [code(t) for t in parts]
    assert len(tiles) <= MAX_TILES, 'logo and gauge need %d tiles, at most %d fit' % (len(tiles), MAX_TILES)

    palette = [0x8000] + [neogeo_colour(c) for c in pal[1:]]
    return {
        'ntiles': len(tiles),
        'palette': palette,
        'tiles': b''.join(tile_from_pixels([list(r) for r in t]) for t in tiles),
        'map': bytes(logo_map),
        'gauge': bytes(part_codes[v] for r in table for v in r),
    }

def write_include(data, path):
    def rows(b, n):
        return ''.join('        .byte   %s\n' % ','.join('0x%02X' % v for v in b[i:i+n]) for i in range(0, len(b), n))
    with open(path, 'w') as f:
        f.write('| generated by build.py from assets/noa (noa_logo.py), do not edit\n')
        f.write('        .balign 2\nnoa_palette:\n')
        f.write('        .word   %s\n' % ','.join('0x%04X' % v for v in data['palette']))
        f.write('noa_tiles:\n' + rows(data['tiles'], 16))
        f.write('noa_map:\n' + rows(data['map'], LOGO_W))
        f.write('noa_gauge:\n' + rows(data['gauge'], BAR_LEN))
        f.write('        .balign 2\n')

if __name__ == '__main__':
    d = make_noa_logo()
    print('no assets' if d is None else '%d tiles' % d['ntiles'])
