# 🎧 CALLBOARD

A modular SillyTavern roleplay preset, plus **CALLBOARD Suite**, an extension that gives the preset a stage manager's control board. Your host is Xavi, the stage manager: he runs the show from the wings, calls the cues and stays out of the story.

```
preset/CALLBOARD_v1_7_1.json        ← the full preset (prompts + all of its regex)
preset/CALLBOARD_Lite_v1_7_1.json   ← the Lite preset: same show, ~3k tokens instead of ~14.2k
preset/lumiverse/                   ← 🎧 CALLBOARD for Lumiverse (and lab/, the Lab for Lumiverse): native Lumiverse presets (see below)
preset/lab/                         ← 🧪 CALLBOARD Lab: an experimental copy for trying new ideas, including the 🎛️ Board Console and 🧠 Assistant Mode (see below)
preset/archive/                     ← every earlier version, from the v1.3.0.1 original to v1.7.0
index.js · style.css · src/         ← the CALLBOARD Suite extension (SillyTavern)
dev/                                ← build scripts: apps/ (the app panels' stylesheets and builder), boards/fix_stall.py, demihuman.py
spindle.json · lumiverse/           ← the CALLBOARD Suite for Lumiverse
```

## Full or Lite?

| | Full | Lite |
|---|---|---|
| Prompt tokens with the default toggles | ~14.2k | **~3k** |
| Core charters + prose rules | 15 separate prompts | merged into 🫀 The Charter + ✒️ Prose That Hits |
| Wings (all 14 + stackers) | ✓ | ✓ full strength |
| Trackers, boards, chat panels, press, Y2K Comms | ✓ on by default: Twitch, Discord, X, Reddit, Press | ✓ same formats, shorter explanations, off until you want them |
| 📣 Cue Calls · 🎟️ The Program | ✓ Everything / Visuals only | ✓ one compact Lite tier |
| CoT | Dramatic · Wholesome · Fantasy | one Lite CoT (≤120 words) |
| Xavi's Patter & Mood, Pop/Rock flavors | ✓ | his flirty default only |
| Hand-written HTML/JS visuals, EXTREME images, echoes | ✓ | — |

Lite is for cheaper models, small context windows, or long chats where every message counts. Both presets carry the same regex, and the extension works with either one.

## Setup

1. **Import a preset.** In SillyTavern, choose a Chat Completion API. Then import `preset/CALLBOARD_v1_7_1.json` (or the Lite one) from the preset dropdown (**AI Response Configuration → Import preset**).
2. **Allow its regex.** Every card, chat panel, STANDBY slip and the Program is drawn by regex that ships inside the preset. You don't import a separate bundle. SillyTavern ignores a preset's regex until you allow it, so say yes when it asks. You can also allow it under **Extensions → Regex → Preset scripts**. If you skip this step, the chat shows raw lines like `T>` and `CUE>` instead of cards.
3. **Install the extension (optional, recommended).** Go to **Extensions → Install extension**, paste `https://github.com/howardsierra/callboard`, then open the board from the wand menu or with `/cb`. If you skipped step 2, the extension's Notes tab catches it and allows the regex in one click.

## Dressing the stage

| Choose | Options |
|---|---|
| **Mode** (one) | 🎭 Impersonate: Xavi writes your character too; `[MANUAL: ON]` / `[MANUAL: OFF]` pauses and resumes it · 🖊️ Story Mode: you write your character |
| **Wing** (one) | 📱 Modern · 📟 Y2K · 🥂 Roaring Twenties · 🎩 Victorian / Gilded Age · 🎀 Regency · ⚔️ Westeros · 🏰 Medieval · 🐉 Fantasy · 🏯 Wuxia / Xianxia · 🌃 Urban Fantasy · 👻 Paranormal · 🚀 Sci-Fi / Space Opera · 🌆 Cyberpunk · ☢️ Post-Apocalyptic |
| **Stackers** | 🎓 College AU (on Modern or Y2K) · 🔮 Magic With Laws (on Fantasy, Urban, Paranormal or Wuxia) · 🐺 Omegaverse (on anything) |
| **Tracker** (matches the wing) | **Modern:** Modern, College, Y2K, Twenties, Urban, Paranormal, Sci-Fi, Cyberpunk, Post-Apocalyptic · **Period:** Westeros, Medieval, Fantasy, Wuxia · **Regency:** Regency, Victorian |
| **Model layer** (one or none) | Claude · GLM · MiMo · Kimi · Gemini · ChatGPT |
| **CoT** (one or none) | Dramatic · Wholesome · Fantasy |

Everything else is optional: boards, story systems, spotlight and fame, chat panels, visuals and content modules.

## 🎧 CALLBOARD for Lumiverse

Using [Lumiverse](https://github.com/prolix-oc/Lumiverse) instead of SillyTavern? Import [`preset/lumiverse/CALLBOARD_Lumiverse_v1_1.json`](preset/lumiverse/CALLBOARD_Lumiverse_v1_1.json) with **Preset → ⋮ → Import Loom JSON**. It's CALLBOARD v1.6.8 with all its regex, rebuilt the Lumiverse way:

- **🎛️ The Board** is one panel in **Configure Prompt Variables** with every pick-one choice as a dropdown: Mode, Wing, Tracker, Model, CoT, Cue Calls, Pacing, Difficulty, Sensory, and Xavi's Patter, Mood and Curtain. No extension needed.
- Everything else is an on/off block, grouped by section.
- The 📸 Stills Department and 🤫 Private Scenes are left out because they need SillyTavern extensions. 🌐 EXTREME Pollinations covers images.

Details in the [Lumiverse README](preset/lumiverse/README.md).

**CALLBOARD Suite for Lumiverse:** the board as a Lumiverse extension. It has Board chips, module switches with token costs, the checker with one-click fixes, and loadouts with the 16 starters. In Lumiverse, install from this same link, `https://github.com/howardsierra/callboard`, and grant the Presets permission. See [`lumiverse/README.md`](lumiverse/README.md).

The Lab has a Lumiverse build too, in [`preset/lumiverse/lab/`](preset/lumiverse/lab/README.md). Besides every Lab switch, it adds Lumiverse-only extras:
- ✨ Model Auto: reads your connection and picks the matching tuning.
- 🃏 Plot Twists on real dice rolls.
- 📣 Xavi check-ins every N replies.
- 🧭 Choice buttons: tap to send, ✏️ edit first, 🌿 branch the story, and 🎬 steer chips that add hidden director's notes.
- 🔁 a Fresh Take note that applies only on regenerate or swipe.
- Reply length, language and console skin on the Board.

## 🧪 CALLBOARD Lab

**CALLBOARD Lab** is an experimental copy of CALLBOARD for trying ideas before they reach the real preset. It's built on the full v1.7.1 preset, so everything there works the same. It imports as its own preset, so your normal CALLBOARD is never touched. Expect things to change, break, or disappear between versions.

- **Current:** [`preset/lab/CALLBOARD_Lab_v0_15.json`](preset/lab/CALLBOARD_Lab_v0_15.json). Older Lab versions are in `preset/lab/archive/`.
- **How to test:** import it, set it up like CALLBOARD, then open **🧪 Lab** on the board. Every Lab switch starts **off**. Light one, play a few replies, compare, then keep it or try the next.

What's in it:

| | |
|---|---|
| **Writing switches** | About 30 single-purpose fixes: POV Fusion, Anti-Robot, Say It Once, Fresh Traits, No Echo, Iceberg, Hidden Desires, Act on It, Strict Anti-Slop and more, each aimed at one habit (flat or robotic narration, parroting, stock phrasing, therapist-speak, crowded scenes) |
| **🧠 Assistant Mode** | A third **Mode** pick next to Impersonate and Story Mode. No scene: Xavi helps you directly, in whichever personality you have lit, with brainstorming, outlines, characters and cards, lore, "who knows what", critiques and module questions. Switch the scene modules off while you use it. Pick Impersonate or Story Mode again to go back to the show |
| **🎛️ Board Console** | The tracker and boards redrawn as a tap-to-open HUD: a one-line digest (time, place, mood, affinity) with drawers for cast, web, status, inventory and codex. Xavi's board notes, curtain, OOC asides, cue slips and the Program get drawers too. Older consoles fold up on their own. Four skins in the extension settings: Console, Minimal, Parchment and Neon. Auto matches the wing: Parchment for period wings, Neon for Sci-Fi and Cyberpunk |
| **On-screen effects** | 🎬 Scene Headers (a sky banner that follows the time and weather), 🗣️ Voice Tones, 🌅 Gradient Lines, ✉️ sealed Letters and glowing Terminals, 🔍 Hidden Layers (tap-to-reveal thoughts, tells and translations), ⚡ Kinetic Type, 📳 Push Notifications, 🎲 Chance Dice slips, 🆕 New Faces cards, 🪧 Immersive Objects |
| **Backstage** | 💭 Thought Cabinet (Xavi interviews a character after the prose), plus board drawers for 🫀 Heart Check, 🧥 Wardrobe and 📓 Xavi's Notebook |
| **Context savers** | Regex that trims old state blocks, cue legends, stylesheets and dice slips from the prompt so long chats stay lean |
| **Slots A–D** | Four empty prompts for your own rewrites of other presets' jailbreaks and prefills: an opening statement, a narrator's vow, a closing note and a prefill |
| **Model tunings** | 🧠 Remember, Don't Recite and 🎙️ Narration With a Pulse for Kimi K3, plus 🃏 Clean Handoff for MiMo 2.6 |

The full switch list, setup notes, ideas and credits (Princess Honey, LeForkoQuantum, Sola, Sun Rider, Deus Ex Machina, microcot by Stray, and Moirai Clause) are in the [Lab README](preset/lab/README.md).

## New in v1.7.1: Demihuman, and the board freeze fixed

- **🦊 Demihuman** (Setting section, right after 🐺 Omegaverse): a setting overlay that stacks on any wing, and on Omegaverse. Ears and tails give away what a composed face hides; senses, instincts and daily life fit the body; demihumans are slotted into the wing's period, law and class. The card and lorebook decide who is what. Your character is demihuman only if her persona says so. About 450 tokens when lit. In Full, Lite and the Lab. Details in the [Lab README](preset/lab/README.md#-demihuman-v014).
- **Fixed: generation stalled with the 🎓 University Board on.** Its display regex chained 46 fields that could each run across lines. While a reply streamed in, SillyTavern redrew the message on every token, and on a half-written board that regex tried an astronomical number of ways to match before giving up. The browser froze for well over 8 seconds per redraw. A board with one label worded differently froze it the same way. The 🌸 Uterus Tracker and 🩸 NOCTURNE boards had the same flaw on their real-sized boards.
  - All five board regexes now check for the closing tag first and read each field as exactly one line, in a single pass.
  - Every board redraws in under 20 ms at every point while streaming, and in about 1 ms when a label is off.
  - Complete boards read exactly the same values as before.
  - A board with a misworded label now shows as plain text instead of freezing.
  - Old chats keep working: the board format didn't change.

## New in v1.7: app panels 2.0

The ten app panels (💜 Twitch, 🎮 Discord, 𝕏 X, 👽 Reddit, 📰 Press, 💘 Dating, 🌐 Browser, 📸 Instagram, 🔒 Private Photos, 🫧 Fan Platform) were rebuilt. Same toggles and the same data lines, so old chats still draw. In Full, Lite and the Lab (v0.13).

**They look like the real apps now.** A few of the additions:

| Panel | New on screen | New lines the model can write |
|---|---|---|
| 💜 Twitch | a stream player with LIVE badge, viewer count and uptime; highlighted @mentions; animated bits, raids and TTS tips | `pin`, `poll`, `pred` (prediction), `hype` (hype train), `redeem` (channel points) |
| 🎮 Discord | server header, avatars with initials, role colors, a hover toolbar, animated typing dots | `embed` (link preview), `voice`, `thread`, `new` (unread line), `date` |
| 𝕏 X | verified badges, thread lines, a reply box | `poll`, `note` (community note), `trend` |
| 👽 Reddit | vote pills, nested comment threads, flair, an OP tag | `mod` (stickied mod comment) |
| 📰 Press | four real designs: red-top tabloid, pink gossip blog, glossy magazine with a drop cap, typewritten blind item | `ticker` (scrolling BREAKING line), `byline`, `tags`, `related` |
| 💘 Dating | a profile card, swipeable photos, a match screen | `compat` (a compatibility ring) |
| 🌐 Browser | a real window: tab strip, address bar, search box with a blinking caret, incognito theme | `notice` (paywall, cookie wall), `dl` (download bar) |
| 📸 Instagram | profile header, swipeable photo carousels, tap-to-open stories with a progress bar | `highlights`, `grid`, `reel` |
| 🔒 Private Photos | frosted photos that sharpen on tap, view-once labels | `react`, `typing` |
| 🫧 Fan Platform | voice memos that play (animated waveform, then the transcript), floating hearts on lives | `trans` (translation), `goal`, `pin` |

**They respond to taps** (needs CALLBOARD Suite 0.12+):

- **Buttons do things.** Like, repost, bookmark, follow, join, vote in a poll, upvote or downvote, react on Discord, swipe left or right, heart a message. The button lights up and the count moves.
- **Your taps reach the story.** On the newest reply, each tap is queued in a small tray above the message box (**📱 With your next message**). It goes to the model as a hidden note with your next message, so the story can react: your vote shows in the poll, someone notices the like. Tap ✕ to undo one. Up to six per message. Taps on older replies are just for show.
- **Reply inside an app.** Tap a compose box, a username or a reply button and a line such as `twitch: @pixelwitch ` appears in your message box for you to finish. You can also type these yourself, one per line: `twitch:`, `discord:`, `tweet:`, `reddit:`, `insta:`, `dm:`, `dating:`, `fan:`, `comment:`, `search:`. Your message shows it as a chip, and the model is told you typed it in that app. Typing them by hand works without the extension.
- **▶ Replay** on Twitch and fan livestreams plays the chat back message by message. A setting can do this automatically when a reply lands (off by default).
- **Double-tap** an Instagram photo to like it. **[–]** folds a Reddit thread.

Without the extension the panels look the same and the CSS-only parts still work (stories, voice memos, tap-to-reveal photos, hover states).

**They're much lighter.** Measured in SillyTavern 1.19.1 on a reply with a Twitch, a Discord and an X panel:

| | v1.6.9 | v1.7.0 |
|---|---|---|
| Time to draw one reply (this repeats on every streaming update) | 25 ms | 8 ms |
| HTML per reply | 43 KB | 13 KB |
| Stylesheet copies in a 31-message chat | 60 (811 KB) | 1, shared |
| Reloading that chat | 1.4 s | 0.8 s |

What changed:
- The panels use classes and one stylesheet per app instead of inline styles on every row.
- With the Suite, the stylesheets are loaded **once for the whole page**. Before, every message carried its own copy, and SillyTavern re-parsed it on every redraw. This also covers the Lab's Board Console and effects stylesheets. You can turn it off in the extension settings (**Faster drawing**).
- Three regexes that checked every character of a reply were rewritten. They took over half of the regex time.
- Looping animations run only on the newest reply.
- In the Suite: the image hydrator no longer scans the whole chat on every streaming update.

## New in v1.6

**v1.6.9:** themed boards, choices and director shortcuts (Full, Lite and the Lab)
- **New boards** (Trackers & Boards section; each is drawn by its own regex, and older boards are dropped from the prompt after four messages):
  - **🌸 Uterus Tracker**, Light or Dark, pick one: your character's cycle, fertility, pregnancy and recovery, with symptoms, cravings, events, and notes from Dr. Graves.
  - **🎓 University Board**, Light or Dark, pick one: a student portal for {{char}} (GPA, exams, focus and stress meters, a countdown to the end of term) and **The Leak**, Wisteria and Lotus's campus gossip feed.
  - **🩸 NOCTURNE**: a vampire board for {{char}}: moon and sunrise clock, thirst, humanity and temptation rings, the bond ladder from Prey to Eternal, powers, hunters, masquerade risk, an omen, and a tasting note.
- **🧭 Choices:** the reply ends with two to four options as buttons. With the CALLBOARD Suite (0.11+):
  - Tap a choice to send it.
  - **✏️** puts it in your message box to edit first.
  - **🌿** branches the chat at that reply, with the choice ready.
  - **🎬 steer chips** (slow down, raise the stakes, more dialogue, Xavi weigh in, and more): up to three ride along with your next reply as hidden director's notes.
  - The buttons only work on the newest reply. Old choice lists are dropped from the prompt.
- **🎬 Director shortcuts:** put one on its own line in your message. It shows as a chip on screen and reaches the model as a clear direction. No extension needed.

  | Type | Does |
  |---|---|
  | `>> two hours later` | cut ahead |
  | `<< the night they met` | open with a flashback |
  | `@Kael` | give Kael the spotlight |
  | `!!` or `!! the bridge gives way` | raise the stakes |
  | `~~` | slow down and stay in the moment |
  | `??` or `?? is he lying` | Xavi answers out of character, then the scene goes on |
  | `\|\|text\|\|` (anywhere) | a blurred spoiler you tap to reveal |

**v1.6.8:** fixes and polish, borrowed from the presets reviewed for the Lab (Full and Lite)
- **🎨 Colored Dialogue actually shows its colors now.** SillyTavern paints quoted speech in its own quote color, which beat the `<span>` colors the preset asked for. Dialogue now uses `<font color>`, the one form SillyTavern lets win, and a regex converts older span colors too. Each speaker keeps one color for the whole chat, and no two share one.
- **Fenced blocks render.** If the model wraps the state block, a panel or an HTML artifact in a ``` code fence, it's unwrapped and drawn instead of showing as code.
- **Stray reasoning folds away.** Reasoning that ends with `</think>` but never opened one (common when the opener sits in a prefill) goes into Xavi's foldout and stays out of the prompt.
- **Captioned scene breaks:** `↷ Three days later · the harbor`, `⁂ Westbrook, midnight` or `--- Act II` draw a labelled divider.
- **Time-of-day icons** on the tracker's time line: 🌅 🌤️ ☀️ 🌇 🌙, from words like "dusk" or clock times like "11:40 PM".
- **Older dialogue colors are left out of the prompt** after six messages, to save tokens.

**v1.6.7:**
- **Two Kimi K3 switches** that stack on ⚙️ Model — Kimi (Full and Lite), right under the model layer on the board:
  - **🧠 Remember, Don't Recite:** for when narration keeps restating everything it remembers (clothes, the room, the time, earlier lines). The model still keeps track of all of it, but only brings up what the moment needs, at most one callback per reply.
  - **🎙️ Narration With a Pulse:** for when narration reads flat or report-like next to good dialogue. Narration takes on the POV character's mood, picks a telling detail instead of listing everything, and drops "she noted / registered" and clinical numbers.
- The Kimi model layer now covers K3 as well as K2.5 Thinking.

**v1.6.6:**
- **🤫 Private Scenes runs itself.** With 🤫 Private Scenes lit, the model starts a private scene when the story cuts to one and ends it when the story goes back out, and it marks short private moments (a whisper, a passed note) inside a busier reply. You get an Undo every time. Needs Private Scenes 0.11 or later.

**v1.6.5:**
- **🤫 Private Scenes:** works with the [Private Scenes](https://github.com/howardsierra/summary-books) extension, so secrets stay secret on every panel, board and headline. See [Private Scenes](#-private-scenes) below.

**v1.6.4:**
- **🍀 Clover orders are drawn by Revamped Image Gen itself** (version 1.1 or later). The order becomes an image tag in your message, so you get its placeholder, Cancel, retries and Edit, and the image still lands if you switch chats while it develops. With an older Revamped Image Gen, CALLBOARD draws it the v1.6.3 way.
- **Mix your own image formats freely.** You can turn on **Process image tags in my messages** in Revamped Image Gen (Settings → Behaviour) and use `[IMG: …]`, `<image>…</image>` or full image tags in your own messages too. If its **Clover `<ooc>`** capture rule is also on, Revamped Image Gen draws `Image generation:` orders and CALLBOARD steps aside, so every order is still drawn exactly once.
- **Restyles use the right photo:** a Restyle order that names nobody asks Revamped Image Gen for the character's reference photo.

**v1.6.3:**
- **🍀 Clover orders go straight to Revamped Image Gen.** With CALLBOARD Suite and Revamped Image Gen installed, a pasted Clover order is sent to the image generator the moment you send your message: Clover's own text, minus the `<ooc>` wrapper, the `Image generation:` command and `--ar` (which becomes the aspect ratio). The image appears under your message, and the chat model is told it's already drawn, so you get exactly one image per order.

**v1.6.2:**
- **🍀 Clover OOC:** paste prompts from the [Clover OOC](https://github.com/aceeenvw/clover-ooc) library (by **aceenvw**) straight into the chat, and they become images. See [Clover OOC prompts](#-clover-ooc-prompts) below.

**v1.6.1:**
- **🖥️ Pure HTML** now uses photos: with the 📸 Stills Department on, image tags go wherever a real photo would be (inside a text thread, a feed post, a corkboard, a police file) or between artifacts.
- **More artifacts per reply:** usually 3–6, up to 8 on busy beats (was 1–4).
- **Raise the photo limit** in Revamped Image Gen: set **Max images per reply** in its Settings → AI instructions. CALLBOARD's Notes tab reminds you when it's low.

**v1.6.0:**
- **📸 Stills Department:** images through the Revamped Image Gen extension, with reference photos (below). It's a pick-one with the EXTREME Pollinations loader.
- **🫰 K-pop Idol** flavor for the Fame Engine, and the **🫧 Fan Platform** panel (an idol's paid chat and livestreams).
- **🖥️ Pure HTML** mode: every reply told through in-world objects, with no prose.
- **⚙️ Gemini** and **⚙️ ChatGPT** model layers.
- **📌 Callboard Notice:** an empty user-role slot at the very end of the prompt, for your own text. Post-History Instructions sits in its standard spot after Chat History.
- **HTML modules:** a layout rule so phones and documents can't squash into a sliver. Length limits are loosened, so a long thread, feed or document can run in full when it *is* the scene.
- **Sturdier panels:**
  - a stray trailing `|` no longer breaks a line, in any panel
  - optional last fields can be left out
  - Instagram usernames drop a stray `@`

## 🍀 Clover OOC prompts

[Clover OOC](https://github.com/aceeenvw/clover-ooc) by **aceenvw** is a library of image-generation prompts for roleplay: a catalogue of directed shots, scenes, restyles, poses, outfits, hair, makeup, wardrobe pieces, camera terms and effects. Its prompts are `<ooc>Image generation: …</ooc>` blocks you paste into the chat, and its guide says your preset must teach the model to treat those blocks as image orders. **🍀 Clover OOC** does that.

1. Light an image engine (**📸 Stills Department** with Revamped Image Gen, or EXTREME Pollinations) and **🍀 Clover OOC**.
2. Copy a Clover prompt **unchanged**, including the `<ooc>` tags, and send it on its own or at the end of your message.
   - **With CALLBOARD Suite + Revamped Image Gen installed** (the default): the order goes **straight to Revamped Image Gen** as you send it. Its placeholder shows while the image develops (Cancel and retry work as usual), and the finished image appears under your message, even if you've switched chats meanwhile. The chat model sees that it was sent and doesn't draw it again: a block sent on its own gets at most a line from Xavi, and an appended block lets the story continue. If the direct send fails, the chat model draws it instead. To turn direct sending off, untick it in Extensions → CALLBOARD Suite.
   - **Without them:** the chat model fills the order itself, as described below.
   - **On its own:** the reply is just the image.
   - **Appended to an in-character message:** the story continues, and the image lands at the beat it shows.

How each kind of Clover entry is used:
- **Catalogue briefs** ("think like a director…") are applied to the **current moment** of your story.
- **`SCENE:`** prompts are staged with your characters cast by first name instead of "a figure".
- **Fragments** (`pose:`, `clothes:`, `hairstyle:`, `makeup:`, effects, camera) are kept word for word and assigned to named characters. `clothes:` dresses them for that image only.
- **`--ar X:Y`** sets the aspect ratio.
- **Sent straight to Revamped Image Gen,** the prompt is Clover's text exactly as written, so its reference photos only kick in for names that appear in it. Add a name inside the block (for example a first line `Ciara:`) when you want her reference used. A Restyle that names nobody gets the character's photo automatically.
- **Using other image formats in your own messages too?** Turn on **Process image tags in my messages** in Revamped Image Gen. Either extension may then draw a Clover order, never both: with Revamped Image Gen's **Clover `<ooc>`** capture rule on, it takes the `Image generation:` orders and CALLBOARD handles the rest.
- **Restyle** prompts transform a named character's **reference photo**. Revamped Image Gen sends the photos in its Refs tab, not images attached to a chat message, so name the character ("Ciara") and make sure she has a reference.

Characters never react to the order, and it's never quoted back. Clover's prompts belong to aceenvw: see their [license](https://github.com/aceeenvw/clover-ooc#-license). CALLBOARD only teaches your model to read them.

## 🤫 Private Scenes

[Private Scenes](https://github.com/howardsierra/summary-books) marks parts of your chat as private between certain characters, or as common knowledge (news, announcements, rumors), and keeps the story's memory in a lorebook. CALLBOARD and Private Scenes work together:

1. Install Private Scenes (Extensions → Install extension → `https://github.com/howardsierra/summary-books`).
2. Light **🤫 Private Scenes** under Story Systems (Full and Lite).

With it lit:
- **Every panel keeps the secret.** Texts, feeds, comments, the browser, press clippings and fan chats only hold what their author knows. A secret reaches a headline or a post only by leaking, and a leak has fallout.
- **Boards follow knowledge.** Affinity, mood and the relationship web move for a character only on what she knows.
- **DMs and Private Photos are private by nature,** even without marking them, until someone shares a screenshot or gets caught.
- **News and rumors travel.** Anyone can gossip about common knowledge, and the press can run it.
- **Scenes start and end on their own.** When the story cuts to a private moment (a closed door, a pulled-aside talk, a phone call), the model starts a private scene for the people there, and ends it when the story goes back out. A small notice says so, with **Undo**. Your own `@scene` / `@endscene` always win.
- **Short private moments inside a reply.** A whisper under the music or a text only she reads gets marked as private on its own, tinted violet with the names of who's in on it. The rest of the reply stays public.
- **One clock.** The tracker continues from Private Scenes' story time and place.
- **When a secret gets out,** a 🤫 cue tells you who found out, so you can record the reveal in Private Scenes.

What the extensions do for each other:
- **Board:** a 🤫 cue in the marquee shows the private scene that's running, or how many secrets the chat keeps. Tap it to open *Who knows what*.
- **Notes:** warns you if the toggle is lit without the extension, and suggests lighting it when a chat already has secrets.
- **Private Scenes reads CALLBOARD's tracker card** for the story clock, with no extra generation.
- **Its summaries and leak checks read CALLBOARD replies as plain text.** Panels become short lines; HTML, images, cue lines and the CoT are left out. That saves tokens and keeps a cheaper sidecar model on track.

## 📸 Stills Department (images with Revamped Image Gen)

An image module built on the **[Revamped Image Gen](https://github.com/howardsierra/revampedimagegen)** extension: real reference photos, Nano Banana / GPT Image and other providers, a queue, a gallery, and a full-screen viewer. Install that extension, then light **📸 Stills Department** (it's a pick-one with the EXTREME Pollinations loader).

- **The extension owns the mechanics.** Its injected "[Image generation is available.]" block supplies the tag format, the per-reply limit, the names that have reference photos, and your example prompts; the Stills Department tells the model to follow it exactly (with the default tag format as a fallback if you turn those instructions off).
- **CALLBOARD adds the direction:**
  - when to shoot (reveals, entrances, outfits, performances, peaks, aftermaths, or whenever you ask)
  - first names for everyone in frame, so reference photos match
  - continuity: current outfits, hair, injuries, time and weather
  - a default style for each of the 14 wings (period oil portrait for Regency, xianxia key art for Wuxia, neon noir for Cyberpunk, glossy concept photos with K-pop Idol…)
  - aspect ratios by shot type
  - in-story photos (Instagram, private photos, photocards) generated as the actual photo, right after their panel
  - a 🖼️ cue slip before each image when Cue Calls is lit
- The extension's Notes tab flags it if Revamped Image Gen isn't installed or enabled, or if its AI instructions are off.

## New in v1.5: apps

Five new regex-drawn panels for modern wings, all off until you switch them on, in both Full and Lite:

| Panel | Tag · prefix | What you see |
|---|---|---|
| 💘 Dating App | `[[DATING]]` · `DT>` | Profile with photos, prompt answers and detail chips, an "It's a Match!" banner, and the first chat |
| 🌐 Web Browser | `[[BROWSER]]` / `[[INCOGNITO]]` · `BR>` | Tabs and address bar, searches with revealing autocomplete, results, an open page, and **browsing history**; a dark window for incognito |
| 📸 Instagram | `[[INSTA]]` · `IG>` | Profile header, feed posts (carousel, likes, caption, comments) and stories |
| 🔒 Private Photos | `[[PRIVATE]]` · `PX>` | A private thread between partners: photos are frosted tiles you **tap to reveal**, with view-once/replay and "took a screenshot!" alerts |
| 💎 Creator Page | `[[CREATOR]]` · `CR>` | A subscription page: free posts, 🔒 locked posts you can tap to peek, tips, fan DMs, pay-per-view messages and an earnings line |
| 🫧 Fan Platform | `[[BUBBLE]]` / `[[LIVE]]` · `FP>` | An idol's paid fan chat (selfies, voice memos with transcript, a D+ subscription counter, your private replies) or a fan livestream (● LIVE header, captions of what they say, scrolling chat, heart and gift alerts). Pairs with 🫰 K-pop Idol |

Everyone in a dating profile, private photo or creator page is an adult. Each prompt states which eras it fits: Y2K gets desktop dating sites, IE and grainy picture messages, and none of these appear in period wings. Cue Calls explain each panel the first time it shows up. The extension has a matching 📲 Extremely Online starter.

## New in v1.4

- **Six new wings:** Victorian / Gilded Age, Roaring Twenties, Wuxia / Xianxia, Sci-Fi / Space Opera, Cyberpunk and Post-Apocalyptic. Each has its own speech style, technology rules and a list of things that didn't exist yet.
- **📣 Cue Calls.** You always know what's about to appear. Right before a lit module puts something on the page (a tracker card, a Twitch panel, a tabloid, a generated image, a crossroads), Xavi puts a gold **STANDBY** slip above it. The slip says what's coming and why it's firing. The **first time** each kind of element appears, the slip also has a **What it means** legend explaining how to read it: what the bar measures, what the codes are, and whether it's story or Xavi talking to you. Choose a level:
  - **Everything:** visuals plus story systems. Wagers, Living World, Promise Shelf payoffs, mystery clues, difficulty, slow burn and fame each get a spoiler-free cue that names the mechanism, never the twist.
  - **Visuals only:** cards, panels, artifacts and images. Story systems stay silent.

  After the first appearance, the tracker card only gets a cue when something moves sharply, for example "Rowan's affinity 62 → 74: you kept her secret".
- **🎟️ The Program.** A theatre-program card listing everything that's switched on: what sets each module off and what you'll see. It appears once on the first reply of a chat and again whenever you send `[PROGRAM]` or ask OOC what's lit.
- **Fixed:** Last Check rule 1 told the model to use moons and bells for every period wing, including Regency, which keeps clocks and calendars. Each wing's time and number rules are now spelled out.
- **Fixed:** the in-preset Read Me no longer sends you looking for a separate regex bundle.

## CALLBOARD Suite (the extension)

- **The Board:** every module grouped like the preset. Pick-one bands are chips, so only one in a band can be on. Each module shows its approximate token cost and has a 👁 button to read its text. The "Now showing" strip shows the current Wing, Mode, Tracker, CoT and Model layer at a glance, and a token meter split by section shows where your budget goes.
- **App panels (0.12):** makes the Twitch, Discord, X, Reddit and other app panels tappable, queues your taps in the **📱 With your next message** tray, and loads the panel stylesheets once for the page. Details in [New in v1.7](#new-in-v17-app-panels-20). Two settings: **Faster drawing** (on) and **Play live chats message by message when a reply lands** (off).
- **Notes:** a checker with one-click fixes. It catches two wings on at once, stackers without their base, a tracker that doesn't match the wing, boards on without House Rules, and preset regex that isn't allowed.
- **Loadouts:** save, apply, export and import whole boards. There are 14 starters, including Gilded Age Scandal, Speakeasy Nights, Jianghu Wanderer, Space Opera, Cyberpunk Noir and Wasteland Survival. Starters only change the modules they name.
- **Per-chat pins:** pin a loadout to a chat, and the board resets to it whenever that chat opens.
- **Wing → tracker auto-match:** if a tracker is on and you switch wings, the tracker follows.
- **🎨 Studio (Pollinations images):** fine-tune every image the EXTREME tier draws.
  - **Key:** the Studio uses the Pollinations key in your image regex if it has one. A key pasted into the Studio overrides it, and is saved only in your SillyTavern settings on your device.
  - **Camera:** model (Z-Image Turbo, FLUX, Kontext, Gemini, GPT-Image, Seedream, Ideogram, Qwen, or any id), true aspect ratios at S/M/L size, seeds (stable per image so re-renders don't cost Pollen again, one fixed seed for a consistent look, or random), quality levels where the model has them, and the optional safety filter.
  - **Look:** style presets (cinematic, candid photo, anime, manhwa, oil, watercolor, K-drama poster, Y2K digicam, dark fantasy), plus "always add" and "avoid" text.
  - **Lookbook:** save each character's appearance (and an optional reference image URL). Whenever a prompt names them, their look is woven in so faces stay consistent.
  - **On every image in chat:** 🎲 reroll, ✏️ fine-tune that one image in the Studio, ⤢ view large, 📋 copy the final prompt.
  - Respects SillyTavern's **Forbid External Media** setting: blocked images stay as a description card and nothing is requested.
- **🧭 Choices:** makes the Choices buttons work: tap a choice to send it, ✏️ to edit it first, 🌿 to branch the chat there, and 🎬 steer chips that add up to three hidden director's notes to your next reply. Only the newest reply's buttons are live.
- **Slash commands:**

| Command | Example |
|---|---|
| `/cb` | open/close the board |
| `/cb-load <loadout>` | `/cb-load gilded` |
| `/cb-pick <band> <choice\|none>` | `/cb-pick wing cyberpunk` · `/cb-pick cues visuals` |
| `/cb-on <module>` / `/cb-off <module>` | `/cb-on slowburn` · `/cb-off program` |
| `/cb-check` | returns the checker's notes as text |

Bands: `patter mood curtain mode sensory wing pacing difficulty irony tracker twitch cues model cot`.

### Extension notes

- Changes go through SillyTavern's own prompt manager, exactly like clicking the toggles yourself. As with hand toggles, use **Save preset** to write them into the preset file.
- Token counts are estimates (characters ÷ 3.6) of the raw prompt text, before macros expand.
- Prompts the board doesn't know about show up under **Unsorted**, so nothing is ever hidden. Grouping, bands, dependencies and starters are plain data in `src/map.js`.
