# Vehicle registry

Keeps `qbx_core/shared/vehicles.lua` in line with the vehicle packs that are really running.
Add a pack or take one out, restart the server, and the list follows. No hand edits.

It runs once, right before the game server starts, and takes under a second.

## What it does

| Case | What happens |
|---|---|
| A running pack adds a vehicle that has a model file and no line yet | A line is added. Name, brand, type and category come from the pack's own data. Price is 0 until you price it, which keeps it out of the dealership. A name that starts with a digit, like `2vd_fdalamo`, is written as `['2vd_fdalamo']` so the file still loads. |
| An add-on line whose vehicle no running pack has | The line is taken out and parked. |
| A parked vehicle's pack runs again | Its old line comes back unchanged, price included. |
| Stock game vehicles, and every line that stays | Left exactly as they are. |
| A vehicle on the block list | Never added. |

A vehicle counts as real only when a running pack has both its data (`vehicles.meta`) and its
model file (`<model>.yft`). A pack that lists a vehicle in its data but ships no model for it
does not get a line.

## Safety

- The new file must pass a Lua syntax check (`luac5.4 -p`) before it replaces the old one.
- If more than a quarter of the add-on lines would go at once, it treats that as a fault and changes nothing.
- Any fault in the tool itself ends with nothing written. The game server still starts.

## What it needs

- Python 3 and `luac5.4` on the server.
- In `vehicles.lua`, a comment line that contains `DPS add-on vehicles`. Everything under that
  line is the add-on section. Lines there are one per vehicle:
  ```lua
      model = { name = '...', brand = '...', model = '...', price = 0, category = '...', type = '...', hash = `model` },
  ```
- Write access to `vehicles.lua` for the user the game server runs as.

## Install

1. Copy `vehicle_registry.py` to the server, for example `/opt/fivem/tools/vehicle-registry/`.
2. Run it before the server starts. With systemd, a drop-in for the server's service:
   ```ini
   [Service]
   ExecStartPre=-/usr/bin/python3 /opt/fivem/tools/vehicle-registry/vehicle_registry.py --server-data /opt/fivem/server-data
   ```
   The `-` lets the server start even if the tool fails. Then `systemctl daemon-reload`.

## Options

| Option | What it does |
|---|---|
| `--server-data DIR` | The folder with `server.cfg` and `resources`. Required. |
| `--out FILE` | Write the result here and leave the live file alone. For a test on a copy. |
| `--state DIR` | Where the parked lines, block list and report live. Default: `state` beside the script. |
| `--dry-run` | Work everything out, write the report, change nothing else. |

## Files in the state folder

- `blocked.txt`: one model per line. These are never added. Use it for a model that crashes the game.
- `parked.json`: lines taken out, kept so they can come back.
- `last-report.txt`: what the last run added, removed, blocked, and which vehicles still need a price.

The server log also gets one line per start:
`registry: added 0, removed 11, blocked 4, need a price 0`

## Which packs count as running

Every `ensure` and `start` line in `server.cfg`, a `[folder]` name included (all resources under
it), and any file pulled in with `exec`.

## What it does not do

- It does not add stock game vehicles that are missing from the list. Those come from the game, not from a pack, so there is no data file to read.
- It does not set prices.
- It does not touch a switched-off block comment in the file. If a model in such a block comes back, its line there is reused.
