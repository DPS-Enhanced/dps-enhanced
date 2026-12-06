# wasabi_banking, drawn in the DPS look

Our own screen for [wasabi_banking](https://docs.wasabiscripts.com/core-ui-series/wasabi-banking/)
2.0.2. Wasabi's back end does the banking; this page is what the player sees. It replaces the page
Wasabi ships, so no Wasabi logo and no Wasabi layout show anywhere.

**Wasabi's script is not here.** It is a paid, locked resource. Get it from Wasabi Scripts. Only
the page and its fonts are ours.

## What is in here

| File | What it is |
|---|---|
| `ui/build/index.html` | The whole screen: bank, ATM, admin and printed statement, in one file |
| `ui/build/fonts/` | Barlow Condensed, Unbounded and Roboto, shipped with the page (nothing loads from the internet) |

## What the player sees

| Where | Screen |
|---|---|
| A bank teller | The bank terminal: accounts on the left, the balance, deposit, withdraw and transfer, then tabs for overview, statements, cards, savings, loans, shared accounts and members |
| An ATM | The ATM's own screen: insert card, pick a card, PIN pad, withdraw or deposit with quick amounts |
| `/bankmenu` (staff) | Bank admin: find a player's accounts, freeze or unfreeze, read statements |
| A statement item | The printed statement, on paper |

The look is version 2 of the DPS design language (`docs/design-language.md`, section 9d): blocks with
soft outer corners, the orange edge, slanted capital labels in Barlow Condensed, numbers in
Unbounded. Orange fills only the one main action on a view, and is a level on the credit score,
the savings cap and a card's daily limit. The screen opens inside a device frame, per rule 5.
Anything from a player or the game is written as text, never as HTML (rule 7).

## How it talks to Wasabi

Wasabi's Lua is locked, so the page uses the same messages Wasabi's own page used. Nothing in
Wasabi changes.

| Way | Names |
|---|---|
| Lua to page | `SHOW_BANKING`, `SHOW_ATM`, `SHOW_ADMIN`, `REFRESH_BANKING`, `SHOW_RECEIPT`, `HIDE_BANKING` |
| Page to Lua | `REFRESH`, `CLOSE_UI`, `GET_LOCALES`, `NUI_NOTIFY`, `DEPOSIT`, `WITHDRAW`, `TRANSFER`, `CREATE_CARD`, `EDIT_CARD`, `DELETE_CARD`, `CHANGE_PIN`, `SAVINGS_DEPOSIT`, `SAVINGS_WITHDRAW`, `CREATE_SAVINGS`, `REQUEST_LOAN`, `PAY_LOAN`, `CANCEL_LOAN`, `CREATE_SHARED`, `LIST_SHARED_USERS`, `HIRE_USER`, `REMOVE_USER`, `PRINT_RECEIPT`, `ATM_INSERT_CARD`, `ATM_USE_CARD`, `ATM_PIN`, `ATM_WITHDRAW`, `ATM_DEPOSIT`, `ADMIN_SEARCH_ACCOUNTS`, `ADMIN_FREEZE`, `ADMIN_UNFREEZE`, `ADMIN_VIEW_TRANSACTIONS` |

Words come from Wasabi's own locale file (`GET_LOCALES`), so the screen and Wasabi's
notifications say the same thing. A Wasabi update that renames a message would break a screen;
check this list against their new page after every update.

## Install

1. Install wasabi_banking as Wasabi's notes say.
2. Copy `ui/build/index.html` and `ui/build/fonts/` over the same paths in `wasabi_banking`. Wasabi's
   own `ui/build/assets` and `logo.png` can stay; nothing loads them.
3. Restart the server.

After a Wasabi update, copy these two again: the update puts their page back.

## Preview in a browser

Open `ui/build/index.html` from a local web server. With no game around it shows sample data:
`#main` for the bank, `#atm` for the ATM (PIN 1234), `#admin` for the admin screen.

## Not seen in game yet

Built and on the test server on 6 December 2026. Not yet opened in game.
