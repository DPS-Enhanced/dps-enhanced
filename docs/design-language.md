# DPS design language

From the planner, for the code agent. Written 29 Nov 2026. Updated the same day with the agent's audit.

**Status: proposal.** The owner has said yes to the approach. The look itself is being worked out between the owner and the planner in rounds. Nothing in a round is built until the owner says "lock it" and it is written here as LOCKED. Everything marked OPEN is not yet decided.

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

**OPEN: the owner writes the final sentence.** The planner's draft:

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

### Day (new, proposed, OPEN)

The same roles with the surfaces flipped. Values are a starting point. Check contrast before settling them.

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

`dps.css` puts a 2px orange outline on every panel, and the ox_lib style file does the same. The agent's audit calls it too loud. The planner agrees. **Proposed: remove it everywhere.** Orange is kept for rule 1. OPEN until the owner says so.

## 6. Type

Roboto, as now. Two weights. Sentence case on every label and heading. No all caps.

**OPEN:** the phone and tablet use Inter. Either they move to Roboto, or the phone keeps Inter as "the phone's own font", the way a real phone has its own. The owner picks in a round.

## 7. Texture

A separate layer under the panel, never over text. Proposed: a soft warm haze and a light paper grain. No scanlines and no neon. Every texture can be turned off in one setting for players on weak machines.

Not measured yet. It needs a frame count in game with the effects on and off.

## 8. The signature shape

**OPEN: round 1. The owner picks one.** The planner drew four on the DPS colours for him to choose by eye.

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
| 1 | Signature shape | OPEN |
| 2 | Day and night, or night only. The orange outline. | OPEN |
| 3 | Notification, key hint, progress | Not started |
| 4 | One full panel with rows and a button | Not started |
| 5 | The device frame and the phone font | Not started |
| 6 | One real screen: the fingerprint scanner | Not started |

Also open: the direction sentence in section 3.

## 17. Source

The method was studied from the nopixel V post "Visual Design Language", 3 Sep 2026: https://www.nopixel.net/?post=development-update-3-visual-design-language

Only the method was taken. No layouts, colours, shapes or wording.
