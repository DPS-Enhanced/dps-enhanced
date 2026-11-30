# BigDaddy-PostalMap, fitted for DPS Enhanced

Two files that go on top of the
[BigDaddy-PostalMap](https://bigdaddyscripts.com), a dark postal map for the minimap and the
big map. They replace the script that ships with it.

**The map art is not here.** Its licence does not allow passing it on. Get it from Big Daddy
Scripts. Only the two files below are ours.

## What is in here

| File | What it is |
|---|---|
| `client.lua` | Adds the picture of Cayo Perico to the map, once, at start. Nothing in it loops. |
| `fxmanifest.lua` | Loads that one script and the map's loader file |

## Why replace the script it ships with

| The script it ships with | Here |
|---|---|
| Sets the minimap's zoom in a loop of its own that runs every frame, for ever | The zoom is set by [dps_hud](https://github.com/DPS-Enhanced/dps_hud), inside the one loop the HUD already runs. No second loop. |
| About 250 lines to add extra map pieces, with a settings file | One piece, Cayo Perico, in about 80 lines. No settings file. |
| Adds map pieces for Roxwood | Not added. DPS uses the mainland and Cayo Perico. |
| Waits for ever if a file does not load | Gives up after ten seconds and says so in the console |

The map looks the same. The zoom numbers are unchanged.

## Install

1. Install the map from Big Daddy Scripts as its own notes say.
2. **On FiveM for GTAV Enhanced:** its picture files are in the old format. Convert them with
   the Cfx converter and put them in a folder named `stream_enhanced`, not `stream`.
3. Copy `client.lua` and `fxmanifest.lua` from here into the map's folder. Say yes to
   replacing both. The map's own `config.lua` is no longer used.
4. Start it after your other maps:

```
ensure BigDaddy-PostalMap
```

5. `dps_hud` must be running. It sets the minimap's zoom.

## Postal codes

The codes drawn on this map are the OCRP set.
[dps_core](https://github.com/DPS-Enhanced/dps_core) knows the same set, so the code the HUD
shows under the street matches the one drawn on the map. No postal script is needed.

## Not yet tried in game

The Cayo Perico piece has not been seen in game on Enhanced yet.
