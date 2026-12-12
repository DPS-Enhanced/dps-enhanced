# sd-phone: DPS changes

Our changes to [sd-phone](https://github.com/Samuels-Development/sd-phone) 1.1.3. The phone itself
is not kept here. Each change is small and is written out in full below, so it can be put back
after a phone update.

## Fines from the police terminal go to the city

**File:** `server/mdt/jail.lua`

**Why.** A fine given in the police terminal was taken from the player and paid to nobody. Fines
are the city's income, so the money now goes to the city's account through
[dps_core](https://github.com/DPS-Enhanced/dps_core), the same as a fine from `dps_police`.

**The change.** In the booking handler, inside `if wantFine then`, straight after the block that
starts `if not debited then`, add:

```lua
        -- DPS: the fine is the city's income. Without this the money was taken and paid to nobody.
        if debited and GetResourceState('dps_core') == 'started' then
            pcall(function() exports.dps_core:AccountAdd('city', charged, reason, me.citizenid) end)
        end
```

- `charged` is the fine after any cut the officer gave. `reason` is `MDT citation <report>`.
- With no `dps_core` running, the fine is taken as before and nothing else happens.
- After a phone update, check the lines are still there.

Set on the test server on 12 December 2026. The server starts clean. Not yet tried in game.
