<p align="center"><img src="https://raw.githubusercontent.com/DPS-Enhanced/.github/main/profile/assets/banner.svg" alt="DPS Enhanced: free, open-source roleplay resources for FiveM for GTAV Enhanced" width="100%"></p>

# DPS Enhanced

Free, open-source resources for [Qbox](https://github.com/Qbox-project) servers on
**FiveM for GTAV Enhanced**.

This repository is the front door. It holds the install guide and the notes that apply to every
resource. **The resources themselves each live in their own repository.**

<table>
<tr>
<td align="center"><a href="https://github.com/DPS-Enhanced/dps_hud"><img height="150" src="https://raw.githubusercontent.com/DPS-Enhanced/dps_hud/main/docs/duty-dial-police.png" alt="The HUD on duty for police"/></a><br/>dps_hud</td>
<td align="center"><a href="https://github.com/DPS-Enhanced/dps_inventory"><img height="150" src="https://raw.githubusercontent.com/DPS-Enhanced/dps_inventory/main/docs/item-details-slots.png" alt="Inventory slots with weight and levels"/></a><br/>dps_inventory</td>
<td align="center"><a href="https://github.com/DPS-Enhanced/dps_spawn"><img height="150" src="https://raw.githubusercontent.com/DPS-Enhanced/dps_spawn/main/docs/character-screen.png" alt="The character screen"/></a><br/>dps_spawn</td>
</tr>
<tr>
<td align="center"><a href="https://github.com/DPS-Enhanced/dps_lib"><img height="150" src="https://raw.githubusercontent.com/DPS-Enhanced/dps_lib/main/docs/context-menu.png" alt="A context menu"/></a><br/>dps_lib</td>
<td align="center"><a href="https://github.com/DPS-Enhanced/dps_target"><img height="110" src="https://raw.githubusercontent.com/DPS-Enhanced/dps_target/main/docs/eye-hover.png" alt="The target eye with three choices"/></a><br/>dps_target</td>
<td align="center"><a href="https://github.com/DPS-Enhanced/dps_hud"><img height="110" src="https://raw.githubusercontent.com/DPS-Enhanced/dps_hud/main/docs/hud-race.png" alt="The race dial"/></a><br/>dps_hud, race mode</td>
</tr>
</table>

Pictures are from each resource's preview page. Each README has more.

## The resources

| Resource | What it does | Status |
|---|---|---|
| [**dps_inventory**](https://github.com/DPS-Enhanced/dps_inventory) | The inventory: worn gear, backpacks, armour plates, a shop cart, item details on every slot (weight, freshness, serial tag) with an item card, and a status panel that shows your own health and injuries on a body figure | Tested in game |
| [**dps_spawn**](https://github.com/DPS-Enhanced/dps_spawn) | Loading screen with video or pictures, and a spawn screen with a camera over each spawn point. You are held until your spot has a floor, so nobody lands before their room. Called dps_welcome until v0.4.0. | Tested in game |
| [**dps_medical**](https://github.com/DPS-Enhanced/dps_medical) | Injuries on 15 body parts, bleeding, going down and dying. Crawl while downed. A call to medics when a player goes down. | Tested in game |
| [**dps_core**](https://github.com/DPS-Enhanced/dps_core) | One set of calls for dispatch, vehicle keys, items, fuel, injuries, reports, department and city accounts and the HUD, so a resource never names the script underneath. Keeps weather and sun out of closed rooms. | Tested in game |
| [**dps_hud**](https://github.com/DPS-Enhanced/dps_hud) | One HUD owns the screen. Scripts send it plain values through four slots. Empty when the player is fine. | Tested in game |
| [**dps_chat**](https://github.com/DPS-Enhanced/dps_chat) | A command box and nothing else. No chat feed. `/me`, `/do` and `/try` show over heads. | Tested in game |
| [**dps_police**](https://github.com/DPS-Enhanced/dps_police) | Police for every law enforcement job: duty, cuffs, evidence, impound, and fines paid into the city's account | Tested in game |
| [**dps_jail**](https://github.com/DPS-Enhanced/dps_jail) | Jail. The server keeps the sentence: a prisoner cannot shorten it, walk out or fake an escape. | Tested in game |
| [**dps_comms**](https://github.com/DPS-Enhanced/dps_comms) | Voice chat on the new Enhanced voice system: talking distance, radio, phone calls | Tested in game |
| [**dps_jobs**](https://github.com/DPS-Enhanced/dps_jobs) | The DPS job list: police, medical, fire, justice and real estate, with ranks and pay | Tested in game |
| [**dps_lib**](https://github.com/DPS-Enhanced/dps_lib) | The DPS look, short sounds, and a few helpers the other resources share | Tested in game |
| [**dps_housing**](https://github.com/DPS-Enhanced/dps_housing) | Homes and businesses made and sold at the front door, by staff or real estate agents, in a shell or a real building. One "Make a place" flow with numbered steps. Property lines drawn from above, and no property can cross another. Rent, gardens, apartments, and homes for sale on the map. The bank holds unsold places. Buy alone, or through an agent for less. Garage shells as garage insides, with JG Advanced Garages. | Tested in game |
| [**dps_studio**](https://github.com/DPS-Enhanced/dps_studio) | Rooms, portals and doors that owners run themselves, the list of every shell the server streams, and a cut-out picture of every vehicle | Tested in game |
| [**dps_trains**](https://github.com/DPS-Enhanced/dps_trains) | Trains on a timetable: the game's metro on the city line, passenger trains and freight on the big loop, with station stops, boarding and a Transit app on the phone | Tested in game |
| [**dps_fleet**](https://github.com/DPS-Enhanced/dps_fleet) | A vehicle panel for staff and departments: browse and spawn vehicles, a workshop for colours, liveries, extras and sirens, saved presets, field repair | Tested in game |
| [**dps_npc**](https://github.com/DPS-Enhanced/dps_npc) | The shared core for the NPC scripts: a registry of scripted peds, natural behaviour for people who wait, work or sit, streets full of people that change with the hour (first: Little Italy), the recurring characters, one gang list, pockets, a ped budget and dispatch alerts. No gameplay of its own | Starts clean |
| [**dps_lootpeds**](https://github.com/DPS-Enhanced/dps_lootpeds) | Armed robbery of street NPCs: draw a weapon and hold a ped up for their cash. Most give in, a few run, a rare one fights. Server-checked payout and a police call to dispatch | Starts clean |
| [**dps_gangwars**](https://github.com/DPS-Enhanced/dps_gangwars) | Gang crews that talk, walk their block and react to a gun, the same for every player. First crew: the Italian Mob in Little Italy, with named contacts and soldiers who fight back when attacked | Starts clean |
| [**dps_poledance**](https://github.com/DPS-Enhanced/dps_poledance) | Pole and lap dancing with tipping: one dancer per pole, job locks, and in-game setup to place, preview and move NPC dancers | Starts clean |
| [**dps_vehiclekeys**](https://github.com/DPS-Enhanced/dps_vehiclekeys) | Vehicle keys where a key is a real item with the plate on it. Lock, hotwire and search for keys. Traffic police cars cannot be stolen. | Tested in game |
| [**dps_minigames**](https://github.com/DPS-Enhanced/dps_minigames) | Twelve mini games any script can use, in the DPS look: lockpick, hotwire, drill and more | Tested in game |
| [**dps_doorlock**](https://github.com/DPS-Enhanced/dps_doorlock) | The door lock: a door can ask for a job and grade, a character, an item or a passcode. Built on ox_doorlock, and answers to its name. | Starts clean |

*Tested in game* means it has been played on an Enhanced server. *Starts clean* means it loads on an
Enhanced server with no errors, and has not been played yet.

Also here:

- [`overlays/ox_inventory`](overlays/ox_inventory), the DPS item list for ox_inventory.
- [`overlays/wasabi_banking`](overlays/wasabi_banking), our own bank, ATM and statement screens
  in the DPS look, over Wasabi's locked banking back end.
- [`overlays/pack-fixes`](overlays/pack-fixes), small fixes in map, vehicle and sound packs, and the
  admin menu line that dps_police 0.8.0 needs.
- [`overlays/BigDaddy-PostalMap`](overlays/BigDaddy-PostalMap), our script for the dark postal
  map: Cayo Perico added, and no loop of its own. The map art is not included.

## What you need

| Requirement | Notes |
|---|---|
| A FiveM for GTAV Enhanced server | Download it from the [Cfx server download page](https://docs.fivem.net/docs/server-download/) with **Platform** set to *FiveM for GTAV Enhanced*. Windows or Linux. |
| [qbx_core](https://github.com/Qbox-project/qbx_core) | The framework. Install it the way the [Qbox docs](https://docs.qbox.re/) describe. |
| [ox_lib](https://github.com/overextended/ox_lib), [oxmysql](https://github.com/overextended/oxmysql), [ox_target](https://github.com/overextended/ox_target), [ox_inventory](https://github.com/overextended/ox_inventory) | The Overextended libraries. |
| MariaDB or MySQL | Any recent version. |

Each resource lists anything extra it needs in its own README.

## Install a resource

1. Open the resource's repository from the table above.
2. Click the green **Code** button, then **Download ZIP**. Unzip it.
3. Rename the folder to the resource's name, for example `dps_police`. GitHub adds `-main` to the
   folder name, and the resource will not start with that on the end.
4. Put the folder in your server's `resources` folder. A `[dps]` folder keeps them together.
5. Add `ensure` and the resource's name to your `server.cfg`, after the lines that start Qbox and ox.
6. Restart the server and look at the console. Each resource prints a line when it is ready.

Start `dps_lib` first, then `dps_hud`, then `dps_core`. Other DPS resources use them.

A one-paste install (a txAdmin recipe) is planned. It is not ready yet.

## Settings that matter on Enhanced

These cost us time, so we list them here.

- Do **not** put `sv_enforceGameBuild 1` in `server.cfg`. On Enhanced it means "base game with no
  DLC", and player characters become invisible.
- If you add custom cars or other `.yft` models, add this line to `server.cfg`, or players can
  crash: `increase_pool_size "FragmentStore" 2000`
- Models and textures made for the old FiveM must be converted with Cfx's
  [Alchemist](https://docs.fivem.net/docs/alchemist/) tool before Enhanced can use them.
- Voice: Enhanced replaced Mumble. Add the line `voice_internal` to `server.cfg` before any voice
  resource.

## Guides

- [Add a script](docs/add-a-script.md)
- [Change the look](docs/change-the-look.md)
- [Vehicle registry](tools/vehicle-registry/README.md): keeps the vehicle list in line with the packs that are running

## Plans

What is being built next, in stages. Each stage is agreed before it starts.

- [The inventory plan](docs/inventory-plan.md)
- [The medical plan](docs/medical-plan.md)
- [The police plan](docs/police-plan.md)
- [The admin suite and boss menus plan](docs/admin-suite-plan.md)
- [The design language](docs/design-language.md): one look for every screen. Version 1 of the look is locked.

## Contributing

Pull requests are welcome, on the repository of the resource you are changing. Read the
[contributing guide](https://github.com/DPS-Enhanced/.github/blob/main/CONTRIBUTING.md) first.

## Thanks

[Qbox](https://github.com/Qbox-project) for the framework and the resources ours are ported from,
[Overextended](https://github.com/overextended) for the ox libraries, and
[Cfx.re](https://cfx.re) for FiveM and Alchemist.

## Licence

[GNU General Public License v3.0](LICENSE). You can use, change, rename and share everything here.
If you share a changed version, share its source code under the same licence.
