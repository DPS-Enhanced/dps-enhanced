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

The Qbox ambulance **job** (duty, vehicles, beds, check in) is not installed yet. **Until it is,
a medic has no way to revive or treat another player.** Only the staff command works. That is the
largest gap on this page.

One script should control all of this. When the ambulance job comes in, it is folded into
`dps_medical`, not run beside it.

## The checklist

| Feature | Where it lives | State |
|---|---|---|
| Limb injuries, bleeding, stun, health scaling | `dps_medical` | Have it |
| Alive, last stand, dead | `dps_medical` | Have it |
| Bleed-out | `dps_medical` | Have it |
| Crawling when downed | `dps_medical` | Have it. Proven in game. |
| Injuries shown on the player's own screen | The inventory, through `dps_core` | Have it. Proven in game. |
| Distress call and automatic alert | `dps_medical`, through `dps_core` dispatch | Built. Not yet tried in game. |
| Knocked out, as its own state | `dps_medical` | Planned. See "The downed flow". |
| A sign on screen that you are down | `dps_medical` | Planned. See "The downed flow". |
| Placeable medical bag | `dps_medical` and the inventory | Stage 4 |
| EMS duty, vehicles, armoury | `dps_medical`, from the Qbox ambulance job | Stage 5 |
| Hospital beds, check in, respawn in a bed | `dps_medical`, on points from the admin suite | Stage 5 |
| Inspect a patient | `dps_medical`, in the world and on the tablet | Stage 6 |
| Treat one injury with the right item | `dps_medical` | Stage 6 |
| Healing items: heal over time, painkillers that mask | `dps_medical`, on the status service | Stage 6 |
| Injury kinds: cut, gunshot, broken bone, burn, bruise | `dps_medical` | Stage 6. A real gap. See below. |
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

**State, 28 Nov 2026:** built and running on the test server. `dps_core` v0.2.0 has `GetInjuries`.
The inventory status panel reads from it. It took two pieces, not three: `dps_medical` already
keeps every injury on the player where it can be read, so it needed no change.

**Proven in game, 28 Nov 2026.** The owner was shot, and every hurt area changed colour on the
body figure.

## Stage 2: crawling when downed

The rules, settled by the owner on 28 Nov 2026:

- A downed player can crawl slowly the whole time they are in last stand.
- Crawling makes them bleed out a little faster. Staying still and waiting for a medic is a real
  choice.
- No crawling when cuffed, when carried, or when fully dead.
- No weapons and no inventory while crawling.

**Done when:** a downed player can drag themselves behind cover, and another player sees it.

**Proven in game, 28 Nov 2026.** Hold W to crawl, let go to stop. A and D turn. It is the game's
own injured crawl. Crawling uses up last stand time a little over one and a half times as fast as
lying still.

The first version did not stop once started. It was fixed the same night, in v0.4.1.

## Stage 3: distress call and automatic alert

- When a player goes down, a call goes to the medical board through `dps_core` dispatch.
- The downed player gets one key to call for help, with a cooldown.
- The call carries the place and how bad it is. Medics get a waypoint.
- Uses the dispatch DPS already has. No second dispatch.

**Done when:** a medic on duty sees the call on the tablet and can route to it.

**State, 28 Nov 2026:** built, merged and running on the test server, in `dps_medical` v0.5.0. A
call goes out when a player goes down and again if they die. G sends a distress call, once every
45 seconds. Not yet tried in game. A full test needs one player down and one on duty as a medic.

## The downed flow

Settled by the owner on 28 Nov 2026. Not built. It comes before the later stages, because it
decides what the states are.

### What puts a player in which state

| Hit | Result |
|---|---|
| Gunshot, knife, explosion, hit by a car | Downed. Can crawl. |
| Fists, a bat, another blunt weapon | Knocked out. Cannot move. Wakes up alone after a while. |
| Taser | Stunned briefly, then back up. Not downed. |
| Long fall | Downed, with a broken leg |
| A gun headshot | Dead. No crawl. |
| Dying inside a vehicle | Slumped in the seat. No crawl. |

The old server woke a knocked out player after 7 seconds. Proposed here: 20 to 30, so that being
knocked out matters. The length is a setting.

### What each state allows

| | Alive | Knocked out | Downed | Dead |
|---|---|---|---|---|
| Move | Yes | No | Crawl only | No |
| Call for help | Phone | No | The distress key | The distress key |
| Can be looted | No | **Yes** | **No** | **Yes** |
| Can be carried | No | Yes | Yes | Yes |
| Can be cuffed | By police | Yes | Yes | No need |
| Gets up alone | | Yes, after a while | No. Needs a medic or bleeds out. | No. Respawns. |

A downed player keeps their gear because they are still in the fight: they can crawl and call for
help. Dead and knocked out players can be looted.

### What has to be built for it

- **Knocked out as a real state**, beside alive, downed and dead. `dps_core` has to report it, so
  that looting and the inventory screen can read it.
- **Which weapon did it.** `dps_medical` already sorts weapons into classes, so this is a rule on
  what it has.
- **A sign on screen.** Today nothing tells a player they are down. A downed player and a dead
  player should each see it at once, in the DPS look.
- **Looting a player** is not built here. It goes in the loot script. See the inventory plan.

### Cuffs

A cuffed player can wiggle out. How is not settled. It is a police matter and is listed under the
open questions.

## Who can do what

Settled by the owner on 28 Nov 2026. Not built.

**EMS are medical people.** They belong to the hospitals, not to the fire department. The fire
department has its own EMS as well. Both do the same field work.

**One script.** Every medical feature lives in `dps_medical`. What a player can do depends on
their job. There is no separate EMS script.

**The field stabilises. The hospital heals.** A medic on the street stops the bleeding and keeps
the patient alive. The patient is then taken to the hospital, where the injuries are treated.
That makes the ambulance ride and the hospital staff matter.

| Ability | Hospital staff | Hospital EMS | Fire EMS | Police |
|---|---|---|---|---|
| Check a patient: pulse, breathing, injuries | Yes | Yes | Yes | Yes |
| Triage: tag who is worst | Yes | Yes | Yes | Basic |
| Stabilise a downed player | Yes | Yes | Yes | Yes |
| Stretcher, transport, drop off at the hospital | Yes | Yes | Yes | |
| Admit, bed treatment, surgery, tests | Yes | | | |
| Discharge and billing | Yes | | | |

- **Hospital EMS and fire EMS are the same in the field:** triage, stabilise, drop off at the
  hospital.
- **Police** do basic triage and can stabilise someone, so that EMS can pick them up. Nothing more.
- **Only hospital staff heal.**

### Built as abilities, not job names

Each action in the table is a named ability. A job, or a rank within a job, is given the abilities
it should have. `dps_medical` checks the ability and never a job name.

- A new medical outfit later is one line of settings.
- A probationary medic can be given less than a senior one.
- The admin suite can show it as tick boxes for each job and rank.

On the old server the jobs were: a hospital job, a field EMS job, and fire. All three are already
in `dps_jobs` as medical jobs.

### What "stabilised" means

To be settled when it is built. Proposed:

- The bleeding stops and the bleed-out clock stops.
- The patient stays hurt. Limbs stay injured until the hospital treats them.
- A stabilised patient can be moved on a stretcher or carried.
- Without the hospital, the injuries stay.

### Triage tags

At a scene with several people down, a medic tags each patient with a colour, the way real triage
works: red for dying now, yellow for serious but can wait, green for walking wounded, black for
gone. The tag shows over the patient for every medic on scene and on the medical board, so a
second crew arriving knows who to go to without asking.

## The order from here

Reset by the owner on 28 Nov 2026. The stage numbers below are kept as they were, so links still
work. This is the order they are done in:

1. **The downed flow.** Knocked out, which hit does what, and what a downed player sees.
2. **Stage 5: the ambulance job and the hospital.** A medic can stabilise and the hospital can heal.
3. **Stage 7: the stretcher.** Moved up, to sit beside the ambulance job. The field can only
   stabilise, so getting a patient to the hospital is the heart of the EMS job.
4. **Stage 4: the placeable medical bag.**
5. **Stage 6: inspection, treatment and items.**
6. **Stage 8: illness.**

## Stage 4: placeable medical bag

The paramedic bag already exists: 20 slots, medical items only.

- Set it down as a prop on the ground.
- Other medics can open it while it is down.
- Pick it up again with its contents.

**Done when:** two medics work from one bag at a scene.

## Stage 5: the ambulance job and the hospital

**Moved up.** A call for help is little use if the medic who answers cannot treat anyone. This
comes straight after the downed flow. See "The order from here".

Port the Qbox ambulance job the same way police was ported: copy, rename, answer to the old name,
credit it, then lift it. Fold it into `dps_medical` so one script controls medical.

- Stabilising another player in the field, and treating them at the hospital. See "Who can do
  what".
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

**Moved up, beside the ambulance job.** See "The order from here".

Carry a patient, load them into an ambulance, unload at the hospital. Needs a model, and that model
has to be converted for Enhanced.

- Only a stabilised or dead patient goes on a stretcher.
- Field EMS and fire EMS can use it. Police cannot.
- Dropping a patient at the hospital hands them to hospital staff, or to a self check in when no
  staff are on.

**Done when:** a medic stabilises a downed player, puts them on a stretcher, loads the ambulance,
and delivers them to a hospital bed.

## Stage 8: illness

The old `dps-medical` had what no other medical script has: illness with incubation and contagion,
and diagnostic tests that return a finding and not an answer. It joins here, on the status effects
service in `dps_core`, so flu and a broken leg show side by side.

## What the old server did

Read from the old server's own settings files on 28 Nov 2026. These are the numbers players were
used to. They are a starting point for each stage, not a rule.

| Topic | The old setting |
|---|---|
| Respawn | Allowed after 180 seconds. Forced at 600. |
| Bleeding | Three levels: light, moderate, heavy |
| Distress call | A key on the death screen, with a 45 second cooldown |
| Check in cost | 100, plus an amount for each injury, capped at 5,000. Free if the player cannot pay. |
| Where check in money went | The hospital's department account |
| Insurance | Insured patients were treated free |
| Items kept on respawn | Water and bandages only. Everything was kept when no EMS was on duty. |
| Medical bag | Ten each of ten treatment items |
| Defibrillator | Reusable. A volunteer could try it with a skill check, and was hurt if they failed. |
| Carry and drag | On for every player |
| Crutch | Ten minutes after a respawn or a check in |
| Pay for a revive | Off |

**Each item treated one kind of injury:**

| Item | Treats |
|---|---|
| Forceps | Gunshot |
| Suture | Cut |
| Splint | Broken bone |
| Burn cream | Burn |
| Ice pack | Bruise from a fist |
| Trauma kit | Blunt injury |
| Pliers | Taser |
| Bandage, medkit, first aid kit | Health and bleeding in general |
| Painkillers and stronger | A little health, and they pause the dazed effect |

### The gap this shows

`dps_medical` knows **how bad** each body part is. The old script knew **what kind** of injury it
was. Treating a gunshot with forceps and a broken leg with a splint needs the kind. Adding injury
kinds is real work for stage 6, not a setting. When it is added, it goes through the `dps_core`
injuries service like everything else.

## The mark

| Mark | For medical |
|---|---|
| Reports events | Every down, revive and treatment goes through `dps_core` |
| Lives when nobody is on | An NPC medic or a hospital check in still works with no EMS on duty |
| Speaks | A groan when downed, a cough when ill, through the voice script |
| Has a screen | The body figure in the inventory, and the medical terminal on the tablet |

## Open questions for the owner

- Should a downed player be able to use the phone to call for help, or only the distress key?
- When no EMS is on duty: an NPC medic, a self check in at the hospital, or both?
- How long does a knocked out player stay out? The old server used 7 seconds. Proposed: 20 to 30.
- What does a downed player see on screen, and what does a dead player see?

**For police, raised while planning this:** a cuffed player can wiggle out of the cuffs. How is to
be set. Things to decide: how long it takes, whether it is a skill check, whether it makes noise
the officer can hear, whether it works while being escorted, and whether better cuffs or leg
restraints stop it.
