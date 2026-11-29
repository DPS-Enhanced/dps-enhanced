# The medical plan

The feature plan for `dps_medical`, in stages. Written on 28 Nov 2026.

This is a plan, not an order. Each stage needs the owner's go before it starts.

## The target

The old server ran a paid ambulance job. Players know how it felt. That script is locked and cannot
run on FiveM for GTAV Enhanced, so its feature list is used here as a **checklist only**. Nothing
is copied from it. Every part is written fresh in `dps_medical`.

## The base

`dps_medical` is a port of the Qbox `qbx_medical`. It answers to that name. It already has:

- injuries on each body part, with a severity
- bleeding, in levels
- three states: alive, last stand, dead
- revive, heal and kill for staff

The Qbox ambulance **job** (duty, vehicles, beds, check in) is not installed yet.

## The checklist

| Feature | Where it lives | State |
|---|---|---|
| Limb injuries, bleeding, stun, health scaling | `dps_medical` | Have it |
| Alive, last stand, dead | `dps_medical` | Have it |
| Bleed-out | `dps_medical` | Have it |
| Crawling when downed | `dps_medical` | Stage 2 |
| Distress call and automatic alert | `dps_medical`, through `dps_core` dispatch | Stage 3 |
| Placeable medical bag | `dps_medical` and the inventory | Stage 4 |
| EMS duty, vehicles, armoury | `dps_medical`, from the Qbox ambulance job | Stage 5 |
| Hospital beds, check in, respawn in a bed | `dps_medical`, on points from the admin suite | Stage 5 |
| Inspect a patient | `dps_medical`, in the world and on the tablet | Stage 6 |
| Treat one injury with the right item | `dps_medical` | Stage 6 |
| Healing items: heal over time, painkillers that mask | `dps_medical`, on the status service | Stage 6 |
| Death and distress screens in the DPS look | `dps_medical` | Stage 6 |
| Stretcher, loaded into an ambulance | `dps_medical` | Stage 7 |
| Illness: incubation, contagion, tests that return a finding | `dps_medical`, from the old dps-medical | Stage 8 |
| Build and manage hospitals in game | The admin suite. See `admin-suite-plan.md`. | Its own plan |
| Garages by rank | The admin suite | Its own plan |
| Clips on death | Skipped | |

## One rule

A fact about a player's body is published once, through `dps_core`. Nothing reads `dps_medical`
directly. The inventory status panel, the inspection view, the hospital bed and the tablet all ask
`dps_core`.

The server decides. A client reports that something happened. The server checks it and changes the
state. A client never sets its own health, its own injuries or its own revive.

## Stage 1: injuries through dps_core

This is stage 2 of the inventory plan. It comes first because every later stage reads from it.

1. `dps_medical` tells `dps_core` when an injury changes: which limb, what kind, bleeding or not,
   and the state (alive, last stand, dead).
2. `dps_core` gets one new service, injuries, that any script can ask.
3. The inventory status panel reads from `dps_core`.

**Done when:** a hurt limb lights up on the body figure in the inventory and names the injury.

## Stage 2: crawling when downed

Today a downed player lies still. The game already has crawl animations, so no new files.

Proposed, waiting on the owner:

- A downed player can crawl slowly the whole time they are in last stand.
- Crawling makes them bleed out a little faster. Staying still and waiting for a medic is a real
  choice.
- No crawling when cuffed, when carried, or when fully dead.
- No weapons and no inventory while crawling.

**Done when:** a downed player can drag themselves behind cover, and another player sees it.

## Stage 3: distress call and automatic alert

- When a player goes down, a call goes to the medical board through `dps_core` dispatch.
- The downed player gets one key to call for help, with a cooldown.
- The call carries the place and how bad it is. Medics get a waypoint.
- Uses the dispatch DPS already has. No second dispatch.

**Done when:** a medic on duty sees the call on the tablet and can route to it.

## Stage 4: placeable medical bag

The paramedic bag already exists: 20 slots, medical items only.

- Set it down as a prop on the ground.
- Other medics can open it while it is down.
- Pick it up again with its contents.

**Done when:** two medics work from one bag at a scene.

## Stage 5: the ambulance job and the hospital

Port the Qbox ambulance job the same way police was ported: copy, rename, answer to the old name,
credit it, then lift it.

- Duty, vehicles, helicopters, armoury.
- Check in, beds, respawn in a bed.
- Hospital bills.
- Treatment in a bed that the patient can watch: injuries clear one by one over time.

Beds and points come from the admin suite, so a hospital can be set up in game. Until the admin
suite exists, they sit in a config file written so they can move later.

**Done when:** a player checks in, lies in a bed, and walks out healed and billed.

## Stage 6: inspection, treatment and items

- A medic looks at a patient and sees which limbs are hurt and how badly.
- Each kind of injury needs the right item. The server checks the item and the distance.
- Healing items work over time. Painkillers hide symptoms without healing them.
- Death and distress screens in the DPS look.

**Done when:** a medic can find a broken leg, treat it with the right item, and the limb clears.

## Stage 7: stretcher

Carry a patient, load them into an ambulance, unload at the hospital. Needs a model, and that model
has to be converted for Enhanced.

## Stage 8: illness

The old `dps-medical` had what no other medical script has: illness with incubation and contagion,
and diagnostic tests that return a finding and not an answer. It joins here, on the status effects
service in `dps_core`, so flu and a broken leg show side by side.

## The mark

| Mark | For medical |
|---|---|
| Reports events | Every down, revive and treatment goes through `dps_core` |
| Lives when nobody is on | An NPC medic or a hospital check in still works with no EMS on duty |
| Speaks | A groan when downed, a cough when ill, through the voice script |
| Has a screen | The body figure in the inventory, and the medical terminal on the tablet |

## Open questions for the owner

- The three crawl rules in stage 2.
- Should a downed player be able to use the phone to call for help, or only the distress key?
- When no EMS is on duty: an NPC medic, a self check in at the hospital, or both?
