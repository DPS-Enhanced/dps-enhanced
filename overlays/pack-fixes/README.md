# Pack fixes: small DPS changes in other people's packs

The packs themselves are not kept here. Each change is written out below, so it can be put back
after a pack update. Unless it says otherwise, the file is the pack's `fxmanifest.lua`.

Set on the dev server on 30 December 2026. The server starts clean. Not yet tried in game.

## qbx_adminmenu: "cuff myself"

**Needed by dps_police 0.8.0 or newer.** The server decides who is in cuffs now, so the menu has to ask it.

**File:** `client/admin.lua`. Replace

```lua
    function() TriggerEvent('police:client:GetCuffed', cache.serverId, true) end,
```

with

```lua
    function() TriggerServerEvent('police:server:AdminCuffSelf') end,
```

## Police, fire and EMS vehicles: grip

29 vehicles in five packs had their two grip numbers reversed, so they gripped more while sliding
than in normal driving. [`tools/grip-order`](../../tools/grip-order/grip_order.py) swaps them:

```
python3 grip_order.py "resources/[cars-emergency]"           # list only
python3 grip_order.py "resources/[cars-emergency]" --write   # change them
```

Packs: `HV-Police-LoreFrinedly-v2`, `cfx-hv-lorefriendly-police-v2.2`,
`cfx-hv-lorefriendly-swat-pack`, `cfx-hv-safr-pack`, `hv-lorefriendly-sams-pack`.

## Maps that named the wrong folder

The Enhanced files are in `stream_enhanced`, but the manifest still said `stream`, so the objects
were not loaded.

| Pack | The `DLC_ITYP_REQUEST` line now names |
|---|---|
| `k4mb1-drills` | `stream_enhanced/k4mb1_thermaldrill.ytyp` (and its `files` block is gone) |
| `k4mb1-oilrig` | `stream_enhanced/k4mb1oilrig.ytyp` |
| `prompt_sandy_beaches` | `stream_enhanced/unlocked/prompt_sandy_dynamic_weather_props.ytyp` |

## dt_19_mrpd: indoor sound

Files in `stream_enhanced` are streamed and cannot also be loaded as sound data.

1. Move the six `dt_19_*_game.dat151.rel` files from `stream_enhanced/audio/` to a new `audio/` folder.
2. In the six `file` lines and six `AUDIO_GAMEDATA` lines for them, change `stream_enhanced/audio/` to `audio/`.
3. Take out the six `file` lines for the `.ymt` files. They stay where they are and stream by themselves.

## Lorefriendly engine sounds

- In both `Lorefriendly_v2_engine_sounds` and `Lorefriendly_v2-2_engine_sounds`, add
  `'audioconfig/*.dat10.rel',` to `files`. Without it some engine data never reached the players.
- In `Lorefriendly_v2-2_engine_sounds`, take out the three `data_file` lines each for `ecoboostv6`
  and `npolchar`. The other pack has the same two engines.

## jg-usedvehicles: our tablet

**File:** `config/config.lua`. `Config.Tablet = "sd-phone"` (was `"auto"`, which looked for lb-tablet).

## Tidying

Lines the game could not use. They did nothing but write errors to the log.

- `aletomax_labshumane`: the `files` block with `v_int_28.ytyp`.
- `CityNeonsPCMR`: everything in `files` except `stream_enhanced/guanggao.ytyp`.
- `motorhome-vehicles`: the `DLCTEXT_FILE` line.
- `server.cfg`: `increase_pool_size "TxdStore" 13922` (was 16974, over the game's limit of 50,000 in all).
