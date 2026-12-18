#!/usr/bin/env python3
"""Vehicle registry for a Qbox server.

Runs before the game server starts. It reads the vehicle data files of every resource that
server.cfg switches on and brings qbx_core/shared/vehicles.lua in line with them:

  * a vehicle a running pack adds, with a model file, and no line yet -> a line is added
    (name, brand, type and category from the pack's own data; price 0 until someone prices it)
  * an add-on line whose vehicle no running pack has -> the line is taken out and parked,
    and comes back unchanged (price included) when the pack runs again
  * stock game vehicles and every line that stays are left exactly as they are

Nothing is written unless the new file passes a Lua syntax check. The old file is only
replaced at the very end.

  vehicle_registry.py --server-data /opt/fivem/server-data [--out FILE] [--state DIR] [--dry-run]
"""
import argparse
import datetime
import json
import os
import re
import subprocess
import sys
import tempfile

SECTION = 'DPS add-on vehicles'          # everything under this heading is the add-on section
LINE = re.compile(r"^\s{4}(?:\[')?([A-Za-z0-9_]+)(?:'\])?\s*=\s*\{\s*name\s*=.*\},?\s*$")
MODEL_OK = re.compile(r'^[a-z0-9_]{1,40}$')
MAX_REMOVE_SHARE = 0.25                  # more than this share of add-on lines going at once is treated as a fault

TYPES = {
    'CAR': 'automobile', 'QUADBIKE': 'automobile', 'SUBMARINECAR': 'automobile',
    'AMPHIBIOUS_AUTOMOBILE': 'automobile', 'AMPHIBIOUS_QUADBIKE': 'automobile',
    'BIKE': 'bike', 'BICYCLE': 'bike', 'BOAT': 'boat', 'HELI': 'heli', 'BLIMP': 'heli',
    'PLANE': 'plane', 'SUBMARINE': 'submarine', 'TRAILER': 'trailer', 'TRAIN': 'train',
}
CLASSES = {
    'VC_COMPACT': 'compacts', 'VC_SEDAN': 'sedans', 'VC_SUV': 'suvs', 'VC_COUPE': 'coupes',
    'VC_MUSCLE': 'muscle', 'VC_SPORT_CLASSIC': 'sportsclassics', 'VC_SPORT': 'sports',
    'VC_SUPER': 'super', 'VC_MOTORCYCLE': 'motorcycles', 'VC_OFF_ROAD': 'offroad',
    'VC_INDUSTRIAL': 'industrial', 'VC_UTILITY': 'utility', 'VC_VAN': 'vans', 'VC_CYCLE': 'cycles',
    'VC_BOAT': 'boats', 'VC_HELICOPTER': 'helicopters', 'VC_PLANE': 'planes',
    'VC_SERVICE': 'service', 'VC_EMERGENCY': 'emergency', 'VC_MILITARY': 'military',
    'VC_COMMERCIAL': 'commercial', 'VC_RAIL': 'trains', 'VC_OPEN_WHEEL': 'openwheel',
}


def read_text(path):
    with open(path, 'rb') as f:
        raw = f.read()
    if raw[:2] in (b'\xff\xfe', b'\xfe\xff') or raw.count(b'\x00') > len(raw) // 4:
        return raw.decode('utf-16', errors='replace')
    return raw.decode('utf-8-sig', errors='replace')


def ensured(server_data, cfg_name='server.cfg', seen=None):
    """Names server.cfg switches on: plain resource names and [folder] names. Follows exec lines."""
    seen = seen if seen is not None else set()
    names, folders = set(), set()
    path = os.path.join(server_data, cfg_name)
    if path in seen or not os.path.isfile(path):
        return names, folders
    seen.add(path)
    for line in read_text(path).splitlines():
        m = re.match(r'^\s*(ensure|start|exec)\s+"?([^"\s#]+)"?', line)
        if not m:
            continue
        verb, what = m.group(1), m.group(2)
        if verb == 'exec':
            n, f = ensured(server_data, what, seen)
            names |= n
            folders |= f
        elif what.startswith('[') and what.endswith(']'):
            folders.add(what)
        else:
            names.add(what)
    return names, folders


def running_resources(server_data):
    """Folder path of every resource that is switched on."""
    names, folders = ensured(server_data)
    root = os.path.join(server_data, 'resources')
    out = []
    for cur, dirs, files in os.walk(root):
        if 'fxmanifest.lua' in files or '__resource.lua' in files:
            parts = os.path.relpath(cur, root).split(os.sep)
            if parts[-1] in names or any(p in folders for p in parts[:-1]):
                out.append(cur)
            dirs[:] = []          # a resource does not hold other resources
    return out


def tag(block, name):
    m = re.search(r'<%s>\s*([^<]*?)\s*</%s>' % (name, name), block, re.I)
    return m.group(1) if m else ''


def scan(resource):
    """Vehicles one resource adds: model -> facts. Also the model files it streams and its text labels."""
    found, model_files, labels = {}, set(), {}
    for cur, _dirs, files in os.walk(resource):
        for fn in files:
            low = fn.lower()
            full = os.path.join(cur, fn)
            if low.endswith('.yft') and not low.endswith('_hi.yft'):
                model_files.add(low[:-4])
            elif low.endswith('.meta') and 'vehicles' in low:
                text = read_text(full)
                parts = re.split(r'(?i)(?=<modelName>)', text)
                for part in parts[1:]:
                    model = tag(part, 'modelName').lower()
                    if not MODEL_OK.match(model):
                        continue
                    found[model] = {
                        'game': tag(part, 'gameName'),
                        'make': tag(part, 'vehicleMakeName'),
                        'type': (re.search(r'<type>\s*VEHICLE_TYPE_([A-Z_]+)\s*</type>', part) or [None, ''])[1],
                        'cls': tag(part, 'vehicleClass'),
                    }
            elif low.endswith('.lua'):
                try:
                    text = read_text(full)
                except OSError:
                    continue
                if 'AddTextEntry' in text:
                    for _q, key, q2, val in re.findall(r"AddTextEntry\(\s*(['\"])([^'\"]+)\1\s*,\s*(['\"])((?:\\.|(?!\3)[^\\\n])*)\3", text):
                        labels[key.upper()] = re.sub(r'\\(.)', r'\1', val)
    return found, model_files, labels


def lua_str(s):
    return "'" + s.replace('\\', '\\\\').replace("'", "\\'") + "'"


def new_line(model, facts, labels):
    name = labels.get(facts['game'].upper()) or facts['game'] or model
    brand = labels.get(facts['make'].upper()) or facts['make']
    kind = TYPES.get(facts['type'], 'automobile')
    category = CLASSES.get(facts['cls'], 'sedans')
    key = "['%s']" % model if model[0].isdigit() else model
    return "    %s = { name = %s, brand = %s, model = %s, price = 0, category = %s, type = %s, hash = `%s` }," % (
        key, lua_str(name), lua_str(brand), lua_str(model), lua_str(category), lua_str(kind), model)


def lua_ok(text):
    """The file with its hash literals swapped for numbers must load as Lua."""
    probe = re.sub(r'`[^`\n]*`', '0', text)
    with tempfile.NamedTemporaryFile('w', suffix='.lua', delete=False, encoding='utf-8') as f:
        f.write(probe)
        tmp = f.name
    try:
        for exe in ('luac5.4', 'luac'):
            try:
                r = subprocess.run([exe, '-p', tmp], capture_output=True, text=True)
                return r.returncode == 0, r.stderr.strip()
            except FileNotFoundError:
                continue
        return False, 'no luac found to check the file'
    finally:
        os.unlink(tmp)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--server-data', required=True)
    ap.add_argument('--out', help='write here in place of the live vehicles.lua')
    ap.add_argument('--state', help='folder for parked lines, the block list and the report')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()

    live = None
    for cur, _d, files in os.walk(os.path.join(a.server_data, 'resources')):
        if cur.endswith(os.path.join('qbx_core', 'shared')) and 'vehicles.lua' in files:
            live = os.path.join(cur, 'vehicles.lua')
            break
    if not live:
        print('registry: qbx_core/shared/vehicles.lua not found, nothing done')
        return 0
    state = a.state or os.path.join(os.path.dirname(os.path.abspath(__file__)), 'state')
    os.makedirs(state, exist_ok=True)
    parked_path = os.path.join(state, 'parked.json')
    blocked_path = os.path.join(state, 'blocked.txt')
    parked = json.load(open(parked_path, encoding='utf-8')) if os.path.isfile(parked_path) else {}
    blocked = set()
    if os.path.isfile(blocked_path):
        blocked = {l.strip().lower() for l in open(blocked_path, encoding='utf-8') if l.strip() and not l.startswith('#')}

    # What the running packs really have.
    have, files_all, labels, source = {}, set(), {}, {}
    for res in running_resources(a.server_data):
        found, model_files, lab = scan(res)
        labels.update(lab)
        files_all |= model_files
        for model, facts in found.items():
            if model in model_files:
                have[model] = facts
                source[model] = os.path.basename(res)

    text = read_text(live)
    lines = text.split('\n')
    start = next((i for i, l in enumerate(lines) if SECTION in l), None)
    if start is None:
        print('registry: the "%s" heading is not in vehicles.lua, nothing done' % SECTION)
        return 0

    # Every model the file already has (any form of line), and the add-on lines by model.
    listed, addon, in_comment, comment_lines = set(), {}, False, {}
    for i, l in enumerate(lines):
        if '--[[' in l:
            in_comment = True
        m = LINE.match(l)
        key = re.match(r"^\s{4}\[?[`'\"]?([A-Za-z0-9_]+)[`'\"]?\]?\s*=\s*\{", l)
        if in_comment:
            if m:
                comment_lines[m.group(1).lower()] = l
        else:
            if key:
                listed.add(key.group(1).lower())
            if m and i > start:
                addon[m.group(1).lower()] = i
        if ']]' in l:
            in_comment = False

    remove = sorted(m for m in addon if m not in have and m not in files_all)
    add = sorted(m for m in have if m not in listed and m not in blocked)
    skipped_blocked = sorted(m for m in have if m in blocked and m not in listed)
    if addon and len(remove) > len(addon) * MAX_REMOVE_SHARE:
        print('registry: %d of %d add-on lines would go at once. That looks like a fault, nothing done.' % (len(remove), len(addon)))
        return 0

    for m in remove:
        parked[m] = lines[addon[m]]
    drop = {addon[m] for m in remove}
    kept = [l for i, l in enumerate(lines) if i not in drop]

    new_lines, restored = [], []
    for m in add:
        old = parked.pop(m, None) or comment_lines.get(m)
        if old:
            restored.append(m)
            new_lines.append(old)
        else:
            new_lines.append(new_line(m, have[m], labels))
    if new_lines:
        # New lines go at the end of the add-on section: before a switched-off block if there is
        # one after the heading, else before the table's closing brace.
        s2 = next(i for i, l in enumerate(kept) if SECTION in l)
        at = next((i for i in range(s2, len(kept)) if '--[[' in kept[i]), None)
        if at is None:
            at = max(i for i, l in enumerate(kept) if l.strip() == '}')
        else:
            while at > 0 and kept[at - 1].strip().startswith('--'):
                at -= 1
        kept[at:at] = new_lines + ['']

    out_text = '\n'.join(kept)
    need_price = []
    for l in kept[next(i for i, x in enumerate(kept) if SECTION in x):]:
        m = LINE.match(l)
        if m and re.search(r'price\s*=\s*0\s*,', l) and "category = 'emergency'" not in l:
            need_price.append(m.group(1).lower())

    stamp = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
    report = ['vehicle registry, %s' % stamp,
              'running packs add %d vehicles with a model file' % len(have),
              'added %d: %s' % (len(add), ' '.join('%s(%s)' % (m, source[m]) for m in add) or '-'),
              'of those, brought back with their old line: %d: %s' % (len(restored), ' '.join(restored) or '-'),
              'removed and parked %d: %s' % (len(remove), ' '.join(remove) or '-'),
              'left out, on the block list: %d: %s' % (len(skipped_blocked), ' '.join(skipped_blocked) or '-'),
              'price 0, not emergency (needs a price): %d: %s' % (len(need_price), ' '.join(sorted(need_price)) or '-')]

    changed = bool(add or remove)
    if changed:
        ok, err = lua_ok(out_text)
        if not ok:
            print('registry: the new file does not load as Lua (%s). The old file is untouched.' % err)
            return 0
    target = a.out or live
    if a.dry_run:
        report.append('dry run: nothing written')
    elif changed or a.out:
        tmp = target + '.new'
        with open(tmp, 'w', encoding='utf-8', newline='') as f:
            f.write(out_text)
        os.replace(tmp, target)
        with open(parked_path, 'w', encoding='utf-8') as f:
            json.dump(parked, f, indent=1, sort_keys=True)
        report.append('written: %s' % target)
    else:
        report.append('no change')
    with open(os.path.join(state, 'last-report.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(report) + '\n')
    print('registry: added %d, removed %d, blocked %d, need a price %d%s' % (
        len(add), len(remove), len(skipped_blocked), len(need_price), '' if changed else ' (no change)'))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except Exception as e:      # the game server must still start if this tool has a fault
        print('registry: stopped on a fault, nothing written: %r' % (e,))
        sys.exit(0)
