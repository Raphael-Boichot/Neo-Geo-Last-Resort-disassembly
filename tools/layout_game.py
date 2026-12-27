"""Record kinds of Last Resort for symbols/data_layout.csv (see tools/layout.py): the public methods of Records.

pictures     sprite pictures: a word (high byte = first tile, high part; low byte = number of blocks), then for each block
             width and height in tiles, y, x, and the tiles column by column (bits 15-14 = flips)
texts [n]    texts of the fix layer closed by $FF; n = 2 when a text starts with its column and its line. $0D starts a new line and
             is followed by one byte
mixed ROW    rows of cells where a `p` that holds no ROM address ($FFFFFFFF ends most lists) is written as a number
"""
import re

LINE = 40       # longest piece of text on a source line


class Records:

    def pictures(self, a, end, _):
        while a < end:
            first = True
            blocks = self.rom[a + 1]
            a += 2
            for n in range(blocks):
                tiles = self.rom[a] * self.rom[a + 1]
                size = f'{self.rom[a]} x {self.rom[a + 1]} tiles'
                yield ('w' if first else '') + 'bbWW', size + (f', {blocks} blocks' if first and blocks > 1 else '')
                first = False
                a += 6
                while tiles:
                    k = min(tiles, 16)
                    yield 'w' * k, ''
                    a += 2 * k
                    tiles -= k

    def texts(self, a, end, row):
        lead = int((row.split() + ['0'])[1])
        while a < end:
            if self.rom[a] == 0xFF:              # fills up to an even address, or an empty text
                yield 'b', ''
                a += 1
                continue
            cells = 'b' * lead
            a += lead
            while a < end:
                v = self.rom[a]
                a += 1
                if v == 0xFF:
                    cells += 'b'
                    break
                if v == 0x0D and a < end and lead == 0:
                    cells += 'bb'
                    a += 1
                    yield cells, ''
                    cells = ''
                    continue
                cells += 't' if 0x20 <= v < 0x7F and v not in (0x22, 0x5C) else 'b'
                if len(cells) >= LINE:
                    yield cells, ''
                    cells = ''
            if cells:
                yield cells, ''

    def mixed(self, a, end, row):
        sizes = {'t': 1, 'b': 1, 'B': 1, 'w': 2, 'W': 2, 'l': 4, 'p': 4}
        pattern = ''.join(c * int(n or 1) for n, c in re.findall(r'(\d*)([a-zA-Z])', row.split(' ', 1)[1]))
        while a < end:
            cells = ''
            for c in pattern:
                if a >= end:
                    break
                if c == 'p' and not 0x200 <= int.from_bytes(self.rom[a:a + 4], 'big') < len(self.rom):
                    c = 'l'
                cells += c
                a += sizes[c]
            yield cells, ''
