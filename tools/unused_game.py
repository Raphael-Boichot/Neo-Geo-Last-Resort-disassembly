"""Last Resort: the picture records that nothing in the program points to, for unused_sheets.py (make unused).

A record holds the tiles and their places, so the layout is certain. It holds no palette: the ones below were chosen from used tiles beside them.
Record: tile number x 256 (byte), number of blocks (byte); for each block width and height (bytes), y and x (words), then the tiles column by column:
low 14 bits the tile, bit 14 flips it from left to right, bit 15 upside down.
"""
import struct

SET1, SET2 = 0x4DCDC, 0x4FCDC                  # Palette_Set1 (stages 1 and 2), Palette_Set2 (stages 3 to 5)
WIDE = 960

# name, first and last record, palette set, palette number
GROUPS = [
    ('tiny pictures', 0x35644, 0x356D0, SET1, 0x10),
    ('flashes, rings and small shots', 0x397DC, 0x3998E, SET2, 0xB3),
    ('round machine part turning', 0x3CE60, 0x3D050, SET1, 0x54),
    ('low burst that settles, 3 series of 12', 0x3E8A0, 0x3EA88, SET1, 0x3D),
    ('splash of water or explosion', 0x41F64, 0x420C4, SET1, 0x6E),
    ('sparks, single tiles', 0x48192, 0x48364, SET1, 0x7A),
    ('sparks in pairs and wheels', 0x4836E, 0x485A4, SET1, 0x7A),
    ('panel with rounded corners', 0x485E4, 0x485E4, SET1, 0x78),
]


def record(rom, at):
    """[(x, y, tile, flip h, flip v)] in pixels from the top left corner, and the address after the record"""
    high, blocks = rom[at], rom[at + 1]
    at += 2
    out = []
    for _ in range(blocks):
        w, h, y, x = struct.unpack('>BBhh', rom[at:at + 6])
        at += 6
        for k in range(w * h):
            v = rom[at] << 8 | rom[at + 1]
            at += 2
            out.append((x + k // h * 16, -y + k % h * 16, (v & 0x3FFF) + (high << 8), bool(v & 0x4000), bool(v & 0x8000)))
    left, top = min(c[0] for c in out), min(c[1] for c in out)
    return [(x - left, y - top, *rest) for x, y, *rest in out], at


def pictures(rom):
    words = {rom[a:a + 4] for a in range(0, len(rom) - 3, 2)}
    for name, at, last, base, number in GROUPS:
        palette, cells, x, y, line = base + 32 * number, [], 0, 0, 0
        while at <= last:
            start = at
            picture, at = record(rom, at)
            if struct.pack('>I', start) in words:            # something points to this one: used
                continue
            w, h = max(c[0] for c in picture) + 16, max(c[1] for c in picture) + 16
            if x and x + w > WIDE:
                x, y, line = 0, y + line + 8, 0
            cells += [(x + cx, y + cy, t, fh, fv, palette) for cx, cy, t, fh, fv in picture]
            x, line = x + w + 8, max(line, h)
        yield {'name': name, 'tag': 'C', 'palette': f'{palette:06X}', 'palette_tag': '?'}, cells
