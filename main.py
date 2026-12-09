import sys
import heapq
from array import array

# Bitset BFS: the whole grid is one big Python int (C-speed bigint ops).
# Bit p = r * C + c is 1 in `open_mask` when the cell is not a wall.

_TRANS = bytes.maketrans(b'.SE#', b'1110')

def solve_one(open_mask, not_first, not_last, C, start_bit, end_bit):
    if start_bit == end_bit:
        return 0
    visited = start_bit
    frontier = start_bit
    steps = 0
    while frontier:
        steps += 1
        if steps == 500 and frontier.bit_count() <= 16:
            return None  # long thin corridor: node search is cheaper
        nxt = ((frontier << 1) & not_first) | ((frontier >> 1) & not_last) | (frontier << C) | (frontier >> C)
        nxt &= open_mask & ~visited
        if nxt & end_bit:
            return steps
        if not nxt:
            return -1
        visited |= nxt
        frontier = nxt
    return -1


def solve_astar(grid, R, C, start, end):
    if start == end:
        return 0
    er, ec = divmod(end, C)
    sr, sc = divmod(start, C)
    dist = array('i', [-1]) * (R * C)
    dist[start] = 0
    heap = [(abs(sr - er) + abs(sc - ec), 0, start)]
    push = heapq.heappush
    pop = heapq.heappop
    WALL = 35
    while heap:
        f, negg, pos = pop(heap)
        g = -negg
        if pos == end:
            return g
        if g != dist[pos]:
            continue
        r, c = divmod(pos, C)
        ng = g + 1
        if r > 0:
            n = pos - C
            if grid[n] != WALL and (dist[n] < 0 or ng < dist[n]):
                dist[n] = ng
                push(heap, (ng + abs(r - 1 - er) + abs(c - ec), -ng, n))
        if r + 1 < R:
            n = pos + C
            if grid[n] != WALL and (dist[n] < 0 or ng < dist[n]):
                dist[n] = ng
                push(heap, (ng + abs(r + 1 - er) + abs(c - ec), -ng, n))
        if c > 0:
            n = pos - 1
            if grid[n] != WALL and (dist[n] < 0 or ng < dist[n]):
                dist[n] = ng
                push(heap, (ng + abs(r - er) + abs(c - 1 - ec), -ng, n))
        if c + 1 < C:
            n = pos + 1
            if grid[n] != WALL and (dist[n] < 0 or ng < dist[n]):
                dist[n] = ng
                push(heap, (ng + abs(r - er) + abs(c + 1 - ec), -ng, n))
    return -1

def solve_data(data: bytes):
    lines = data.split(b'\n')
    idx = 0
    n_lines = len(lines)
    while idx < n_lines and lines[idx].strip() == b'':
        idx += 1
    if idx >= n_lines:
        return ''
    t = int(lines[idx].split()[0]); idx += 1
    out = []
    for _ in range(t):
        while idx < n_lines and lines[idx].strip() == b'':
            idx += 1
        parts = lines[idx].split(); idx += 1
        R, C = int(parts[0]), int(parts[1])
        open_mask = 0
        grid = bytearray()
        start_bit = end_bit = 0
        for r in range(R):
            row = lines[idx].strip(); idx += 1
            if len(row) < C:
                row = row + b'.' * (C - len(row))
            elif len(row) > C:
                row = row[:C]
            s = row.find(b'S')
            if s != -1:
                start_bit = 1 << (r * C + s)
            e = row.find(b'E')
            if e != -1:
                end_bit = 1 << (r * C + e)
            grid.extend(row)
            bits = row.translate(_TRANS)[::-1]
            open_mask |= int(bits, 2) << (r * C)
        total = R * C
        # column masks, built by repeating the one-row pattern
        rep = ((1 << total) - 1) // ((1 << C) - 1)
        not_first = ((1 << C) - 2) * rep
        not_last = (((1 << C) - 1) - (1 << (C - 1))) * rep
        ans = solve_one(open_mask, not_first, not_last, C, start_bit, end_bit)
        if ans is None:
            ans = solve_astar(grid, R, C, start_bit.bit_length() - 1, end_bit.bit_length() - 1)
        out.append(str(ans))
    return '\n'.join(out) + ('\n' if out else '')

def main():
    data = sys.stdin.buffer.read()
    if data.strip():
        sys.stdout.write(solve_data(data))
        return
    import os
    if os.path.isdir('/input'):
        os.makedirs('/output', exist_ok=True)
        for name in sorted(os.listdir('/input')):
            if name.endswith('.in'):
                with open(os.path.join('/input', name), 'rb') as f:
                    d = f.read()
                with open(os.path.join('/output', name[:-3] + '.out'), 'w') as f:
                    f.write(solve_data(d))

if __name__ == '__main__':
    main()
