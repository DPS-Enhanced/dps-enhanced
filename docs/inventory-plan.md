# The inventory plan

The feature plan for the DPS inventory, in five stages. Written in the planning session on
28 Nov 2026.

This is a plan, not an order. Each stage needs the owner's go before it starts.

**Nothing after stage 1 starts until the owner has used the inventory on the test server and
said it works.**

## The base

`dps-inventory`. That is ox_inventory 2.48.1, plus the Lime Scripts rework, plus the DPS theme and
the self status panel. A read of the code on 28 Nov found it in good shape for Enhanced: no models
to convert, no old QBCore calls, and the same version the test server runs.

The folder must be named `ox_inventory`.

## One rule that keeps it solid

Every feature inside the fork has to be carried through every upstream update, forever. So split
the work.

| Goes inside the fork | Stays outside, as its own module |
|---|---|
| Anything that changes the screen | Anything that is a rule or a reaction |
| Slots, panels, hover cards, the theme, the status panel | Item locks, exploit watch, looting, spoilage, serial numbers, stolen flags |

ox_inventory has hooks for this. `dps-items` already works that way, which is why it is 175 lines.
Follow that pattern. The fork stays small while the feature list grows.

If a feature could go either way, put it outside.

## What is already in the base

| Feature | From |
|---|---|
| Slots, metadata, weapons as items, ammo, attachments | ox_inventory |
| Shops, stashes, trunks, gloveboxes, drops, crafting, evidence lockers | ox_inventory |
| Server validation, logging, hooks | ox_inventory |
| Equipment slots and quick slots on keys 1 to 5 | Lime rework |
| Worn backpacks with their own panel | Lime rework |
| Vests that take plates, plates that wear down | Lime rework |
| 3D item and weapon inspection | Lime rework |
| Shop cart, pay once by cash or card | Lime rework |
| Search, filters, favourites, rarity colours, themes | Lime rework |
| The delperro theme, default | DPS |
| Self status panel: health, armour, food, water, stress, injured limbs | DPS |
| Old bags keep their contents when they become worn backpacks | DPS |

## Stage 1: the swap

Build the screen. Read the three old files on the test server. Bring the owner the swap plan with
the exact settings lines. Then copy the database, swap the folder and restart.

Carry across: the three item files, the animations file, the bag rules file, the item pictures,
and the worn-slot lines in `ox.cfg`.

Three things change for players. Each is a decision for the owner.

1. A vest with no plates gives no armour.
2. Keys 1 to 5 fire the quick slots, not the first five pockets.
3. The status panel shows health, armour and air only, until stage 2.

Bags: no bag drawn on the character at first. Prove the inventory works, then make it visible.

**Done when:** the owner opens the inventory in game, moves items, wears a bag and a vest, and
uses a shop.

## Stage 2: the status panel adapter

The panel listens to the old paid ambulance script. DPS runs `dps_medical`.

Do it through `dps_core`. `dps_medical` publishes injury facts: which limb, what kind, bleeding or
not. The panel reads them from `dps_core`. Do not wire the panel straight to `dps_medical`. The
next script that needs injury data should get it for free.

**Done when:** a hurt limb lights up on the body figure and names the injury.

## Stage 3: fold in the owner's own scripts

These exist today as separate scripts. All but the last stay outside the fork, as modules that
use the hooks.

| Feature | Lives in now | Where it goes |
|---|---|---|
| ID, driver licence, weapon licence and lawyer pass cannot be dropped or handed over | dps-items | Module |
| Glovebox only from the driver and front passenger seats | dps-items | Module |
| Exploit watch: items moved too fast, large piles of cash | dps-items | Module. Report through `dps_core`. |
| Loot dead NPCs, with loot by ped type | dps-lootpeds | Module. Its police alert goes through `dps_core`. |
| Loot a dead or knocked out **player** | New. Added to dps-lootpeds. | Same module. See below. |
| Only one bag opens at a time | dps-bags | A setting. The Lime backpack replaces the rest of dps-bags. |
| Vest, reflective vest and helmet from a police car trunk | dps-fleet | See below |

### Trunk gear

Confirmed by the owner on 28 Nov 2026: the gear is real items in the car's trunk. An officer opens
the trunk in the inventory and takes the vest. No separate menu.

The rules the current version has stay: kit by department, and nobody can pull more than their
share.

### Looting players

Settled by the owner on 28 Nov 2026. The loot script that handles dead NPCs also handles players.

- A **dead** player can be looted.
- A **knocked out** player can be looted.
- A **downed** player cannot. They can still crawl and call for help, so they keep their gear.

Looting a player opens their inventory, so the server checks every time:

- the target really is dead or knocked out. It asks `dps_core`, the same service that puts
  injuries on the status panel.
- the looter is standing next to them.
- nobody else is looting them at that moment.

This needs "knocked out" to exist as a state first. That is in the medical plan, under "The
downed flow".

## Stage 4: features from other scripts

One at a time. Each gets its own yes. Read the source first, then say whether its code can come or
only the idea.

| Feature | Seen in | Goes |
|---|---|---|
| Hover cards on items | ox_inventory Miami Edition (RealitySucksRP) | Inside the fork |
| Car keys as items | Miami Edition | Compare with qbx_vehiclekeys first. One keys system only. |
| Cash as an item | Miami Edition | Decide with the owner. It changes how money is robbed and seized. |
| Fridge and freezer storage | mps-ox-invhooks | Outside. It hooks in already. |
| Clothes as inventory items | pure_clothing | Outside. Check it against the clothing script. |
| Clothing slots and a 3D character | pure_inventory | Idea only. DPS keeps one inventory. |
| Eating and drinking you can see | pickle_consumables | Outside |
| Shelves stocked by players | wasabi_oxshops | Belongs with dps-shops, uses the inventory |

## Stage 5: new ideas

These are what make it DPS. None exists anywhere. Each is small once the earlier stages are in.

| Idea | Needs | Leans on |
|---|---|---|
| Food goes off. A fridge slows it. | Item metadata for a made-on time. A fridge stash type. | Makes restaurants matter: a fresh meal beats an old sandwich. |
| Guns have a paper trail. | A serial in weapon metadata, filed when bought. | The sd MDT already has a weapons register: `mdtRegisterWeapon`, `mdtGetWeapon`, `mdtGetWeaponsByOwner`, `mdtSetWeaponStatus`. |
| Symptoms on the status panel. | The status effects service in `dps_core`. | dps-medical illness. Flu and a broken leg show beside injuries. |
| Hot items. | A stolen flag set by robbery scripts. | A pawn shop clerk from dps-shops may notice. |
| Evidence keeps its story. | Who held it and where it was taken, written when seized. | The evidence lockers in ox_inventory and the MDT cases. |

## The mark

Check each stage against the four things that make a script DPS.

| Mark | For the inventory |
|---|---|
| Reports events | Exploit watch, looting and seizures all go through `dps_core` |
| Lives when nobody is on | Looting NPCs. Clerks who notice stolen goods. |
| Speaks | A cough or a groan when a symptom starts, through the voice script |
| Has a screen | It is one. The status panel is the part nobody else has. |

## Check before stage 4

Who maintains ox upstream now? On 27 Nov a search showed the CommunityOx copy of ox_lib marked as
archived by its owner on 28 April 2026. That was the library, not the inventory, and nobody looked
further.

Find out where ox_inventory is maintained today, and by whom. If upstream has gone quiet, this
fork becomes the living copy. That changes how much upkeep the owner is taking on, and he should
know before more goes inside the fork.

## Known faults

- Dropping an item while standing in water can lock the inventory until relog. The same fault is
  in stock ox_inventory.
- The repo's release recipe points at a file that does not exist.
- 3D weapon inspection has never been tried on Enhanced.
- The screen has not been built with current tools.

Fix the first two inside the fork. Report the first one upstream if upstream is alive.
