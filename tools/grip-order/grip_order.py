#!/usr/bin/env python3
"""Puts reversed tyre grip numbers in vehicle packs the right way round.

In handling.meta, fTractionCurveMax is the grip in normal driving and fTractionCurveMin the grip
while sliding. Some packs have the sliding number higher, so the vehicle grips more once it slides.
This swaps the two, only where the sliding number is the higher one. Nothing else is touched.

  grip_order.py FOLDER [--write]

Without --write it only lists what it would change. With it, each file is kept as FILE.before-grip.
"""
import os
import re
import shutil
import sys

GRIP = re.compile(rb'(<fTractionCurve(Max|Min)\s+value=")([^"]*)(")')
NAME = re.compile(rb'<handlingName>([^<]*)')


def fix(data):
    parts = re.split(rb'(?=<Item type="CHandlingData">)', data)
    changed = []
    for i, part in enumerate(parts):
        found = GRIP.findall(part)
        grip = {which: value for _, which, value, _ in found}
        if len(found) != 2 or len(grip) != 2:
            continue
        try:
            peak, sliding = float(grip[b'Max']), float(grip[b'Min'])
        except ValueError:
            continue
        if sliding <= peak:
            continue
        parts[i] = GRIP.sub(lambda m: m[1] + grip[b'Min' if m[2] == b'Max' else b'Max'] + m[4], part)
        name = NAME.search(part)
        changed.append((name[1].decode(errors='replace') if name else '?', sliding, peak))
    return b''.join(parts), changed


def main():
    args = [a for a in sys.argv[1:] if a != '--write']
    if len(args) != 1 or not os.path.isdir(args[0]):
        sys.exit(__doc__)
    write, total = '--write' in sys.argv, 0
    for folder, _, files in os.walk(args[0]):
        for file in files:
            if not file.endswith('.meta'):
                continue
            path = os.path.join(folder, file)
            with open(path, 'rb') as f:
                data = f.read()
            if b'CHandlingData' not in data:
                continue
            new, changed = fix(data)
            if not changed:
                continue
            if write:
                if not os.path.exists(path + '.before-grip'):
                    shutil.copy2(path, path + '.before-grip')
                with open(path, 'r+b') as f:
                    f.write(new)
                    f.truncate()
            for name, peak, sliding in changed:
                total += 1
                print(f'{name}: {peak:.2f} normal, {sliding:.2f} sliding')
    print(f'{total} vehicles {"changed" if write else "to change"}')


if __name__ == '__main__':
    main()
