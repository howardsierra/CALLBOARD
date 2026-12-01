# App panels: source

The Twitch, Discord, X, Reddit, Press, Dating, Browser, Instagram, Private Photos and Fan Platform panels are built from here into the presets.

- `css/` has one stylesheet per app, plus `00-base.css`, which every panel shares.
- `build.py` holds the regex scripts (inline fixes, rows, shells, stylesheets) and the new prompt lines. It swaps them into a preset:

```
python3 dev/apps/build.py <source preset.json> <output preset.json> full|lite|lab
```

It replaces any earlier app-panel scripts, so it can be run again on its own output after a CSS change (change the version line in `VERSIONS` first).

## Rules the stylesheets follow

SillyTavern runs every message stylesheet through an older CSS parser, puts `.mes_text ` in front of each selector and adds `custom-` to class names.

- No nesting, `@container`, `@layer`, `@property` or `@starting-style`. `@media`, `@supports` and `@keyframes` are fine.
- No URLs in declarations. They are dropped when external media is blocked.
- Looping animations only on the newest message: write the selector with `:is([class~="last_mes"] *)`.
- Things that only make sense with the Suite: `:is(body[class~="cb-apps"] *)`.
- The Suite turns both into plain class selectors when it loads the sheet once for the page.
- Generic rules in `00-base.css` use `:where()`. Without the Suite every message carries its own copy, so a later message's base rules come after an earlier message's app rules.
- Don't put quote marks in a `data-` attribute. SillyTavern restyles quotes anywhere in the message HTML.

## Attributes the Suite reads (`src/apps.js`)

| Attribute | Meaning |
|---|---|
| `data-cb-app` | on the panel root: the app's name |
| `data-cb-row` | a row that a button reads its context from |
| `data-w`, `data-t`, `data-me` | who wrote the row, its text, and a button's own label |
| `data-n` | a count that a tap may bump |
| `data-cb-tap="liked {who}'s post: {txt}"` | a toggle; on the newest reply it also queues a note for the next message |
| `data-cb-group` | only one button in the group can be on (votes, polls, swipes) |
| `data-cb-d` | how much a tap changes the count (default 1) |
| `data-cb-draft="twitch: @{who} "` | puts a line in the message box |
| `data-cb-do` | `play` (replay a feed), `fold` (Reddit), `heart` (double-tap), `hearts` (fan live) |
| `data-cb-feed`, `data-cb-keep` | the scrolling feed that Replay plays, and rows it leaves in place |
