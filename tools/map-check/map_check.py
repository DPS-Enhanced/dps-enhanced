#!/usr/bin/env python3
"""Checks map packs against each other before they go on the server.

  map_check.py RESOURCES SERVER_CFG [NEW_PACK_FOLDER ...]

Lists, for the packs server.cfg starts plus any new pack folders given:
  1. files with the same name in two or more packs (the game can only use one of them)
  2. packs with small map pieces on the same spot (over 40 % shared)
  3. textures and models over 32 MB in memory
With new packs given, only what involves those packs is shown. Nothing is changed.
Exits with 1 when a file name is in two packs.
"""
import collections
import os
import re
import struct
import sys
import zlib

KINDS = {'ymap', 'ybn', 'ydr', 'ytd', 'ydd', 'yft', 'ytyp'}
BIG = 32 * 1048576


def started(cfg):
    with open(cfg, errors='replace') as f:
        return set(re.findall(r'^\s*(?:ensure|start)\s+([^\s#]+)', f.read(), re.M))


def packs(root, on):
    for folder, dirs, files in os.walk(root):
        if 'fxmanifest.lua' not in files:
            continue
        dirs[:] = []
        groups = re.findall(r'\[[^/\\]+\]', folder[len(root):])
        name = os.path.basename(folder)
        if name in on or any(g in on for g in groups):
            yield name, folder


def pages(flags):
    """Bytes in memory for one half of a resource, from its header flags."""
    count = ((flags >> 17 & 127) + (flags >> 11 & 63) * 2 + (flags >> 7 & 15) * 4
             + (flags >> 5 & 3) * 8 + (flags >> 4 & 1) * 16)
    return count * (0x2000 << (flags & 15))


def box(data, kind):
    """The space a map piece takes up: x, y, z low then high. None when it cannot be read."""
    try:
        raw = zlib.decompressobj(-15).decompress(data[16:], 20000)
    except zlib.error:
        return None
    if kind == 'ybn':
        if len(raw) < 64:
            return None
        v = struct.unpack_from('<8f', raw, 32)
        found = v[4:7] + v[0:3]
    else:
        found = None
        for at in range(0, min(len(raw) - 64, 4096), 16):
            v = struct.unpack_from('<16f', raw, at)
            a, b, c, d = v[0:3], v[4:7], v[8:11], v[12:15]
            if (all(abs(n) < 17000 for n in a + b + c + d)
                    and all(a[i] <= c[i] <= d[i] <= b[i] for i in range(3)) and d[0] - c[0] > .01):
                found = c + d
                break
    if not found or not all(abs(n) < 17000 for n in found):
        return None
    if max(abs(found[0]), abs(found[1])) < 100:   # built at the map's centre: a shell or a prop
        return None
    return found


def shared(p, q):
    side = [min(p[i + 3], q[i + 3]) - max(p[i], q[i]) for i in range(3)]
    if min(side) <= 0:
        return 0
    return side[0] * side[1] / min((p[3] - p[0]) * (p[4] - p[1]), (q[3] - q[0]) * (q[4] - q[1]))


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    root, cfg, new = sys.argv[1], sys.argv[2], [os.path.abspath(p) for p in sys.argv[3:]]
    todo = dict(packs(root, started(cfg)))
    todo.update({os.path.basename(p): p for p in new})
    fresh = {os.path.basename(p) for p in new}
    names, pieces, big = collections.defaultdict(set), [], []
    for pack, folder in todo.items():
        for here, _, files in os.walk(folder):
            if 'stream' not in here[len(folder):]:
                continue
            for file in files:
                low = file.lower()
                kind = low.rsplit('.', 1)[-1]
                if kind not in KINDS:
                    continue
                names[low].add(pack)
                with open(os.path.join(here, file), 'rb') as f:
                    data = f.read() if kind in ('ymap', 'ybn') else f.read(16)
                if data[:3] != b'RSC' or len(data) < 16:
                    continue
                size = sum(pages(n) for n in struct.unpack('<II', data[8:16]))
                if size > BIG and (not fresh or pack in fresh):
                    big.append((size, pack, file))
                where = box(data, kind) if kind in ('ymap', 'ybn') else None
                if where and 4 < where[3] - where[0] < 250 and 4 < where[4] - where[1] < 250:
                    pieces.append((pack, kind, file, where))

    twice = sorted((n, sorted(p)) for n, p in names.items() if len(p) > 1 and (not fresh or p & fresh))
    print(f'{len(todo)} packs, {len(names)} files\n\nSame file in two packs: {len(twice)}')
    groups = collections.defaultdict(list)
    for name, where in twice:
        groups[' + '.join(where)].append(name)
    for where, found in sorted(groups.items(), key=lambda t: -len(t[1])):
        print(f'  {where}: {len(found)}, such as {", ".join(found[:3])}')

    pairs = collections.defaultdict(list)
    for i, a in enumerate(pieces):
        for b in pieces[i + 1:]:
            if a[0] != b[0] and a[1] == b[1] and (not fresh or {a[0], b[0]} & fresh) and shared(a[3], b[3]) > .4:
                pairs[tuple(sorted((a[0], b[0])))].append(a[3])
    print(f'\nPacks on the same spot: {len(pairs)}')
    for pair, spots in sorted(pairs.items(), key=lambda t: -len(t[1])):
        x, y = (spots[0][0] + spots[0][3]) / 2, (spots[0][1] + spots[0][4]) / 2
        print(f'  {" + ".join(pair)}: {len(spots)} pieces, first at {x:.0f}, {y:.0f}')

    print(f'\nOver 32 MB in memory: {len(big)}')
    for size, pack, file in sorted(big, reverse=True):
        print(f'  {size / 1048576:.0f} MB  {pack}  {file}')
    sys.exit(1 if twice else 0)


if __name__ == '__main__':
    main()
