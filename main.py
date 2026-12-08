#!/usr/bin/env python3
"""Sudoku Blitz solver: main.py at the repository root.

Run by the grader as `python3 -P -s main.py`. It reads one case batch
from /input/<id>.in and writes its solutions to /output/<id>.out.
Standard input is closed and standard output is not read.

Local test hook (grader never uses it): `python3 main.py <in> <out>`
reads that input file and writes that output file instead.

Method: 9-bit candidate masks, queue-driven naked-single propagation,
hidden singles in every row, column and box, then a guess on the
most-constrained cell.
Repeated puzzles in a batch are memoised, and already-complete
grids are returned as-is.

Standard library only. No network. No threads. No clock reads.
"""
import glob
import os
import sys

FULL = 0x3FE  # bits 1..9


def _peers():
    peers = []
    for i in range(81):
        r, c = divmod(i, 9)
        s = set()
        for k in range(9):
            s.add(r * 9 + k)
            s.add(k * 9 + c)
        br, bc = (r // 3) * 3, (c // 3) * 3
        for dr in range(3):
            for dc in range(3):
                s.add((br + dr) * 9 + bc + dc)
        s.discard(i)
        peers.append(tuple(s))
    return peers


PEERS = _peers()

UNITS = []
for _r in range(9):
    UNITS.append(tuple(_r * 9 + _c for _c in range(9)))
for _c in range(9):
    UNITS.append(tuple(_r * 9 + _c for _r in range(9)))
for _br in range(3):
    for _bc in range(3):
        UNITS.append(tuple((_br * 3 + _dr) * 9 + _bc * 3 + _dc
                           for _dr in range(3) for _dc in range(3)))


def _solve(grid, memo):
    """grid: 81-char string, digits or '.'. Returns solved 81-char string."""
    if grid in memo:
        return memo[grid]
    if '.' not in grid:
        memo[grid] = grid
        return grid
    cells = [0] * 81
    row = [0] * 9
    col = [0] * 9
    box = [0] * 9
    cand = [FULL] * 81
    for i, ch in enumerate(grid):
        if ch != '.':
            d = ord(ch) - 48
            bit = 1 << d
            r, c = divmod(i, 9)
            cells[i] = d
            row[r] |= bit
            col[c] |= bit
            box[(r // 3) * 3 + c // 3] |= bit
            cand[i] = 0
    for i in range(81):
        if not cells[i]:
            r, c = divmod(i, 9)
            cand[i] = FULL & ~(row[r] | col[c] | box[(r // 3) * 3 + c // 3])
            if cand[i] == 0:
                memo[grid] = None
                return None

    def assign(i, d, queue):
        bit = 1 << d
        r, c = divmod(i, 9)
        cells[i] = d
        cand[i] = 0
        row[r] |= bit
        col[c] |= bit
        box[(r // 3) * 3 + c // 3] |= bit
        for p in PEERS[i]:
            if cells[p] or not (cand[p] & bit):
                continue
            cand[p] &= ~bit
            if cand[p] == 0:
                return False
            if cand[p] & (cand[p] - 1) == 0:
                queue.append(p)
        return True

    def propagate(queue=None):
        if queue is None:
            queue = [i for i in range(81)
                     if not cells[i] and cand[i]
                     and not (cand[i] & (cand[i] - 1))]
        while True:
            while queue:
                i = queue.pop()
                if cells[i]:
                    continue
                c = cand[i]
                if c == 0:
                    return False
                if c & (c - 1):
                    continue
                if not assign(i, c.bit_length() - 1, queue):
                    return False
            found = False
            for u in range(27):
                unit = UNITS[u]
                for d in range(1, 10):
                    bit = 1 << d
                    if u < 9:
                        placed = row[u]
                    elif u < 18:
                        placed = col[u - 9]
                    else:
                        placed = box[u - 18]
                    if placed & bit:
                        continue
                    spot = -1
                    n = 0
                    for i in unit:
                        if not cells[i] and (cand[i] & bit):
                            spot = i
                            n += 1
                            if n > 1:
                                break
                    if n == 0:
                        return False
                    if n == 1:
                        if not assign(spot, d, queue):
                            return False
                        found = True
            if not found:
                return True

    def search():
        best = -1
        best_cand = 0
        best_n = 10
        for i in range(81):
            if cells[i]:
                continue
            n = cand[i].bit_count()
            if n == 0:
                return False
            if n < best_n:
                best_n = n
                best = i
                best_cand = cand[i]
                if n == 1:
                    break
        if best == -1:
            return True
        saved = (cells[:], cand[:], row[:], col[:], box[:])
        c = best_cand
        while c:
            bit = c & -c
            c -= bit
            cells[:], cand[:], row[:], col[:], box[:] = saved
            queue = []
            if (assign(best, bit.bit_length() - 1, queue)
                    and propagate(queue) and search()):
                return True
        cells[:], cand[:], row[:], col[:], box[:] = saved
        return False

    if not propagate():
        memo[grid] = None
        return None
    if not search():
        memo[grid] = None
        return None
    solved = ''.join(chr(48 + d) for d in cells)
    memo[grid] = solved
    return solved


def solve_batch(text):
    lines = text.splitlines()
    t = int(lines[0])
    memo = {}
    out = []
    for k in range(t):
        out.append(_solve(lines[1 + k].strip(), memo))
    return '\n'.join(out) + '\n'


def main():
    if len(sys.argv) >= 3:
        in_path, out_path = sys.argv[1], sys.argv[2]
    else:
        ins = sorted(glob.glob('/input/*.in'))
        in_path = ins[0]
        name = os.path.basename(in_path)[:-3]
        out_path = '/output/%s.out' % name
        os.makedirs('/output', exist_ok=True)
    with open(in_path, 'r') as f:
        text = f.read()
    result = solve_batch(text)
    with open(out_path, 'w') as f:
        f.write(result)


if __name__ == '__main__':
    main()
