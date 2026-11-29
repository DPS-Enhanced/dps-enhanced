# The police plan

The plan for `dps_police`. Written by the planner on 29 Nov 2026, with notes added from reading
the code and from the owner.

This is a plan, not an order. **One group is open at a time. The owner marks each item proven.**

## The target

The old server ran a paid police script. Players know how it felt. That script is locked and
cannot run on FiveM for GTAV Enhanced, so its feature list is used here as a **checklist only**.
Nothing is copied from it.

**Before anything is written fresh, check what the owner already has.** He has built or collected
scripts for many of these items over the years. Each item below says whether there is one to read
first. Reading comes before building, every time.

## The base

`dps_police` is a port of the Qbox `qbx_policejob`. It answers to that name. It works for every
law enforcement job, not only one. It already has:

- duty, armoury, evidence locker, job vehicles and helicopters
- handcuffs as an item or a command, soft cuffs, escort, search
- evidence: casings, blood, fingerprints, gunshot residue, evidence bags
- fines, speed radars, plate flags, impound
- jail, an ankle tracker, security cameras
- road objects: cones, barriers, signs, lights, spike strips
- licences: grant and revoke, by command

Security fixes made so far: the helicopter camera and fingerprint screens, fingerprint scans
checked by the server, and the two events that take a player's cash.

## The score

A script is ready at **8**, and it carries the DPS mark at **4**. Groups A and B are the road to
8. Group C is the mark.

## Group A: carry

Everything police does goes through the shared wiring. No shortcuts round it.

| | What | Note |
|---|---|---|
| A1 | Every call goes through `dps_core` dispatch to the board | |
| A2 | Every arrest, fine, impound and seizure is reported as an event to `dps_core` | This is also the first point of the mark |
| A3 | Fines use one path. Parking tickets use the same one. | Needs the department account. See the admin suite plan. |
| A4 | Impound hands the car to parking. One impound. | Needs the parking script converted |
| A5 | Close the two owed tests: fingerprint scan and helicopter camera | Needs a second person for the scan |

**Done when:** no call, fine or impound skips `dps_core`, and both tests pass on the test server.

## Group B: depth

What an officer can do at a stop.

| | What | The owner already has |
|---|---|---|
| B1 | **Surrender and compliance.** Hands up, kneel, drop weapon. The server knows who is held at gunpoint. | |
| B2 | **Restraints.** Zipties, soft and hard cuffs, a skill-check escape, keys and cutters as real items. Fast cuff from behind. | A speed cuffs script to read. It is compiled, so the idea may come and the code may not. |
| B3 | **Suspect control.** Carry, tackle, against the wall, in and out of vehicles while cuffed. | An escort walking script to read |
| B4 | **Spike strips.** | `dps_police` ships them. Check that first. |
| B5 | **Licences.** Grant, revoke, inspect. Stored once. | `dps_police` has grant and revoke by command |
| B6 | **Panic button.** One key, one call. | |
| B7 | **Scene props.** Tape, cones, evidence markers. Then remove the old prop command. | A police tape script and a crime scene kit, both already chosen |
| B8 | **Handheld fingerprint scanner, breathalyzer, taser cartridges.** | A fingerprint generator to read |

Also in this group, from the owner:

- **A cuffed player can wiggle out.** How is to be set: how long it takes, whether it is a skill
  check, whether the officer can hear it, whether it works while being escorted, and whether
  better restraints stop it. This is B2's skill-check escape.
- **A holster.** One system for weapons shown on the body, with the taser holster idea folded in.
  A holster script is already chosen as the base.

**Done when:** a full stop runs start to finish with a second person. Surrender, cuff, search,
licence check, charge, jail.

**Ready is 8 here. Stop and test before group C.**

## Group C: the mark

| | Mark | What |
|---|---|---|
| C1 | Reports events | Done in A2 |
| C2 | Lives when nobody is on | NPC stops, on the B1 compliance score: NPCs comply, stall or run. NPC jail time goes in the same record as a player's. AI police when no officer is on duty. |
| C3 | Speaks | Dispatch calls read aloud on the radio |
| C4 | Has a screen | NPCs in the records next to players. A records desk on a placed station computer. A mugshot at booking. |

**NPC traffic enforcement,** from the owner. NPC drivers speed. An officer clocks one, lights it
up, and pulls it over. The NPC complies, stalls or runs, on the same compliance score as a stop
on foot. It gives a traffic officer real work with no other players on. It belongs in C2.

The owner already has, to read before C2 is built: his own NPC police stops script, which is the
heart of this, an NPC police script, and a pursuit mode script.

The hand-off between NPC police and player police is settled: when no officers are on duty, AI
police run so the city still has law. When officers clock in, the AI steps back and NPC stops
give them work.

## Group D: after the mark

| What | The owner already has |
|---|---|
| CCTV cameras that can be shot out and raise a call | Two camera scripts to read |
| Ankle tracker as a sentence, with community service | `dps_police` has the tracker. A police GPS script to read. |
| Gun serials in the weapons register | A gun rack script already chosen |
| Evidence chain of custody, bullet impacts, finding evidence by flashlight | An evidence box script and a property box script to read |
| Fake plates caught by the plate reader. Radar posts. | A police radar script to read |
| Stolen goods flag | |
| Turf tension on the police map | |
| Bodycam overlay | Two bodycam scripts to read |
| Garages by rank: ground, air and boat | The admin suite plan |
| K9 | Two K9 scripts to read |
| BOLOs | A BOLO script to read |
| Prison work shortens the sentence | |

## Planned, not started

**A station builder in game.** It is the admin suite. See
[the admin suite and boss menus plan](admin-suite-plan.md). Police stations, hospitals and city
buildings are all placed with one tool.

## Needs a change in the records terminal first

- An event when a charge is filed.
- Departments choosing who sees whose records.
- BOLOs.

## Skipped

- Other frameworks. Qbox only.
- Other inventories.
- A second dispatch board.
- A handheld radar gun, until there is a model for it.

## Rules for all of it

- **The server decides.** A player's game asks. The server checks who is asking, what they may
  do, and the real state of the other player, then acts.
- **Read before building.** If the owner already has a script for an item, it is read first.
- **Points are data.** Station points are written so the admin suite can move them later.
- **The README changes with the code,** in the same pull request.

## Known weak spots in the code today

Found while reading, on 29 Nov 2026. Each gets fixed in the group it belongs to.

- **Cuffing** checks that the player holds handcuffs, and nothing about their job. That may be
  wanted, so that anyone can cuff with the item. It is a decision for B2.
- **The ankle tracker** can be put on or taken off by any player standing close.
- **Robbing a player with their hands up** depends on a value the other player's own game
  reports. A player can use it only to protect their own cash.
- **Several checks live in the player's game** and are not repeated on the server. Each one is a
  rule that a changed game can skip.
