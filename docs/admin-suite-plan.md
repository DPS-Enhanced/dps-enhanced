# The admin suite and boss menus plan

A plan for how a DPS city gets set up and run from inside the game. Written on 28 Nov 2026, from
the owner's direction.

This is a plan, not an order. Nothing here is built. Each stage needs the owner's go.

## The idea

**Staff place locations in game. Bosses run them.** No config file edits and no restart to move a
locker or open a new station.

Police, EMS and city services all use the same tool. A hospital is one kind of location among
several. Each script asks where its points are and does not carry its own list.

## Two layers

| | Admin suite | Boss menu |
|---|---|---|
| Who | Server staff | The boss of a job, and the manager of one location |
| Does | Creates a location and says which job owns it. Places the first points. | Runs the job and its buildings day to day |
| Scope | The whole city | Their own job, or their own location only |

An admin builds the station. The chief runs it.

## What a location is

| Part | Example |
|---|---|
| A place | A police station, a hospital, a fire station, city hall |
| Who it belongs to | A job or agency |
| Points inside it | Duty point, armoury, locker, stash, garage, helipad, beds, check in, evidence, cloakroom, supply shop, boss desk, blip |
| Rules for each point | Minimum rank, on duty only, which vehicles, which items |

## The admin suite

- Create, rename and remove a location.
- Say which job owns it.
- Place points by walking to the spot.
- Set the rule for each point.
- See every location on one list, with a jump to it.
- A rooms tab for interiors, doors and access. `dps-studio` already does this and moves in here.

## The boss menu

It should feel like the boss menu the old server had: one clean screen, opened from a point in the
building.

**For the job** (a chief, a head of EMS):

- Hire, fire, promote, demote.
- The roster: who is on duty, last seen.
- The department account: balance, deposit, withdraw, pay bills.
- Pay for each rank, within limits an admin sets.
- Which ranks may use the armoury, vehicles and evidence.

**For one location** (a station captain, a hospital manager):

- Move or rename points inside the building.
- Set the minimum rank for each point.
- Choose which vehicles that garage offers.
- Stock the armoury or supply shop from the department account.
- A log: who took what, and when.

One person can manage a location without being the boss of the whole job. Two stations can each
have a captain under one chief.

The boss menu opens from a desk in the building and from an app on the tablet.

## The target: what the old server had

Read from the old server's own settings files on 28 Nov 2026. The old boss menu was not a script
of its own. It was a management part inside the paid ambulance and police scripts. Hospitals and
stations were also made in game there, with a panel for each. So this plan rebuilds something the
owner already ran, as one open tool.

**What the old boss menu did:**

| Area | What it did |
|---|---|
| Overview | On duty now, total staff, duty hours today and since restart, department balance, staff by rank, recent duty activity |
| Hire | Pick a nearby player and a starting rank. They accept or decline. |
| Change rank | Promote or demote, up to the manager's own rank and never above |
| Fire | Works on offline staff. Has a confirm step. |
| Bonus pay | From the department account to an online employee. A reason is required. Capped. |
| Deposit and withdraw | Between the manager's bank and the department account. A reason is required. Capped. |
| Money ledger | Income, expenses and net. Search and filters. Every entry has a category. |
| Audit log | Every hire, fire, rank change and money move |
| Duty logs | Clock in and out for each person, kept 90 days, with a note when a shift ended oddly |

It did not have a stash, a wardrobe, or a way to edit pay for each rank.

**How it was set up:**

- Only the top rank of each job could open it.
- It opened from a boss menu point placed inside each building. No command and no key.
- A boss could demote or fire someone of their own rank.
- Nobody could manage their own employment, or act on someone above them.
- One money move at a time. A failed payment was rolled back.
- Police fines did not go to the department account. The owner set that on purpose.

**Point types a building could have:** clock in, cloakroom, personal locker, boss menu, armoury,
evidence locker, booking, holding cell, supply shop, vehicle garage, boat garage, helicopter
garage, beds, check in, elevators, map blip.

**What could not be recovered:** the list of hospitals and stations, and where each point was.
They were made in game and kept in the old database. No backup holds them. They get placed again
by hand, which is what this tool is for.

## What already exists

| Piece | What it gives |
|---|---|
| `dps-studio` | Places rooms, doors and access by job, rank, key item or passcode. Owners and managers already run their own access. |
| `dps_jobs` | The agencies and their ranks, including which ranks are boss |
| `qbx_management` | The free Qbox boss menu: hire, fire, promote, member cap. The people side starts from here. |
| `dps_police` | Duty, armoury, stash, garage and evidence points. In a config file today. |
| `dps_medical` | Will need beds and check in |
| `dps_core` | Where a script asks for its points, so no script names another |

## What is missing and has to be built

- **A department account.** Fines, bills and stock all need somewhere for a job's money to live.
  `dps_police` already tries to pay fines into one, and that money has nowhere to go today. This
  is the open billing seam.
- **The locations table and the service in `dps_core`** that answers "where are my points".
- **The two screens.**

## Why it is worth it

- A new station takes five minutes, in game.
- Maps go onto a server one at a time. Staff place the points right after walking into a new map.
  No code change for each map.
- Hospitals stop being special. The same tool serves every service.
- It is most of the installer story. Someone who is not an engineer can set up their city.

## What it changes right now

It is large and it does not come before the owner's own scripts are running.

But one rule starts today: **points are written as data that can move.** When police or medical
gains a new point, it goes in a list that the admin suite can later own, not as a fixed line of
code.

## Stages

1. **The department account.** Small. Police fines and medical bills need it first.
2. **Locations in `dps_core`.** The table, and the call that returns a job's points. Police reads
   its points from it.
3. **The admin suite screen.** Place and edit locations and points.
4. **The boss menu for a job.** Port `qbx_management`, in the DPS look, on the department account.
5. **The boss menu for a location.**
6. **Rooms.** Bring `dps-studio` in as the rooms tab.

## The rule that keeps it safe

Every change is checked on the server: who is asking, what they are allowed to do, and that the
target belongs to them. A screen never decides. A boss can only touch their own job. A location
manager can only touch their own location.

## Open questions for the owner

- The old boss menu was open only to the top rank. This plan adds a manager for one location.
  Which ranks may be a location manager?
- Should police fines go to the department account this time? On the old server they did not.
- Name of the resource: `dps_staff` as on the build map, or `dps_admin`.
- May a department head create a new location, or only edit one an admin made?
