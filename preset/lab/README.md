# 🧪 CALLBOARD Lab

An experimental copy of CALLBOARD for trying ideas before they reach the real preset. Expect things to change, break, or disappear between versions.

- **Current:** `CALLBOARD_Lab_v0_15.json`, built on CALLBOARD v1.7.1 (Full). Everything in v1.7.1 is here and works the same, including the rebuilt, tappable app panels (see [New in v1.7](../../README.md#new-in-v17-app-panels-20)).
- **New in v0.15:** the board freeze fix from v1.7.1 (generation stalled with the University Board on; see the [main README](../../README.md#new-in-v171-demihuman-and-the-board-freeze-fixed)).
- **New in v0.14:** 🦊 Demihuman, a setting overlay (see [below](#-demihuman-v014)).
- **New in v0.13:** the Board Console and effects stylesheets are loaded once for the page when the CALLBOARD Suite (0.12+) is installed, instead of once per message. Replies draw about three times faster.
- **The stable presets** in `preset/` are never changed by Lab work. What proves itself here gets moved over deliberately.
- Older Lab versions will be kept in `preset/lab/archive/`.

## How to test

1. Import `CALLBOARD_Lab_v0_15.json` like any preset. It shows up as its own preset, so your normal CALLBOARD stays as it is.
2. Set it up as you would CALLBOARD (wing, tracker, model layer…).
3. In the CALLBOARD Suite board, open **🧪 Lab**. Everything there is **off**.
4. Light **one** switch, play a few replies, and compare. Then keep it, turn it off, or try the next.

## Switches

All of them sit in the 🧪 LAB section of the prompt list, right after the prose charter, except the MiMo one, which sits with the model layers.

| Switch | What it does | Try it if… | Idea from |
|---|---|---|---|
| 🎙️ POV Fusion | Narration passes through the POV character's head: her mood and words, scenery only when it touches her | narration feels detached or robotic (Kimi K3) | Princess Honey |
| 🤖 Anti-Robot | Opinionated, everyday narration and dialogue; nobody analyses the situation like a report | narration or characters read cold and calculating | LeForkoQuantum |
| 1️⃣ Say It Once | No restating or recapping what's already clear | replies explain things twice or sum up how everyone feels | Sun Rider |
| 〰️ Flowing Actions | Related actions joined into one sentence; short sentences saved for emphasis | prose feels choppy ("He stopped. He looked. He walked.") | Sola |
| 🛋️ Bad at Comfort | People react to heavy moments like flawed people, not therapists | characters sound like counselors | Sola |
| 🔦 Spotlight | One or two NPCs speak per reply; NPCs arrive only with a reason | crowded scenes where everyone talks | Sola |
| 🪒 Plain Speech | Casual talk in plain everyday words | dialogue sounds like jargon or a thesaurus | Sola |
| 🚪 Fresh Openers | Each reply opens differently from the last | every reply starts the same way | Sola |
| 🎵 Voice Under Pressure | Anger, fear, grief, exhaustion, desire and lying bend how people talk | everyone sounds composed no matter what | Sun Rider |
| 👁️ Thoughts, Rationed | At most one or two italic thoughts, never recaps | italic thoughts pile up or repeat the scene | Sun Rider |
| 🪞 Fresh Traits | Known looks, traits and facts only come up when they matter, in fresh words | "her green eyes" and "his signature smirk" every reply (Kimi K3 recall) | microcot |
| 💍 No Fidgeting | Rings, scars, jewelry and pockets aren't fiddled with to show feeling | characters keep twisting rings or tracing scars | microcot |
| 🔁 No Echo | Your words and actions aren't quoted or recapped back at you | replies parrot what you just wrote | microcot |
| ✅ Say What Happens | No "he didn't answer / nobody moved"; narrate what does happen | narration is full of things not happening | microcot |
| 🔍 Hidden Layers | Tap-to-reveal extras inside the prose: unspoken thoughts, body tells, lore notes, translations, swallowed words | you want subtext you can peek at | Sola |
| ⚡ Kinetic Type | A few words per reply that slam, shake, glitch, pulse, glow or drift | you want sound and impact on the page | Sola |
| 📳 Push Notifications | Phone alerts drawn as a notification card | phones buzz a lot in your story | Sola |
| 🧊 Iceberg | Show, don't tell: feelings and motives stay under the surface | characters announce how they feel | microcot |
| 🫀 Hidden Desires | Narration follows what people secretly want; they misread themselves, lie and contradict their words | characters feel too self-aware or tidy | microcot |
| 🤐 Few Words | Characters say little, stay warm, and don't narrate or judge themselves | characters monologue or explain themselves | microcot |
| 🍞 Daily Needs | Food, sleep, hygiene and routine shape scenes | nobody ever eats, sleeps or showers | microcot |
| 🕰️ Scenes in Sync | Characters apart share one clock; show what they do in parallel | others freeze whenever she leaves the room | microcot |
| 🪧 Immersive Objects | With HTML Fun, the world itself becomes artifacts: signs, seals, terminals, crests, menus, labels, in the setting's own style and tech level, some of them touchable | you want the scenery on the page, not just documents. Needs 🖼️ HTML Fun or 🖥️ Pure HTML | LeForkoQuantum |
| 🏛️ The Coalition | Society as a coalition that props up "how things are": where people stand, what they have at stake, how power hardens or softens, and how the order buys, disciplines or expels whoever threatens it | you want the world to push back on her for real | Moirai Clause |
| 🔥 Act on It | Feelings become actions in the same reply; blocks show as what people do instead; no plot armor; injuries as processes | characters dither, explain themselves, or never follow through | Moirai Clause |
| 🎲 Chance Dice | Two dice each turn nudge one thing in the world (never her), shown as a small slip; type `[WILD]` for a third die | you want a little luck in the world's response | Moirai Clause |
| 🆕 New Faces | A card for each new named character: look, stake, ties, wants, contradiction | new characters feel generic or forgettable | Moirai Clause |
| 🪓 Strict Anti-Slop | A hard banned list checked every reply: no narration negatives or comparisons, no stock body language, banned words, dialogue rules | the model keeps falling into stock phrasing. Strict: it also bans similes and em-dash asides | Moirai Clause |
| 🐾 Goblin Council | A chaotic CoT: inner goblins argue in lowercase slang and kaomoji in `<think>`, then the reply is written. Use instead of a Callboard CoT (Notes warns if both are lit) | you want a looser, funnier planning step | microcot |
| 🃏 MiMo 2.6 — Clean Handoff | Planning stays out of the visible reply; CALLBOARD's output order is kept | you run MiMo 2.6 and planning leaks into replies. Needs ⚙️ Model — MiMo | Sun Rider |

Some overlap on purpose, so they can be compared: POV Fusion, Anti-Robot, Say It Once, Fresh Traits and the Kimi switches (🧠 Remember, Don't Recite; 🎙️ Narration With a Pulse) all go after flat narration from different angles. Test them separately before stacking.

## 🦊 Demihuman (v0.14)

A setting overlay in the **Setting** section, right after 🐺 Omegaverse. Since v1.7.1 it's in the regular Full and Lite presets too. Like Omegaverse, it stacks on whichever wing is lit (and on Omegaverse itself), so it works with any other setting. About 450 tokens.

- **Who's demihuman:** the card and lorebook decide. Otherwise the model picks kinds that suit the story (fox, wolf, cat, rabbit, deer, dragon-blooded…; harpies, lamia, centaurs or merfolk only where the card or lore says so) and keeps them fixed.
- **The body talks:** ears and tails give away what a composed face hides. They're used where they matter, not every line. They pair well with 🔍 Hidden Layers' `<tell>` and 🫀 Heart Check's nerve field.
- **Senses, instincts and daily life:** hearing, scent and night sight by kind; prey and predator reflexes fighting manners; clothes cut for tails, hats with ear slits, foods that are poison to their kind.
- **Society by wing:** a Regency governess hiding her ears under a cap; modern anti-discrimination law and internet discourse; fantasy clans and treaties; sci-fi gene-mod patents. Prejudice, fascination and solidarity are all story.
- **Your character** is demihuman only if her persona says so, or you say so.
- **Guard rails:** everyone in a romantic or sexual scene is an adult in body and mind; nobody is a pet in fact.

In the CALLBOARD Suite (0.12.1+) it sits under Setting, and "Now showing" lists it next to the wing (for example `🎀 Regency + Omegaverse + Demihuman`).

## 🧠 Assistant Mode

A third choice in the **Mode** band, next to 🎭 Impersonate and 🖊️ Story Mode. While it's lit, the curtain is down: there's no scene, and Xavi works with you directly as a story assistant.

- **Ask for anything about your story:** brainstorm twists and endings, outline the next chapters, build or revise characters, cards, first messages and lore, ask who knows what or what was promised, get an honest critique, draft lorebook entries, or ask what a module does.
- **Answers are a conversation in Xavi's own voice:** whichever Xavi personality you have lit sets the tone. Headers and lists where they help; sample prose or a character's lines only when you ask, labelled as a sample.
- **Set it up like you already do:** switch off the scene modules (tracker, panels, HTML, CoT and so on) and keep Xavi's personality on. Your regex still applies. Assistant Mode doesn't try to silence anything itself.
- **It still knows everything:** the story so far, the lit wing, your content settings, and even the secrets (you're the author).
- **Back to the show:** pick 🎭 Impersonate or 🖊️ Story Mode again and the scene carries on where it stopped.

About 410 tokens while lit; nothing when it isn't.

## 🎛️ The Board Console

In the Lab, the tracker and boards are drawn as one console instead of separate cards, inspired by Sola's HUD (with ideas from Deus Ex Machina's UI cards, Moirai's tracker console and Sun Rider's tracker skins). The model writes exactly the same data lines as before, so nothing about your prompts changes.

- **A digest bar** shows the time (with its time-of-day icon), place, mood, and the focus character's affinity. Tap it to open the console.
- **The newest reply's console opens by itself;** older replies fold back to their digest bar.
- **Drawers** for each block: 📊 Tracker and 🪪 Cast open, 💞 Relationships, 🩹 Condition, 🎒 Inventory and 📓 Codex folded. Tap a drawer to open or close it.
- **Tap-to-open cards:** each person shows their name, mood and affinity bar; tap for role and whereabouts. Pairings, conditions, items and codex entries open the same way. Items and codex entries get icons by kind (🗡️ weapon, 📜 quest, ❓ mystery…).
- **Reputation** shows as a five-step ladder for both the Regency rungs (Spotless → Ruined) and the Fame Engine's (Under the radar → Scandal).
- Works on phones: cards wrap, nothing scrolls sideways.

**Skins:** in **Extensions → CALLBOARD Suite → Console skin**, pick **Console** (CALLBOARD's plum and gold), **Minimal** (flat, uses your theme's quote color), **Parchment** (cream paper and serif type), **Neon** (dark glass, magenta and cyan, monospace), or **Auto**, which matches the lit wing (Parchment for Regency, Victorian, Twenties, Westeros, Medieval, Fantasy and Wuxia; Neon for Cyberpunk and Sci-Fi; Console for the rest). Without the extension, the console uses the Console skin.

### 🎧 Xavi's drawers

Xavi's own pieces use the same console look, and they change with the skin too:

| Piece | Drawer | Starts |
|---|---|---|
| CoT plan (`<think>`) | 🎧 Xavi at the board | folded, tap to read |
| OOC aside (`(OOC: … — X)`) | 🎧 Xavi · from the wings | open, so you don't miss a question |
| Cue line with a legend | ● STANDBY with the cue and its reason | folded, tap for **what it means** |
| Cue line without a legend | ● STANDBY slip | (nothing to open) |
| Curtain note (`<xavi>`) | 🎧 Xavi · curtain | open on the newest reply, folded on older ones |
| The Program | 🎟️ The Program, with the paper program inside | open on the newest reply, folded on older ones |
| Your own `(OOC: …)` or `((OOC: …))` in a message | 🎬 Note to Xavi card | (nothing to open) |

With the extension installed, sending a new message also folds the curtain and Program on the message before it. Without it, they fold the next time the chat is reloaded. The model writes exactly what it did before, so these work with every Xavi personality and Curtain tier.

## 🎨 More from Sola (v0.11)

Eight more switches, all **off** to start, each with its regex built in. Most are adapted from Sola V4 Flame's scene headers, voice and gradient typography, document tools, Thought Engine, Heart Engine, Wardrobe and Director Notebook, redone in CALLBOARD's look and wording.

| Switch | What you see | Notes |
|---|---|---|
| 🎬 Scene Headers | A sky banner at the top of a reply when a scene opens: time, place in capitals, and a line of atmosphere | The sky follows the time: 🌅 dawn, ☀️ day, 🌇 dusk, 🌙 night with stars and a crescent moon. Rain, storm or fog turns it **noir**, with falling rain. The model can also pick a sky itself. One per scene |
| 🗣️ Voice Tones | `<whisper>` soft and italic, `<bite>` heavy and sharp, `<tremble>` quivering, `<steady>` deliberate | Sits inside 🎨 Colored Dialogue, so each speaker keeps her color |
| 🌅 Gradient Lines | One or two lines per reply glow in a two-color gradient: dusk, solstice, eclipse, wildwood, hearth, mistveil | For confessions, oaths and closing images. A tone can sit inside |
| ✉️ Letters & Terminals | A letter arrives **sealed** with red wax; tap to break the seal and read it on lined paper. Screens show as a glowing terminal with a blinking cursor | No terminals on period wings |
| 💭 Thought Cabinet | After the prose, Xavi pulls one character backstage for five quick questions. The last answer is what they'd say if nobody could hear | A folded drawer in Xavi's style. Nobody in the story knows it happened. Old cabinets are dropped from the prompt after three messages |
| 🫀 Heart Check | A board drawer with each strained character's 🎭 ego, ⚡ nerve, 🫀 body and 🌙 psyche | Inside the Board Console |
| 🧥 Wardrobe | A board drawer with what everyone is wearing and its condition | Stops clothes vanishing or changing on their own |
| 📓 Xavi's Notebook | A board drawer with Xavi's open 🧵 threads, 🌱 seeds, 🗝️ motives and ⏳ horizon | Xavi's private continuity: secrets can be written here without being revealed |

What I left out, and why:
- **Sola's line unwrapping** (joins lines a model broke mid-sentence): it would also join CALLBOARD's data lines (`T>`, `C>`, chat panel rows) and break them.
- **Feeling Engine, Bond Radar, Calendar, Scene Cast:** CALLBOARD's tracker, Cast and Relationship Web already cover them.
- **Chatterbox** (Sola texting you a rolling feed) and the **Easel** (a director's chart each turn): big token costs. Xavi's curtain and OOC asides already do Chatterbox's job.
- **Sola's 16-color voice palette:** 🎨 Colored Dialogue already gives every speaker a color of their own.

## On-screen effects

🎲 Chance Dice and 🆕 New Faces also come with their regex: the dice line becomes a small 🎲 slip, and the `[[NEWFACE]]` lines become a character card.

🔍 Hidden Layers, ⚡ Kinetic Type and 📳 Push Notifications come with regex that draws them, built into the Lab preset. The switches teach the model the tags; the regex is always ready, so tags you type yourself work too.

| You or the model write | You see |
|---|---|
| `<subtext thought="If he finds the letter, I'm finished.">"Everything's fine," she said.</subtext>` | the line, dotted-underlined; tap it for a ☁ *Unspoken* card |
| `<tell note="Pulse jumping at his jaw">smoothed his collar</tell>` | tap for a ✋ *Tell* card |
| `<lore entry="Salt marshes abandoned after the flood.">the Sallow Reach</lore>` | tap for a 📜 *Lore* card |
| `<translate meaning="Peace in the shadow">"Pax sub umbra"</translate>` | tap for a 🗣 *Meaning* card |
| `<retract>I missed you.</retract>` | blurred words that sharpen when tapped |
| `<heavy>`, `<stretch>`, `<tilt>`, `<crush>`, `<fracture>`, `<echo>`, `<shake>`, `<glitch>`, `<pulse>`, `<ember>`, `<drift>` | bold, spaced, tilted, squeezed, skewed, faded, shaking, glitching, beating, glowing, floating words |
| `<notification app="Messages" from="Jun" time="9:41 PM">don't open the door</notification>` | a phone notification card |

Cards open in place, so they work the same on a phone. Animations stop if your device is set to reduce motion.

## Context savers

Three prompt-only regex scripts in the Lab preset shrink what's sent to the model, without changing your chat:

- **Old tracker and board cards:** `<cb_state>` blocks older than the last few messages are left out. The newest ones stay, so numbers like affinity carry on correctly.
- **Old cue legends:** older Xavi cue lines keep their name and reason but drop the long explanation. The newest cue keeps it, so the model still knows what it has already explained.
- **Old HTML styles:** `<style>` blocks in older messages are left out. The artifacts' text stays.
- **Old dice slips:** older 🎲 lines are left out; the newest stays.

They're on by default. Turn any of them off under **Extensions → Regex → Preset scripts** (look for **CB LAB · Context saver**). CALLBOARD already collapses old chat panels the same way.

## 🧪 Slots A–D: your own rewrites

Four empty prompts, off by default, for rewriting other presets' jailbreaks and prefills into writing instructions. Each sits where that kind of prompt normally goes:

| Slot | Role | Where in the prompt | Fits rewrites of |
|---|---|---|---|
| **A — Opening statement** | system | top, right after the Read Me | Deus Ex Machina's `\| Content Policy \|`, Princess Honey's `👑\| Kingdom`, LeForkoQuantum's `Core Directive`, Sola's `Optional JB`, microcot's `Main Co-writer Var` / `Main Guidelines Var` |
| **B — Narrator's vow** | assistant | top, right after Slot A | Deus Ex Machina's `\| Phi's Vow \|` (the narrator speaking in its own voice) |
| **C — Closing note** | system | right after Chat History, before the prose charter | Deus Ex Machina's `! Hard Jailbreak !`, Sola's `Policy Scan`, Princess Honey's `💉\| Pos Smasher`, microcot's `⑱ Structured Prefill` |
| **D — Prefill** | assistant | the very end, after 📌 Callboard Notice | Sun Rider's `🧟 DANGEROUS ZOMBIE GASHAT`, Princess Honey's "GMbot" prefill and `👑\|Prefill`, LeForkoQuantum's `Claude Variable Prefil`, microcot's `⑱ Prefill Part 1/2`, `⑱ Prefill Pre-train` and `㉑ NSFW 21 On / Prefill` |

Fill one, light it, and test it like any other Lab switch.

- **Slot D (prefill)** makes the prompt end on an assistant message, which the model then continues. Claude handles that well. Some other models and providers ignore it or answer oddly, so test it on your model.
- SillyTavern also has a preset-wide **Assistant Prefill** box (AI Response Configuration, shown for Claude). Princess Honey uses it for its "GMbot" line. The Lab leaves it empty.
- **📌 Callboard Notice** (the user-role slot at the very end, from CALLBOARD itself) is still there for your own note.

## Model settings worth trying

From Deus Ex Machina V3's model notes (these are connection settings, not prompts):

- **Kimi K3:** temperature 1.0, Top P 0.95, reasoning on at **low** effort.
- **GLM 5.3:** temperature 0.75, Top P 0.95, prompt post-processing "merge consecutive roles", reasoning on at low effort.

## Ideas for later versions

- microcot's **Character Secrets**: hidden motives written inside `<…>` and hidden from view by a regex. Could pair with Private Scenes.

- A self-check that lists only the lit switches, like Sola's Story Review, built into 🔔 The Last Check.
- A visible scene plan before each reply, and an open-threads footer (Deus Ex Machina V3). These overlap the CoT, 🗝️ Promise Shelf and Private Scenes, so they'd replace something rather than stack.
- Switches that adjust each other with SillyTavern 1.19's `{{#if}}` macros, for example the Kimi switches softening 🧵 Memory Like Glue automatically. Needs SillyTavern 1.19 or later.

## Sources and thanks

Every Lab prompt is written in CALLBOARD's own voice, so the Lab reads as one preset. The ideas come from these presets:

All are fine to reuse and edit; Sola V4 Flame and Deus Ex Machina V3 are open practice presets from a creators' Discord.

- **Princess Honey v2.5:** POV Fusion (from "Princess Style"). Princess Honey also credits Sel, monogatar1 and Knottydog for some of its prompts.
- **LeForkoQuantum** by u/Leafcanfly, with pieces by Quantum and others: Anti-Robot; Immersive Objects (from Quality HTML and Interactive HTML).
- **Sola V4 Flame:** Flowing Actions (Anti-Staccato), Bad at Comfort (Anti-Therapy Speech), Spotlight (Anti-Orbiting), Plain Speech (Occam's Razor), Fresh Openers (Story Rhythm); Hidden Layers (Interactive Mechanics), Kinetic Type (Kinetic Tonal Emphasis) and Push Notifications, with their regex rebuilt for CALLBOARD; the context-saver idea, shared with Sun Rider and Deus Ex Machina.
- **Sun Rider v1.1:** Say It Once (from its anti-slop module), Voice Under Pressure (Onkaku), Thoughts, Rationed (Ghost Eyecon), MiMo 2.6 Clean Handoff (Final Vent).
- **Deus Ex Machina V3:** model settings notes.
- **microcot** by Stray ([github.com/aimicrocot/microcot-preset](https://github.com/aimicrocot/microcot-preset)), used with permission and credit: Fresh Traits and No Fidgeting (from its Gemini/GLM/Kimi version), No Echo, Say What Happens ("No Negatives"), Iceberg ("Iceberg Style" + "Hints Style"), Hidden Desires ("Character Depth"), Few Words ("No Blabbing"), Daily Needs ("Character Needs"), Scenes in Sync ("Scenes Sync") and Goblin Council ("Vibe Think"), several in close to Stray's own words. microcot in turn credits Boringdommer, rarestmeow, Celia (Leafcanfly) and blader's Humanizer.
- **Moirai Clause V1**, a friend's private preset, used with permission: The Coalition (Coalition System and Deleuze Logic), Act on It (Compulsions), Chance Dice, New Faces (New NPC) and Strict Anti-Slop (SLOOOP and its final check). Moirai in turn credits Wireless/Ryah (FrankenSIM), Paperclip, the Freaky team, KinkyAlt_01, Semanel, notsocool (whose talk helped shape the coalition system), lSENNN (Deus Ex Machina), Pyropia (Sola), Nemo (Nemo's Engine) and xo.nara (GeminiOmega).
