# DPS design language

From the planner, for the code agent. Written 29 Nov 2026. Updated the same day with the agent's audit.

**Status: rounds 1 to 4 are LOCKED by the owner on 29 Nov.** That covers the direction sentence, the signature shape, day and night, the orange outline, the ten ox_lib prompts and the one-way rules. Those can be built. The owner has said yes to the approach. The look itself is being worked out between the owner and the planner in rounds. Nothing in a round is built until the owner says "lock it" and it is written here as LOCKED. Everything marked OPEN is not yet decided.

---

## 1. Why this exists

A player on DPS sees about five different looks today. The inventory and the loading screen are ours. Everything else belongs to someone else.

| What the player sees | Whose look it is today |
|---|---|
| Inventory | Ours. The delperro theme. |
| Loading and spawn screen | Ours |
| Notifications, menus, progress bars, key hints | ox_lib, with a DPS style file laid over it since 27 Nov |
| Phone, tablet, MDT | sd stock. Font is Inter. |
| Police fingerprint and heli camera | Old Qbox. Vue 2 with its own stylesheet. |
| Target eye | Its own stylesheet |
| Radial menu, HUD | Qbox stock |

The owner wants one look. He does not want it done screen by screen with a fresh stylesheet each time. He wants a language, a kit built from it, and every screen made from the kit.

## 2. The approach, and where it came from

The owner pointed at one public post as the method to follow: the nopixel V "Visual Design Language" update of 3 Sep 2026. We take the method. We do not take the look.

Their method, in plain terms:

- They rebuilt from a shared base. They did not repaint old screens.
- New features get their screens from shared parts, so they match without extra work.
- One short sentence sets the direction.
- The accent colour is rationed. One thing is lit at a time.
- Colours change between day and night.
- Texture is its own layer and never sits over text.
- Keyboard and gamepad work from the start, through one shared focus system.
- The HUD is nearly empty.
- The phone is treated as a device. System apps match. Other apps keep their own identity.
- Big screens have a quick version.
- They replace the base game's own menus so they control how those behave.
- One signature shape repeats everywhere.

**What we must not take:** slanted panel edges, cyan, neon, scanlines, dark glass, or any of their layouts. That is their identity. If a DPS screen could be mistaken for theirs, it is wrong.

## 3. The direction

**LOCKED.**

> If the world can show it, don't draw it.

DPS already leans this way. There is no chat feed. Voice comes first. The plan for medical has no death screen and uses a slowing heartbeat as the timer. A screen is the last resort, used when the world, a sound or a voice cannot carry the information.

The mood is a beach town at sunset. Warm, calm, readable. Navy, cream and a warm orange.

## 4. Seven rules

1. **Orange means "press this".** One orange thing per screen. Never orange for decoration, borders or headings.
2. **Text always sits on a flat surface.** No texture, blur or image behind words.
3. **Every screen is made from the kit.** A script does not write its own colours, fonts or corner sizes.
4. **Every screen works with keyboard and with gamepad.** Through the shared focus system, not per screen.
5. **A real screen opens inside a device.** Phone, tablet or a placed computer. No floating panels.
6. **Officers, medics and workers do not type commands.** Actions are on the target eye or the radial menu.
7. **Anything that came from a player or the game world is written as plain text.** Never as HTML. This is the hole already fixed in the heli camera and fingerprint screens.

## 5. Colour

### Night (what we have now)

These are the tokens in `dps_lib/web/dps.css`.

| Token | Value | Used for |
|---|---|---|
| `--dps-navy` | `rgba(14,26,43,.94)` | Panel |
| `--dps-navy3` | `#1b2e45` | Row |
| `--dps-line` | `#2b4057` | Divider |
| `--dps-cream` | `#f2ead9` | Text |
| `--dps-dim` | `#a8b8c9` | Supporting text |
| `--dps-accent` | `#ff7a45` | The one action |
| `--dps-accent2` | `#ffb088` | Hover on the action |
| `--dps-success` | `#4ec9b0` | Good |
| `--dps-error` | `#ff5a5a` | Bad |

### Day (new, LOCKED)

The owner wants both day and night. The same roles with the surfaces flipped. These values are what he saw and approved. Check contrast, and bring any value that fails back to the owner before changing it.

| Role | Proposed value |
|---|---|
| Panel | `#f2ead9` |
| Row | `#e3d8c1` |
| Divider | `#c9bda3` |
| Text | `#0e1a2b` |
| Supporting text | `#5b6b7c` |
| The one action | `#ff7a45`, with navy text on it |

### How day and night would switch

- The client reads the game clock and sets one attribute on the root of every DPS screen, for example `data-dps-time="day"`.
- The tokens are defined twice, once per value. No screen has its own day and night rules.
- The hours for the switch are a setting.
- A player can lock it to day or to night. Some people cannot read light panels in a dark room.
- The phone already tells its apps "light" or "dark". That maps onto the same two token sets. Whether the phone follows the game clock or the player's own choice is OPEN.

### The orange outline

`dps.css` puts a 2px orange outline on every panel, and the ox_lib style file does the same. The agent's audit calls it too loud. The planner agrees. **LOCKED: remove it everywhere.** That means `dps.css` and the ox_lib style file. Orange is kept for rule 1.

## 6. Type

Roboto, as now. Two weights. Sentence case on every label and heading. No all caps.

**OPEN:** the phone and tablet use Inter. Either they move to Roboto, or the phone keeps Inter as "the phone's own font", the way a real phone has its own. The owner picks in a round.

## 7. Texture

A separate layer under the panel, never over text. Proposed: a soft warm haze and a light paper grain. No scanlines and no neon. Every texture can be turned off in one setting for players on weak machines.

Not measured yet. It needs a frame count in game with the effects on and off.

## 8. The signature shape

**LOCKED: D, Pill.**

What it means in the kit:

- Rows and buttons are fully rounded at both ends.
- A panel has a large corner, 22px.
- A panel's title sits in a pill chip on the row colour, not on a bar.
- Tags and key hints are small pills.
- Nothing has a square corner. Nothing has an outline.

The owner saw these on the DPS Look page and approved them. The other three options are kept below for the record only.

| Option | What it is |
|---|---|
| A. Tab | The title rides on a tab above the panel, like a folder |
| B. Horizon | A line under the title with a half sun sitting on it |
| C. Ticket | A notch on each side and a dashed line, like a boardwalk ticket stub |
| D. Pill | Rows, buttons and titles are fully rounded |

Once picked, it is built once as a kit part. It appears on every panel and nowhere is it redrawn by hand.

## 9. Three sizes of UI

| Size | Examples | Where it lives |
|---|---|---|
| Prompts | Notify, progress, key hint, small pick list | ox_lib, themed once |
| In the world | Target eye, radial menu, bubbles over heads | One style. No typing. |
| Screens | MDT, medical chart, fingerprint, garage, shop | Inside the phone, the tablet or a placed computer |

Prompts come first. A player sees a notification hundreds of times a night and opens the MDT a few times.

## 9a. The ten prompts and the one-way rules. LOCKED 29 Nov.

The planner read all 23 Qbox scripts. 17 have no screen of their own and take everything from ox_lib. So these ten prompts, done once, bring most of the city into the look.

### The ten prompts

All use the tokens in section 5 and the pill shape in section 8. Day and night both.

| Prompt | Look |
|---|---|
| Notification | A pill. A small dot on the left: green for good, red for bad, quiet text colour for plain. Title in bold, detail in quiet text. Top right by default. |
| Key hint | A pill. The key sits in a smaller pill on the row colour, then the label. |
| Progress bar | A 22px-corner panel with a label and a pill track. The fill is the text colour. Never orange. |
| Progress circle | A round panel with a ring. The ring fill is the text colour. Number in the middle. |
| Menu panel | A 22px-corner panel. Title in a pill chip. Each option is a pill row, with its state in quiet text on the right. |
| Input box | The same panel. Field is a pill with a 1.5px line border. Two pill buttons: Cancel on the row colour, confirm in orange. |
| Confirm box | The same panel. One line of text. The same two buttons. |
| Skill check | A round panel with a ring. The zone to hit is orange, because it is the thing to press. The key sits in a pill in the middle. |
| Radial | A round panel in wedges. The wedge under the pointer takes the row colour. Close sits in the middle. |
| Target eye | A dot that opens to a ring. Options are plain white words with no shape behind them. This is the one the owner used in game and approved. No pills here. Pills are for prompts that sit still. The target sits over whatever the player is looking at, so it carries the least. |

One orange thing per prompt, at most. A progress fill is not an action, so it is not orange.

### One way to do each thing

The scripts look alike but each asks the player differently. 15 Qbox scripts float key text in the air to use a world object. Seven use bars and five use circles with no rule. Twelve use one kind of list menu and four use the other. This is what makes the city feel disconnected, more than colour does.

| The player wants to | Always use |
|---|---|
| Touch something in the world | Target eye. Never floating key text. |
| Do something to themselves or their car | Radial |
| Pick from a list | Menu panel (`lib.registerContext`) |
| Pick while watching it change, like paint or clothes | Side list (`lib.registerMenu`). Only here. |
| Wait under 3 seconds | Progress circle |
| Wait longer | Progress bar. It can be cancelled, unless cancelling would be a cheat, like being cuffed or being revived. |
| Type something | Input box |
| Do something that cannot be undone | Confirm box |
| Be told something | Notification. Top right by default. A player may move theirs. |
| Know a key they can hold right now | Key hint. Never for a world object. |

### How to apply the rules

- A rule change alters how a script plays. So it is one script per pull request, and the owner tries it in game.
- Start with the scripts that are already DPS: dps_police, then dps_medical.
- A Qbox script gets the rules when it is ported, not before. Do not sweep all 15 at once.

### What still has its own screen

Rebuilt from the kit, in this order, most seen first: target eye, HUD, police, ID card, scoreboard, store safe, lap races, welcome, phone and tablet.

The inventory is not on the list. It is React, the kit is Vue, and the owner already loves it. It takes the shared colours and nothing more.

## 9b. After the agent's review, 29 Nov

The agent reviewed 9a and was right on most of it. The planner wrote 9a without knowing the owner had already tried a quiet target in game.

**Settled, and already changed above**

- The target eye is plain words. No pills.
- A long wait can be cancelled unless that would be a cheat.
- Notifications default to top right. A player may move theirs.
- The inventory keeps its own build.
- The "YOU ARE DOWN" box in medical becomes key hints.

**OPEN: the owner decides**

1. **Our own build of the ox_lib screens.** The planner called the settings route "the lighter way" and asked it to carry all ten prompts. It cannot. It changes colour, corner size and font. It cannot change layout, sizes or positions, and it cannot split the one colour that ox_lib uses for the progress fill, the confirm button and the skill check zone. The layouts in 9a need our own build of ox_lib's web folder. That is a fork to keep.

   The planner's pick: yes, in two steps. The settings route now, so the city matches in colour, corners and font this week. Our own build after, and only of the web folder. The Lua stays stock so updates merge cleanly.

   Two things to check before the fork starts. How often does the web folder change, compared with the Lua? And which ox_lib is upstream now? On 27 Nov the planner saw the CommunityOx copy marked archived as of 28 April 2026. If updates still come almost daily, they come from somewhere else, and the fork should track that.

2. **Prompts in night colours always.** Day and night follow the game clock, so a cream prompt would not show on a dark street at night. It would still glare in a dark garage or a tunnel at noon. The planner's pick: prompts drawn over the world are always in night colours. Day colours are for inside devices only. That also means less to build.

**Known gap**

The menu panel (`lib.registerContext`) is mouse only today. Rule 4 wants keyboard and gamepad on everything. That can only be fixed in our own build. Until then the menu panel is the one exception to rule 4.

## 9c. The look, version 1. LOCKED 29 Nov.

**Replaced by version 2 in 9d on 30 Nov, wherever the two differ.** Kept here for what still stands: the colours, the haze, the tide.

**This replaces the table of ten prompts in 9a.** The one-way rules in 9a still stand. So does everything in 9b.

The owner saw 9a built and called it boring. He was right. 9a was ten boxes painted the same colour. The agent then built a second look in the ox_lib preview from the seven traits below. The owner approved it as version 1.

### The goal is synergy

Every prompt is a sibling of every other prompt. A method was studied from one outside reference. No look was taken from it.

### The vibe

Del Perro at dusk. A beach town. Warm, round, unhurried. Lit windows, a low sun, haze over the water.

### The seven family traits

Every prompt carries all seven.

1. **Round.** Circles and pills only. Nothing has a corner.
2. **Warm light.** Cream `#f2ead9`, never pure white.
3. **The sun.** A small circle filled orange into pink. It is the DPS mark and it shows in every prompt.
4. **One voice.** Titles in Unbounded, 600 and 800. Body in Roboto. Sentence case. Fonts ship inside the resource.
5. **Haze.** Things sit lightly on the world. Dusk navy at about 60 percent, fading at the edges. No hard solid boxes.
6. **Lit, not tinted.** The thing in focus lights up solid cream with navy text. Everything else stays in the haze.
7. **Tide.** Things drift in and settle, about 600ms, ease out. No snap, no bounce.

Solid orange `#ff7a45` keeps one job: "press this". One per prompt. The sun is the brand. Orange is the action.

### How each prompt wears them

| Prompt | Version 1 |
|---|---|
| Notification | A strip of haze from the right screen edge, fading out on its left. The sun at its right end with a navy glyph. Title in Unbounded, detail in Roboto. |
| Key hint | No box. The key in a small cream circle. The label in cream with a soft shadow. Several in one row, split by a dot. A title line can sit above them. |
| Progress bar | A horizon. One thin line. A small sun rides the front of the fill. Label above, percent at the right. |
| Progress circle | The sun as a ring that fills. |
| Menu panel and side list | A rounded pane of haze. Title in Unbounded. Rows have no background. The row in focus lights up cream and shows its action as one orange pill with a verb. |
| Input and confirm | The same pane. Fields are pills of faint cream. Cancel is plain text. Confirm is the one orange pill. |
| Skill check | A thin cream ring. The zone is orange. The key in the same cream circle. |
| Radial | A disc of haze. A sunset ring around the centre. The wedge under the pointer lights up. |
| Target eye | Plain words. Unchanged. |

### The family test

For each prompt, tick the seven traits. A prompt missing two or more is not finished. Then put all of them on screen together. If one looks like a guest, fix that one.

### Fixes owed on version 1

1. The sun reads as red, so good news and bad news look alike. Warm it: start from a golden orange so it reads as a sunset. Keep bad news clearly red.
2. The dot beside the menu title reads like a recording light. Make it a real small sun or remove it.
3. Notifications sit on top of the game's own cash and job text in the top right. In game, either hide that native text or start the stack below it.
4. A pane that holds reading text, like the menu, wants slightly stronger haze than a strip does. Try 68 percent.
5. The lit wedge on the radial has not been shown yet.

### Still to come

Version 1 has been seen in the preview only. It is proven when the owner has used it in game.

## 9d. The look, version 2. Chosen by the owner 30 Nov.

**This replaces 9c wherever the two differ.** The one-way rules in 9a still stand. Written by the code agent, who built it, from the values in `dps_hud`.

The owner built the HUD by looking, in a moving preview and in game, and chose this look from three shown side by side. He then asked for the prompts to change to match the HUD, not the other way round. So this is the look for everything.

### What changed from version 1, and why

| Version 1 said | Version 2 says | Why |
|---|---|---|
| Round. Nothing has a corner. | **Blocks, joined in a row, with soft corners only at the outer ends.** | The owner asked for "blocky, but not hard corners". A joined bar reads as one tool, not five icons. |
| Sentence case, in Unbounded and Roboto. | **Short labels in narrow slanted capitals.** | Readable at a glance at a small size. Chosen by the owner over an upright face. |
| Orange means "press this" and nothing else. | **Orange is also a level.** | These are tools. The orange fills a segment and drains as it gets worse. |
| The thing in focus lights up cream. | Unchanged for menus. **For a status, the level is the fill, and a change is what catches the eye.** | A status is read, not selected. |

Unchanged from version 1: cream `#f2ead9`, navy `#0e1a2b`, the haze, the tide, no blur, and fonts shipped inside the resource.

### One rule a player learns once

**Left is me. Top left is where. Right is my vehicle.**

### The values

All sizes are in units of one 1080th of the screen's height, written `u`. So everything scales together. Every part is placed from the game's safe area, so the HUD follows the screen size, the screen shape and the player's safe-zone setting. The line is 1080 high and up.

| Thing | Value |
|---|---|
| Label face | Barlow Condensed, italic, 600 and 700, capitals, letter spacing 0.03em. Open Font License. Shipped in the resource. |
| Numbers | Unbounded 800. Speed, heading, height. Unchanged from version 1. |
| A segment | 34u high. Corner 11u at the outer ends of a row, square where two join. A 2u gap between segments. |
| Ground | Haze, `rgba(8, 16, 28, 0.6)` |
| The fill | `#ffc24a` to `#ff8a3d`, left to right. Its width is the level. |
| The edge that stays | A 2u line of `#ff8a3d` along the bottom of every segment |
| Low | The fill deepens: `#ff8a3d` to `#ff5c8a` |
| Critical | `#e5383b` |
| The waypoint mark | `#ff5c8a` |

### How a status behaves

A status is a tool. The design is what it does.

| When | What it does |
|---|---|
| It is fine | Full and orange. Health and armour are always on the strip. Anything else is not on screen at all. |
| It drops by 3 percent of the whole or more | Two quick flashes, 520ms. Slow change, like hunger, does not flash. |
| It passes its low mark | The fill deepens to red |
| It goes critical | It pulses **three times**, then holds steady red. It flashes again only if it gets worse. A pulse that never stops wears on a player and stops being read. |
| It matters again, or stops mattering | It slides onto the end of the strip, or off it |

### The parts

| Part | Where | What |
|---|---|---|
| **The map** | Top left | The game's map, round, inside a ring. Its own thing: it is the same in everything, and never carries numbers. |
| **The compass** | On the ring | N, E, S and W on see-through orange circles, `rgba(255, 138, 61, 0.5)`. North is the solid one. A tick every 15 degrees. |
| **The place** | Under the map | The street, then the area and the postal code, in the label face |
| **The job line** | Beside the map | One line, small, in the label face. Readouts under it. |
| **The status strip** | Bottom left | One joined bar. An icon and a word in each segment. |
| **The command window** | Bottom left | Opens on T on the same strip and joins its front. The strip slides over. There is no chat feed. |
| **The vehicle's bar** | Bottom right | The mirror of the strip. Fuel is a segment whose fill is the level. Speed is the end block, with a line under it that grows with speed. A trouble with the vehicle joins only while it matters. |
| **The half moon** | Over the vehicle's bar | Only in a boat or an aircraft. The front half of a compass, 236u by 118u, turning under a fixed marker. Eight points as plain letters. The heading as one number. A mark for the waypoint. In an aircraft, a horizon line. In a helicopter under five metres a second, a hover dot. |

### Each thing has a lane

Measured with `web/zones.html` in `dps_hud`, which puts everything on screen at its fullest and reports any two things that touch. Clean at 1280x720, 1440x1080, 1920x1080, 2560x1440 and 3440x1440.

| Lane | What lives there |
|---|---|
| Top left | Map, place. Job line beside it. |
| Right edge, from the top down | Notifications |
| Right, at the middle | Key hint |
| Bottom middle, the upper lane | Progress bar |
| Bottom right | Warnings, the half moon, the vehicle's bar |
| Bottom left | Command window, status strip |

### Two rules for notifications

1. **At most four show.** Older ones fold into one line, "+2 more". Five fit by measure. Four leaves room for a title that wraps.
2. **A notification gives way before a key hint does.** A key hint is something to act on now. A notification is something that happened. The stack never grows into the key hint's lane.

### The prompts, to be restyled to match

Version 1's table in 9c no longer holds. Each prompt is to be redrawn from the values above: a block on haze with the orange edge, the title in the label face, soft corners at the outer ends. The notification joins the right screen edge. The key is a square of the fill colour joined to its label. The progress bar is a segment whose fill is the progress. This is the next job, in the ox_lib preview first.

### The family test, version 2

Put the HUD and every prompt on screen together. Each one shows: the haze, the orange edge, the label face, soft outer corners. If one looks like a guest, fix that one.

### Where it stands

| Part | Seen in game by the owner |
|---|---|
| The round map, the ring, the compass, the place, the layout tool | Yes, on a 2560x1440 screen |
| The status strip, the vehicle's bar, the half moon, hover | Not yet. On the test server. Seen in the preview. |
| The prompts restyled | Not started |

Not yet seen: a second screen size in game. Not yet measured: the cost in frame time.

## 10. Devices

- **System apps match.** Police, medical, city and settings apps use the kit.
- **Other apps may keep their own identity.** A player's restaurant app can carry its own brand inside the phone frame. That is on purpose. It makes the phone feel like a real device.
- **The frame is always ours.** Status bar, home, close and back behave the same in every app.
- **A player's phone is theirs.** The audit found each player can pick their own theme, colours and wallpaper. That is fine and it stays. A real phone works that way. What we change is the default a new character starts with, so the first thing they see is DPS. We do not lock it.
- **Apps load the shared sheet.** The phone tells an app only "light" or "dark", not the colours. So a DPS app must not carry its own copy of the look. It loads the one shared sheet from `dps_lib` and picks the token set from the light or dark signal.

## 11. Quick and full

A big screen has a light version for the common case.

| Full | Quick |
|---|---|
| Inventory | A small strip for use, give and drop |
| MDT | Run a plate or a name from the car |
| Medical chart | A glance at one patient's state |

The quick version is a kit part too. It is not a second screen with its own code.

## 12. The audit, done 29 Nov

| Read | Found | What follows |
|---|---|---|
| ox_lib | Themed since 27 Nov by a style file over the built screens. Two steps to redo at each update, and it fails silently. A lighter way exists: one small settings edit for colours, font and corners, plus a much smaller style file. | Move to the lighter way after one test in game. |
| sd-phone and sd-tablet | No server-wide colour or font setting. Nine named colours in the style file. Font is Inter. One shared open source for both. | Our own build from source, one small patch. Not an override that has to be redone twice at every update. |
| evolent_devices | Not on the test server. Not read. | Read it from GitHub: `evolent-labs/evolent_devices` and `evolent-labs/evolent_devices_example_app`. |
| DPS stylesheets | dps_inventory, dps_police, dps_welcome and ox_target each carry their own. None uses the shared sheet. | The first real job. See section 14. |
| Haze and grain | Not measured. | Parked until the texture round. Needs the owner in game. |

Not verified by the agent, and still owed:

- The lighter ox_lib way, tried in game.
- The phone's source. Only the README was read. The two findings about player themes and the light or dark signal rest on it, so read the source before any patch is planned.
- Anything about evolent_devices.
- Whether one resource's screen can load a style sheet from another resource on Enhanced. Section 10 depends on it.

## 13. The kit

It lives in `dps_lib`. Vue 3, the owner's choice of framework. A script picks parts and passes data. It does not style them.

Parts, in the order they are needed:

1. Tokens for day and night, in one shared sheet
2. Panel, with the signature shape
3. Row and list
4. Button. One primary per screen, the rest quiet.
5. Key hint chip
6. Notification
7. Progress
8. Form field
9. Tabs
10. The focus system for keyboard and gamepad
11. The device frame

Another server owner should be able to change the whole look by editing the token file and nothing else.

## 14. Order of work

One step open at a time. The owner marks each one proven.

**Can start now. None of it depends on an OPEN choice.**

1. Confirm a screen in one resource can load the shared sheet from `dps_lib` on Enhanced.
2. Point dps_inventory, dps_police, dps_welcome and ox_target at the shared sheet for colours and font. Same look as today, one source. No redesign.
3. Try the lighter ox_lib way in game.
4. Read the phone's source and evolent_devices.

**Waits for the rounds.**

5. Signature shape, day and night, the outline, the phone font.
6. Prompts: notification, key hint, progress.
7. The kit parts 2 to 9.
8. The focus system.
9. First rebuilt screen: the police fingerprint and heli camera screens. They are small, they are the oldest, and they were just made safe.
10. Our own phone build with DPS defaults. Then system apps one at a time.
11. The base game's own pause menu, map and settings. Last, and only if the owner still wants it. It is a big job.

## 15. A screen is done when

- It uses only kit parts and tokens.
- Exactly one thing is orange.
- It reads well in day and in night.
- Every action can be reached with a keyboard alone and with a gamepad alone.
- Nothing from a player or the world is written as HTML.
- It closes the same way as every other screen.
- It has been seen in game by the owner.

## 16. The rounds

The owner and the planner settle one thing per round. The planner draws options, the owner reacts, the planner redraws, the owner says "lock it". Only then is it written here as LOCKED.

| Round | What | State |
|---|---|---|
| 1 | Signature shape | LOCKED: Pill |
| 2 | Day and night, or night only. The orange outline. | LOCKED: both, outline removed |
| 3 | Every ox_lib prompt, and one way to do each thing | LOCKED. See section 9a. |
| 4 | One full panel with rows and a button | LOCKED. It is the menu, input and confirm panels in 9a. |
| 5 | The device frame and the phone font | Not started |
| 6 | One real screen: the fingerprint scanner | Not started |

The direction sentence in section 3 is LOCKED.

Unlocked by rounds 1 and 2, and free to build: day and night tokens in the shared sheet, removal of the outline, and the kit's panel, row, button and tag in the pill shape.

## 17. Source

The method was studied from the nopixel V post "Visual Design Language", 3 Sep 2026: https://www.nopixel.net/?post=development-update-3-visual-design-language

Only the method was taken. No layouts, colours, shapes or wording.
