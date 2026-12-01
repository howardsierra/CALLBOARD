#!/usr/bin/env python3
"""App panels 2.0 for CALLBOARD (Twitch, Discord, X, Reddit, Press, Dating, Browser,
Instagram, Private Photos, Fan Platform).

Replaces the inline-styled panel scripts in a SillyTavern preset with class-based
ones, adds one stylesheet script per app (skipped when the CALLBOARD Suite serves the
styles once for the whole page), fixes the slow regexes and updates the app prompts.

    python3 dev/apps/build.py <source preset.json> <output preset.json> <label>

label: "full", "lite" or "lab" (decides the version line in the Read Me).
"""
import copy, json, re, sys, uuid
from pathlib import Path

HERE = Path(__file__).parent
G = r'(?:&gt;|>)'
W = r'[ \t]*'
R = W + r'\|' + W + r'([^|\n]+?)'    # a field that must hold something
O = W + r'\|' + W + r'([^|\n]*?)'    # a field that may be empty
T = W + r'\|' + W + r'([^\n]+?)'     # the last field: free text, a stray | is kept
PCT = W + r'\|' + W + r'(\d{1,3})' + W + '%?'
ROW = '<!--cbrow-->'
BTN = 'role="button" tabindex="0"'
GUARD = '(?!{{cb_css}})'             # the Suite's macro: empty when it serves the styles itself


def opt(field):
    return '(?:' + field + ')?'


def line(tag, kind, *fields, flags='gmi'):
    return '/^' + tag + G + W + kind + ''.join(fields) + W + '$/' + flags


def btn(cls, attrs, inner):
    return f'<span class="cba-btn{(" " + cls) if cls else ""}" {BTN} {attrs}>{inner}</span>'


def compose(prefix, label, extra=''):
    return f'<div class="cba-in" {BTN} data-cb-draft="{prefix}"><span>{label}</span>{extra}</div>'


# ───────────────────────────── inline scripts (run before the rows) ─────────────────────────────
# Each starts with the literal it looks for and only then checks which line it is on.
# (The old ones checked the line first, at every character of the reply.)
INLINE = [
    ('CB · Chat inline — emotes :Name: (Twitch/Discord)',
     r'/:([A-Za-z][A-Za-z0-9_]{1,24}):(?<=^(?:TW|DC)' + G + r'[^\n]*)/gm',
     '<span class="cba-em">$1</span>'),
    ('CB · Chat inline — @mention (Twitch/Discord)',
     r'/@(?<=[\s|]@)([A-Za-z0-9_]+(?:\.[A-Za-z0-9_]+)*)(?<=^(?:TW|DC)' + G + r'[^\n]*)/gm',
     '<span class="cba-at">@$1</span>'),
    ('CB · Discord inline — (edited)',
     r'/\(edited\)(?<=^DC' + G + r'[^\n]*)/gm',
     '<small class="cba-ed">(edited)</small>'),
    ('CB · Discord inline — split reactions',
     r'/[ \t]+[·•][ \t]+(?<=^DC' + G + W + r'react' + W + r'\|[^\n]*)/gmi',
     f'</span><span class="cba-rx" {BTN} data-cb-tap="reacted {{me}} to {{who}}\'s message">'),
    ('CB · X inline — @mention / #hashtag (last field only)',
     r'/(?<=[\s|])([@#][A-Za-z_][A-Za-z0-9_]{1,30})(?=[^|\n]*$)(?<=^XT' + G + r'[^\n]*)/gm',
     '<span class="cba-x-hl">$1</span>'),
    ('CB · Reddit inline — (OP) tag',
     r'/\(OP\)(?<=^RD' + G + r'[^\n]*)/gm',
     '<span class="cba-rd-op">OP</span>'),
    ('CB · Reddit inline — EDIT:',
     r'/(EDIT[ \t]*\d*:)(?<=^RD' + G + r'[^\n]*)/gm',
     '<b class="cba-rd-edt">$1</b>'),
    ('CB · App inline — split comma lists (tags, tabs, highlights, grid)',
     r'/,[ \t]*(?<=^(?:DT|BR|IG|PR)' + G + W + r'(?:tags|tabs|highlights|grid)' + W + r'\|[^\n]*)/gmi',
     '</span><span>'),
    ('CB · Instagram inline — @mention / #hashtag',
     r'/(?<![A-Za-z0-9_&])([@#][A-Za-z0-9_.]{2,30})(?<=^IG' + G + W + r'(?:caption|comment)' + W + r'\|[^|\n]*\|[^\n]*)/gmi',
     '<span class="cba-ig-hl2">$1</span>'),
]

# ───────────────────────────────────────── rows ─────────────────────────────────────────
POLL_TW = ('<div class="cba-poll cba-tw-$1" data-cb-row><div class="cba-poll-q" data-t>$2</div>'
           + ''.join(f'<div class="cba-poll-o" {BTN} data-cb-group="poll" data-cb-tap="voted {{me}} in the stream\'s $1: {{txt}}" '
                     f'style="--p:{p}"><span data-me>{o}</span><i>{p}%</i></div>' for o, p in (('$3', '$4'), ('$5', '$6'), ('$7', '$8')))
           + '</div>')
POLL_X = ('<div class="cba-poll" data-cb-row>'
          + ''.join(f'<div class="cba-poll-o" {BTN} data-cb-group="poll" data-cb-tap="voted {{me}} in {{who}}\'s poll" '
                    f'style="--p:{p}"><span data-me>{o}</span><i>{p}%</i></div>' for o, p in (('$1', '$2'), ('$3', '$4')))
          + '<div class="cba-poll-f">$5</div></div>')
VOTE = (f'<span class="cba-vote"><i class="cba-up" {BTN} data-cb-group="vote" data-cb-d="1" data-cb-tap="upvoted {{who}}\'s %s">▲</i>%s'
        f'<i class="cba-dn" {BTN} data-cb-group="vote" data-cb-d="-1" data-cb-tap="downvoted {{who}}\'s %s">▼</i></span>')

ROWS = [
    # ── Twitch ──
    ('CB · Twitch row — live header', line('TW', 'live', R, R, R, R, R),
     '<div class="cba-tw-top" data-cb-row data-cb-keep><div class="cba-tw-screen"><span class="cba-live">LIVE</span>'
     '<span class="cba-tw-view" data-n>$4</span><span class="cba-tw-up">$5</span></div>'
     '<div class="cba-tw-info"><span class="cba-av">$1</span><b data-w>$1</b>'
     + btn('cba-tw-fol', 'data-cb-tap="followed {who} on Twitch"', '♥ <u>Follow</u>')
     + '<span class="cba-tw-ttl">$2</span><span class="cba-tw-cat">$3</span></div>'
     '<div class="cba-tw-bar"><span>STREAM CHAT</span>' + btn('cba-js', 'data-cb-do="play"', '▶ Replay') + '</div></div>'),
    ('CB · Twitch row — message', line('TW', 'msg', R, R, O, T),
     f'<div class="cba-tw-m" data-cb-row style="--c:$1"><span class="cba-tw-b">$3</span>'
     f'<b data-w {BTN} data-cb-draft="twitch: @{{who}} ">$2</b><span data-t>$4</span></div>'),
    ('CB · Twitch row — sub / gift', line('TW', 'sub', R, R, opt(O)),
     '<div class="cba-tw-ev cba-tw-sub" data-cb-row><b data-w>$1</b> <span class="cba-dim">$2</span><div data-t>$3</div></div>'),
    ('CB · Twitch row — bits', line('TW', 'bits', R, R, opt(O)),
     '<div class="cba-tw-ev cba-tw-bits" data-cb-row><b data-w>$1</b> <span class="cba-dim">cheered</span> '
     '<b class="cba-tw-amt">$2 bits</b><div data-t>$3</div></div>'),
    ('CB · Twitch row — tip (TTS)', line('TW', 'tip', R, R, opt(O)),
     '<div class="cba-tw-ev cba-tw-tip" data-cb-row><span class="cba-tw-tts"><i></i><i></i><i></i>TTS</span>'
     '<b data-w>$1</b> <span class="cba-dim">tipped</span> <b>$2</b><div data-t>$3</div></div>'),
    ('CB · Twitch row — raid', line('TW', 'raid', R, R),
     '<div class="cba-tw-raid">🚨 $1 is raiding with $2 viewers!</div>'),
    ('CB · Twitch row — follow', line('TW', 'follow', R),
     '<div class="cba-tw-sys cba-tw-fo">💚 <b>$1</b> just followed</div>'),
    ('CB · Twitch row — mod action', line('TW', 'mod', T),
     '<div class="cba-tw-sys">🗡️ $1</div>'),
    ('CB · Twitch row — clip', line('TW', 'clip', R, R),
     '<div class="cba-tw-clip"><span><b>$1</b><span class="cba-dim">Clipped by $2</span></span></div>'),
    ('CB · Twitch row — pinned message', line('TW', 'pin', R, T),
     '<div class="cba-tw-pin" data-cb-row data-cb-keep><span class="cba-dim">📌 Pinned by <b data-w>$1</b></span><span data-t>$2</span></div>'),
    ('CB · Twitch row — poll / prediction', line('TW', '(poll|pred)', R, R, PCT, R, PCT, opt(R + PCT)), POLL_TW),
    ('CB · Twitch row — hype train', line('TW', 'hype', R, PCT),
     '<div class="cba-tw-hype" style="--p:$2"><span>🚂 Hype Train · Level $1</span><i>$2%</i></div>'),
    ('CB · Twitch row — channel points', line('TW', 'redeem', R, R, opt(O)),
     '<div class="cba-tw-sys cba-tw-red" data-cb-row><b data-w>$1</b> redeemed <b data-t>$2</b> <i>◉ $3</i></div>'),

    # ── Discord ──
    ('CB · Discord row — place header', line('DC', 'place', R, opt(O)),
     '<div class="cba-dc-top"><span class="cba-av">$1</span><span><span class="cba-dc-srv">$1</span><b class="cba-dc-ch">$2</b></span>'
     '<span class="cba-dc-ico">🔔📌👥</span></div>'),
    ('CB · Discord row — message', line('DC', 'msg', R, R, O, R, T),
     f'<div class="cba-dc-m" data-cb-row style="--c:$1"><span class="cba-av">$2</span><div class="cba-dc-h">'
     f'<b data-w {BTN} data-cb-draft="discord: @{{who}} ">$2</b><span class="cba-dc-tag">$3</span><time>$4</time></div>'
     f'<div class="cba-dc-x" data-t>$5</div><span class="cba-dc-tb">'
     f'<i {BTN} data-cb-tap="reacted ❤️ to {{who}}\'s message: {{txt}}">❤️</i>'
     f'<i {BTN} data-cb-tap="reacted 😂 to {{who}}\'s message: {{txt}}">😂</i>'
     f'<i {BTN} data-cb-tap="reacted 👀 to {{who}}\'s message: {{txt}}">👀</i>'
     f'<i {BTN} data-cb-draft="discord: (replying to {{who}}) ">↩</i></span></div>'),
    ('CB · Discord row — grouped follow-up', line('DC', 'more', T),
     '<div class="cba-dc-more">$1</div>'),
    ('CB · Discord row — reply line', line('DC', 'reply', R, T),
     '<div class="cba-dc-re"><b>@$1</b> $2</div>'),
    ('CB · Discord row — reactions', line('DC', 'react', T),
     f'<div class="cba-dc-rx"><span class="cba-rx" {BTN} data-cb-tap="reacted {{me}} to {{who}}\'s message">$1</span></div>'),
    ('CB · Discord row — attachment', line('DC', 'attach', T),
     '<div class="cba-dc-at"><span>$1</span></div>'),
    ('CB · Discord row — link embed', line('DC', 'embed', R, R, T),
     '<div class="cba-dc-em"><small>$1</small><b>$2</b><span>$3</span></div>'),
    ('CB · Discord row — voice channel', line('DC', 'voice', R, T),
     '<div class="cba-dc-vc"><b>$1</b><span>$2</span></div>'),
    ('CB · Discord row — thread', line('DC', 'thread', R, R, T),
     '<div class="cba-dc-th"><b>$1</b><i>$2 messages ›</i><span>$3</span></div>'),
    ('CB · Discord row — new messages line', line('DC', 'new', opt(O)),
     '<div class="cba-dc-new"></div>'),
    ('CB · Discord row — date line', line('DC', 'date', T),
     '<div class="cba-dc-date">$1</div>'),
    ('CB · Discord row — system line', line('DC', 'sys', T),
     '<div class="cba-dc-sys">$1</div>'),
    ('CB · Discord row — typing', line('DC', 'typing', T),
     '<div class="cba-dc-ty"><span class="cba-dots"><i></i><i></i><i></i></span>$1</div>'),

    # ── Press ──
    ('CB · Press row — outlet masthead', line('PR', 'outlet', R, opt(O)),
     '<div class="cba-pr-out"><b data-w>$1</b><small>$2</small></div>'),
    ('CB · Press row — breaking ticker', line('PR', 'ticker', T),
     '<div class="cba-pr-tick"><span>$1</span></div>'),
    ('CB · Press row — headline', line('PR', 'head', T),
     '<div class="cba-pr-head" data-t>$1</div>'),
    ('CB · Press row — deck', line('PR', 'deck', T),
     '<div class="cba-pr-deck">$1</div>'),
    ('CB · Press row — byline', line('PR', 'byline', R, opt(O)),
     '<div class="cba-pr-by">By <b>$1</b> · $2</div>'),
    ('CB · Press row — paparazzi photo', line('PR', 'photo', R, opt(O)),
     '<div class="cba-pr-ph"><span>$1</span><small>$2</small></div>'),
    ('CB · Press row — body', line('PR', 'body', T),
     '<div class="cba-pr-tx">$1</div>'),
    ('CB · Press row — pull quote', line('PR', 'quote', R, opt(O)),
     '<div class="cba-pr-q">$1<small>$2</small></div>'),
    ('CB · Press row — stats / cover line', line('PR', 'stats', T),
     '<div class="cba-pr-st">$1</div>'),
    ('CB · Press row — tags', line('PR', 'tags', T),
     '<div class="cba-pr-tags"><span>$1</span></div>'),
    ('CB · Press row — read next', line('PR', 'related', T),
     '<div class="cba-pr-rel">$1</div>'),
    ('CB · Press row — reader comment', line('PR', 'comment', R, T),
     '<div class="cba-pr-c" data-cb-row><span class="cba-av">$1</span><b>$1</b><span>$2</span></div>'),

    # ── X ──
    ('CB · X row — post', line('XT', 'post', R, R, R, O, R, T),
     '<div class="cba-x-p" data-cb-row style="--c:$1"><span class="cba-av">$2</span><div class="cba-x-h"><b data-w>$2</b>'
     '<span class="cba-x-v">$4</span><span class="cba-dim">$3 · $5</span></div><div class="cba-x-t" data-t>$6</div></div>'),
    ('CB · X row — reply', line('XT', 'reply', R, R, R, O, R, T),
     '<div class="cba-x-p cba-x-r" data-cb-row style="--c:$1"><span class="cba-av">$2</span><div class="cba-x-h"><b data-w>$2</b>'
     '<span class="cba-x-v">$4</span><span class="cba-dim">$3 · $5</span></div><div class="cba-x-t" data-t>$6</div></div>'),
    ('CB · X row — media', line('XT', 'media', T),
     '<div class="cba-x-media"><span>$1</span></div>'),
    ('CB · X row — quote', line('XT', 'quote', R, R, T),
     '<div class="cba-x-q"><b>$1</b> <span class="cba-dim">$2</span><div>$3</div></div>'),
    ('CB · X row — stats', line('XT', 'stats', R, R, R, opt(O)),
     '<div class="cba-x-s">' + btn('', 'data-cb-draft="tweet: (replying to {who}) "', '💬 $1')
     + btn('cba-x-rt', 'data-cb-tap="reposted {who}\'s post: {txt}"', '🔁 <i data-n>$2</i>')
     + btn('cba-x-lk', 'data-cb-tap="liked {who}\'s post: {txt}"', '<u></u> <i data-n>$3</i>')
     + '<span>📊 $4</span>' + btn('cba-x-bm', 'data-cb-tap="bookmarked {who}\'s post: {txt}"', '🔖') + '</div>'),
    ('CB · X row — poll', line('XT', 'poll', R, PCT, R, PCT, opt(O)), POLL_X),
    ('CB · X row — community note', line('XT', 'note', T),
     '<div class="cba-x-note">$1</div>'),
    ('CB · X row — trend', line('XT', 'trend', R, R, opt(O)),
     '<div class="cba-x-trend"><span><small>$1</small><b>$2</b><small>$3</small></span></div>'),

    # ── Reddit ──
    ('CB · Reddit row — subreddit header', line('RD', 'sub', R, opt(O)),
     '<div class="cba-rd-sub" data-cb-row><span class="cba-av">r/</span><span><b data-w>$1</b><small>$2</small></span>'
     + btn('cba-rd-join', 'data-cb-tap="joined {who}"', '<u>Join</u>') + '</div>'),
    ('CB · Reddit row — post', line('RD', 'post', R, R, O, T),
     '<div class="cba-rd-p" data-cb-row><div class="cba-rd-by">Posted by <b data-w>$1</b> · $2<span class="cba-rd-fl">$3</span></div>'
     '<div class="cba-rd-ti" data-t>$4</div></div>'),
    ('CB · Reddit row — body text', line('RD', 'text', T),
     '<div class="cba-rd-tx">$1</div>'),
    ('CB · Reddit row — media', line('RD', 'media', T),
     '<div class="cba-rd-media"><span>$1</span></div>'),
    ('CB · Reddit row — stats', line('RD', 'stats', R, opt(O)),
     '<div class="cba-rd-s">' + VOTE % ('Reddit post {txt}', '<b data-n>$1</b>', 'Reddit post {txt}')
     + btn('', 'data-cb-draft="reddit: "', '💬 $2') + btn('', 'data-cb-tap="saved {who}\'s Reddit post {txt}"', '🔖 Save')
     + btn('', 'data-cb-tap="shared {who}\'s Reddit post {txt}"', '↗ Share') + '</div>'),
    ('CB · Reddit row — comment', line('RD', 'comment', W + r'\|' + W + '([0-3])', R, R, T),
     '<div class="cba-rd-c" data-cb-row data-d="$1"><div class="cba-rd-ch">' + btn('cba-js', 'data-cb-do="fold"', '[–]')
     + '<b data-w>$2</b> · <span data-n>$3</span> points</div><div class="cba-rd-cx" data-t>$4</div><div class="cba-rd-ca">'
     + VOTE % ('comment: {txt}', '', 'comment: {txt}') + btn('', 'data-cb-draft="reddit: (replying to {who}) "', 'Reply') + '</div></div>'),
    ('CB · Reddit row — stickied mod comment', line('RD', 'mod', T),
     '<div class="cba-rd-mod">$1</div>'),

    # ── Dating ──
    ('CB · Dating row — app bar', line('DT', 'app', R, opt(O)),
     '<div class="cba-dt-bar"><b>$1</b><small>$2</small></div>'),
    ('CB · Dating row — profile', line('DT', 'profile', R, R, R, opt(O)),
     '<div class="cba-dt-pf" data-cb-row><b data-w>$1</b><i>$2</i><span>$3</span><span>$4</span></div>'),
    ('CB · Dating row — photo', line('DT', 'photo', T),
     '<div class="cba-dt-ph"><span>$1</span></div>'),
    ('CB · Dating row — prompt', line('DT', 'prompt', R, T),
     '<div class="cba-dt-pr" data-cb-row><small>$1</small><div data-t>$2</div>'
     + btn('', 'data-cb-tap="liked {who}\'s answer {txt}"', '♥') + '</div>'),
    ('CB · Dating row — tags', line('DT', 'tags', T),
     '<div class="cba-dt-tags"><span>$1</span></div>'),
    ('CB · Dating row — compatibility', line('DT', 'compat', PCT, T),
     '<div class="cba-dt-cp" style="--p:$1"><b>$1%</b><span>$2</span></div>'),
    ('CB · Dating row — match', line('DT', 'match', R, R),
     '<div class="cba-dt-match"><b>It\'s a Match!</b><div><span class="cba-av">$1</span><span class="cba-av">$2</span></div>'
     '<small>$1 and $2 liked each other</small></div>'),
    ('CB · Dating row — received', line('DT', 'in', R, T),
     '<div class="cba-dt-in"><span>$2</span><small>$1</small></div>'),
    ('CB · Dating row — sent', line('DT', 'out', R, T),
     '<div class="cba-dt-out"><span>$2</span><small>$1</small></div>'),
    ('CB · Dating row — system', line('DT', 'sys', T),
     '<div class="cba-dt-sys">$1</div>'),

    # ── Browser ──
    ('CB · Browser row — address bar', line('BR', 'bar', R, opt(O)),
     '<div class="cba-br-bar"><div class="cba-br-act">$2</div><div class="cba-br-url"><span data-me>$1</span>'
     f'<i class="cba-btn" {BTN} data-cb-tap="bookmarked the page {{me}}"><u></u></i></div></div>'),
    ('CB · Browser row — open tabs', line('BR', 'tabs', T),
     '<div class="cba-br-tabs"><span>$1</span></div>'),
    ('CB · Browser row — search box', line('BR', 'search', T),
     '<div class="cba-br-q"><span>$1</span></div>'),
    ('CB · Browser row — autocomplete', line('BR', 'suggest', T),
     f'<div class="cba-br-sg" {BTN} data-cb-draft="search: {{me}}"><span data-me>$1</span></div>'),
    ('CB · Browser row — result', line('BR', 'result', R, R, T),
     f'<div class="cba-br-r" {BTN} data-cb-tap="opened the search result {{me}}"><small>$2</small><b data-me>$1</b><span>$3</span></div>'),
    ('CB · Browser row — page', line('BR', 'page', R, T),
     '<div class="cba-br-pg"><b>$1</b><span>$2</span></div>'),
    ('CB · Browser row — history day', line('BR', 'day', T),
     '<div class="cba-br-day">$1</div>'),
    ('CB · Browser row — history entry', line('BR', 'hist', R, R, opt(O)),
     f'<div class="cba-br-h" {BTN} data-cb-tap="opened {{me}} from the browser history"><time>$1</time><span class="cba-av">$2</span>'
     '<b data-me>$2</b><small>$3</small></div>'),
    ('CB · Browser row — notice', line('BR', 'notice', T),
     '<div class="cba-br-nt">$1</div>'),
    ('CB · Browser row — download', line('BR', 'dl', R, opt(O)),
     '<div class="cba-br-dl"><b>$1</b><small>$2</small></div>'),

    # ── Instagram ──
    ('CB · Instagram row — profile', line('IG', 'profile', W + r'\|' + W + r'@?([^|\n]+?)', R, R, R, R, opt(O)),
     '<div class="cba-ig-pf" data-cb-row><div><span class="cba-ig-ring"><span class="cba-av">$1</span></span><div class="cba-ig-ct">'
     '<span><b>$3</b>posts</span><span><b>$4</b>followers</span><span><b>$5</b>following</span></div></div>'
     '<div class="cba-ig-nm">$2<small data-w>$1</small></div><div class="cba-ig-bio">$6</div><div class="cba-ig-pa">'
     + btn('cba-ig-fo', 'data-cb-tap="followed {who} on Instagram"', '<u>Follow</u>')
     + btn('', 'data-cb-draft="insta: (DM to {who}) "', 'Message') + '</div></div>'),
    ('CB · Instagram row — story highlights', line('IG', 'highlights', T),
     '<div class="cba-ig-hl"><span>$1</span></div>'),
    ('CB · Instagram row — profile grid', line('IG', 'grid', T),
     '<div class="cba-ig-grid"><span>$1</span></div>'),
    ('CB · Instagram row — post header', line('IG', 'post', W + r'\|' + W + r'@?([^|\n]+?)', opt(O + opt(O))),
     '<div class="cba-ig-ph0" data-cb-row><span class="cba-ig-ring"><span class="cba-av">$1</span></span>'
     '<span><b data-w>$1</b><span class="cba-ig-v">$3</span><small>$2</small></span></div>'),
    ('CB · Instagram row — photo', line('IG', 'photo', T),
     '<div class="cba-ig-ph" data-cb-do="heart"><span>$1</span></div>'),
    ('CB · Instagram row — stats', line('IG', 'stats', R, opt(O)),
     '<div class="cba-ig-s" data-cb-row><div class="cba-ig-st0">'
     + btn('cba-ig-lk', 'data-cb-tap="liked {who}\'s Instagram post"', '<u></u>')
     + btn('', 'data-cb-draft="insta: "', '💬') + btn('', 'data-cb-tap="shared {who}\'s Instagram post"', '✈')
     + btn('cba-ig-sv', 'data-cb-tap="saved {who}\'s Instagram post"', '<u></u>')
     + '</div><div class="cba-ig-likes"><span data-n>$1</span> likes<small>$2</small></div></div>'),
    ('CB · Instagram row — caption', line('IG', 'caption', W + r'\|' + W + r'@?([^|\n]+?)', T),
     '<div class="cba-ig-cap"><b>$1</b> $2</div>'),
    ('CB · Instagram row — comment', line('IG', 'comment', W + r'\|' + W + r'@?([^|\n]+?)', R, opt(O)),
     '<div class="cba-ig-c" data-cb-row><span><b data-w>$1</b> <span data-t>$2</span></span>'
     + btn('', 'data-cb-tap="liked {who}\'s comment: {txt}"', '<u></u><i data-n>$3</i>') + '</div>'),
    ('CB · Instagram row — story', line('IG', 'story', W + r'\|' + W + r'@?([^|\n]+?)', R, opt(O)),
     '<details class="cba-ig-story" data-cb-row><summary><span class="cba-av">$1</span><b data-w>$1</b><small>$3</small>'
     '<i>tap to view</i></summary><div><span>$2</span></div>' + compose("insta: (replying to {who}'s story) ", 'Send message') + '</details>'),
    ('CB · Instagram row — reel', line('IG', 'reel', R, opt(O + opt(O))),
     '<div class="cba-ig-reel"><span>$1</span><small>$2</small><i>$3</i></div>'),

    # ── Private photos ──
    ('CB · Private row — header', line('PX', 'head', R, opt(O)),
     '<div class="cba-px-top"><span class="cba-av">$2</span><span><b data-w>$2</b><small>$1</small></span></div>'),
    ('CB · Private row — photo', line('PX', 'pic', W + r'\|' + W + '(in|out)', R, R, opt(O + opt(O))),
     '<div class="cba-px-pic" data-cb-row data-s="$1"><label class="cba-px-tile"><input type="checkbox">'
     '<span class="cba-px-img"><span data-t>$3</span></span><span class="cba-px-veil">Tap to view<i>$5</i></span></label>'
     '<span class="cba-px-cap">$4</span><span class="cba-px-pa"><small>$2</small>'
     + btn('', 'data-cb-tap="hearted the photo: {txt}"', '<u></u>') + '</span></div>'),
    ('CB · Private row — received', line('PX', 'in', R, T),
     '<div class="cba-px-in"><span>$2</span><small>$1</small></div>'),
    ('CB · Private row — sent', line('PX', 'out', R, T),
     '<div class="cba-px-out"><span>$2</span><small>$1</small></div>'),
    ('CB · Private row — reaction', line('PX', 'react', T),
     '<div class="cba-px-rx"><span>$1</span></div>'),
    ('CB · Private row — typing', line('PX', 'typing', T),
     '<div class="cba-px-ty"><span class="cba-dots"><i></i><i></i><i></i></span>$1</div>'),
    ('CB · Private row — system', line('PX', 'sys', T),
     '<div class="cba-px-sys">$1</div>'),

    # ── Fan platform ──
    ('CB · Fan platform row — bubble header', line('FP', 'head', R, opt(O + opt(O))),
     '<div class="cba-fp-top"><span class="cba-av">$1</span><span><b data-w>$1</b><small>$2</small></span><i>$3</i></div>'),
    ('CB · Fan platform row — idol message', line('FP', 'msg', R, T),
     '<div class="cba-fp-m" data-cb-row><span data-t>$2</span><time>$1</time>'
     + btn('', 'data-cb-tap="hearted {who}\'s message: {txt}"', '<u></u>') + '</div>'),
    ('CB · Fan platform row — idol photo', line('FP', 'photo', R, T),
     '<div class="cba-fp-ph"><span><span>$2</span></span><time>$1</time></div>'),
    ('CB · Fan platform row — voice memo', line('FP', 'voice', R, R, opt(T)),
     '<div class="cba-fp-vo"><label><input type="checkbox"><span class="cba-fp-wave"><u></u><i>$2</i></span>'
     '<span class="cba-fp-say">$3</span><small>tap to play</small></label><time>$1</time></div>'),
    ('CB · Fan platform row — translation', line('FP', 'trans', T),
     '<details class="cba-fp-tr"><summary>See translation</summary>$1</details>'),
    ('CB · Fan platform row — fan reply', line('FP', 'reply', R, T),
     '<div class="cba-fp-re"><span>$2</span><time>$1</time></div>'),
    ('CB · Fan platform row — live header', line('FP', 'live', R, R, R, opt(O)),
     '<div class="cba-fp-lt" data-cb-row data-cb-keep><div><span class="cba-av">$1</span><b data-w>$1</b>'
     + btn('cba-js', 'data-cb-do="play"', '▶ Replay') + '<span class="cba-live">LIVE</span></div><span>$2</span>'
     '<small><i>👁 <u data-n>$3</u></i><i>💗 $4</i></small><span class="cba-fp-hearts"><i>♥</i><i>♥</i><i>♥</i><i>♥</i></span></div>'),
    ('CB · Fan platform row — idol speaking', line('FP', 'say', T),
     '<div class="cba-fp-say2">$1</div>'),
    ('CB · Fan platform row — live chat', line('FP', 'chat', R, T),
     f'<div class="cba-fp-ch" data-cb-row><b data-w {BTN} data-cb-draft="fan: @{{who}} ">$1</b><span data-t>$2</span></div>'),
    ('CB · Fan platform row — hearts / gift', line('FP', 'heart', R, T),
     '<div class="cba-fp-hrt"><b>$1</b> $2</div>'),
    ('CB · Fan platform row — heart goal', line('FP', 'goal', R, PCT),
     '<div class="cba-fp-goal" style="--p:$2"><span>🎯 $1</span><i>$2%</i></div>'),
    ('CB · Fan platform row — pinned notice', line('FP', 'pin', T),
     '<div class="cba-fp-pin">$1</div>'),
    ('CB · Fan platform row — system', line('FP', 'sys', T),
     '<div class="cba-fp-sys">$1</div>'),
]
ROWS = [(n, f, r + ROW) for n, f, r in ROWS]

CATCH_ALL = ('CB · Chat/Press row — catch-all (malformed lines)',
             r'/^(?:TW|DC|PR|AIM|FLIP|MS|XT|RD|DT|BR|IG|PX|CR|FP)' + G + W + r'([^\n]+?)' + W + '$/gm',
             '<div class="cba-raw">$1</div>' + ROW)

# Two or more photos in a row become a swipeable strip (runs after the rows are joined).
CAROUSEL = ('CB · App — photo carousel (two or more photos in a row)',
            r'/(?:<div class="cba-(?:dt|ig)-ph"[^>]*>(?:(?!<\/div>)[\s\S])*?<\/div>){2,}/g',
            '<div class="cba-car">{{match}}</div>')

# ───────────────────────────────────────── shells ─────────────────────────────────────────
def shell(tag):
    return r'/\[\[' + tag + r'\]\]\s*([\s\S]*?)\s*\[\[\/' + tag + r'\]\]/g'


def press(kind, cls, app):
    return (f'CB · Shell — Press {kind}', shell(kind.upper()),
            f'<div class="cba cba-pr cba-pr-{cls}" data-cb-app="{app}"><div class="cba-pr-body">$1</div><div class="cba-pr-foot">'
            + btn('', 'data-cb-tap="shared the story {txt} from {who}"', '↗ Share')
            + btn('', 'data-cb-tap="saved the story {txt} from {who}"', '🔖 Save')
            + compose('comment: ', 'Leave a comment…') + '</div></div>')


SHELLS = [
    ('CB · Shell — Twitch chat', shell('TWITCH'),
     '<div class="cba cba-tw" data-cb-app="Twitch"><div class="cba-tw-scroll" data-cb-feed>$1</div><div class="cba-tw-foot">'
     + compose('twitch: ', 'Send a message', '<span>🙂</span>') + '<div class="cba-tw-acts">'
     + btn('', 'data-cb-draft="twitch: cheers 100 bits — "', '💎 Bits')
     + btn('', 'data-cb-tap="clipped that moment of {who}\'s stream"', '✂️ Clip')
     + btn('cba-tw-chat', 'data-cb-draft="twitch: "', 'Chat') + '</div></div></div>'),
    ('CB · Shell — Discord window', shell('DISCORD'),
     '<div class="cba cba-dc" data-cb-app="Discord"><div class="cba-dc-body">$1</div><div class="cba-dc-foot">'
     + compose('discord: ', '⊕&nbsp; Message', '<span>🎁 GIF 🙂</span>') + '</div></div>'),
    press('tabloid', 'tab', 'the tabloid'),
    press('blog', 'blog', 'the gossip blog'),
    press('mag', 'mag', 'the magazine'),
    press('blind', 'blind', 'the blind item'),
    ('CB · Shell — X post', shell('X'),
     '<div class="cba cba-x" data-cb-app="X">$1' + compose('tweet: ', 'Post your reply') + '</div>'),
    ('CB · Shell — Reddit thread', shell('REDDIT'),
     '<div class="cba cba-rd" data-cb-app="Reddit">$1' + compose('reddit: ', 'Add a comment') + '</div>'),
    ('CB · Shell — Dating app', shell('DATING'),
     '<div class="cba cba-dt" data-cb-app="the dating app"><div class="cba-dt-body">$1</div><div class="cba-dt-foot"><div class="cba-dt-act">'
     + btn('cba-dt-no', 'data-cb-group="swipe" data-cb-tap="swiped left on {who} (pass)" aria-label="Pass"', '✕')
     + btn('cba-dt-su', 'data-cb-group="swipe" data-cb-tap="super-liked {who}" aria-label="Super like"', '★')
     + btn('cba-dt-ys', 'data-cb-group="swipe" data-cb-tap="swiped right on {who} (like)" aria-label="Like"', '♥')
     + '</div>' + compose('dating: ', 'Type a message') + '</div></div>'),
    ('CB · Shell — Browser', shell('BROWSER'),
     '<div class="cba cba-br" data-cb-app="the browser"><div class="cba-br-body">$1</div><div class="cba-br-foot"></div></div>'),
    ('CB · Shell — Browser (incognito)', shell('INCOGNITO'),
     '<div class="cba cba-br cba-br-inc" data-cb-app="the private browser window"><div class="cba-br-body">$1</div><div class="cba-br-foot"></div></div>'),
    ('CB · Shell — Instagram', shell('INSTA'),
     '<div class="cba cba-ig" data-cb-app="Instagram"><div class="cba-ig-bar"><b>Instagram</b><span>♡ &nbsp;✉</span></div>$1'
     '<div class="cba-ig-foot">' + compose('insta: ', 'Add a comment…') + '</div></div>'),
    ('CB · Shell — Private photos', shell('PRIVATE'),
     '<div class="cba cba-px" data-cb-app="the private chat"><div class="cba-px-body">$1</div><div class="cba-px-foot">'
     + compose('dm: ', 'Message…') + '</div></div>'),
    ('CB · Shell — Fan platform chat (bubble)', shell('BUBBLE'),
     '<div class="cba cba-fp cba-fp-b" data-cb-app="the fan app"><div class="cba-fp-body">$1</div><div class="cba-fp-foot">'
     + compose('fan: ', 'Reply (only they can see it)') + '</div></div>'),
    ('CB · Shell — Fan platform livestream', shell('LIVE'),
     '<div class="cba cba-fp cba-fp-l" data-cb-app="the fan livestream"><div class="cba-fp-lbody" data-cb-feed>$1</div><div class="cba-fp-lfoot">'
     + compose('fan: ', 'Say something…')
     + btn('', 'data-cb-tap="sent hearts on {who}\'s live" data-cb-do="hearts" aria-label="Send hearts"', '♥') + '</div></div>'),
]

# ───────────────────────────── you, typing into an app (your messages) ─────────────────────────────
SAY_FIND = r'/^[ \t]*(twitch|discord|tweet|reddit|insta|dm|dating|fan|comment|search):[ \t]*(\S[^\n]*?)[ \t]*$/gmi'
SAY = [
    ('CB · On screen — you type into an app (prompt)', SAY_FIND,
     "[On screen, {{user}} types this into $1: “$2” — show it land there in the next panel, and let people react to it.]",
     dict(placement=[1], prompt_only=True)),
    ('CB · On screen — you type into an app (chip)', SAY_FIND,
     '<div class="cba-say" data-a="$1"><span>$2</span></div>', dict(placement=[1])),
]

# ───────────────────────────────────────── stylesheets ─────────────────────────────────────────
SHEETS = [
    ('base', '00-base.css', 'class="cba'),
    ('Twitch', '10-twitch.css', 'class="cba cba-tw"'),
    ('Discord', '20-discord.css', 'class="cba cba-dc"'),
    ('X', '30-x.css', 'class="cba cba-x"'),
    ('Reddit', '40-reddit.css', 'class="cba cba-rd"'),
    ('Press', '50-press.css', 'class="cba cba-pr '),
    ('Dating', '60-dating.css', 'class="cba cba-dt"'),
    ('Browser', '70-browser.css', 'class="cba cba-br'),
    ('Instagram', '80-insta.css', 'class="cba cba-ig"'),
    ('Private photos', '90-private.css', 'class="cba cba-px"'),
    ('Fan platform', '95-fan.css', 'class="cba cba-fp '),
]


def minify(css):
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    css = re.sub(r'\s*\n\s*', '', css)
    return css.strip()


def sheet_scripts():
    out = []
    for name, file, needle in SHEETS:
        css = minify((HERE / 'css' / file).read_text(encoding='utf-8'))
        find = '/' + GUARD + r'^(?=[\s\S]*' + needle + r')([\s\S]*)$/'
        out.append((f'CB · Apps — stylesheet · {name} (keep after the shells)', find, '$1\n\n<style>' + css + '</style>',
                    dict(substitute=1)))
    return out


# ───────────────────────────────────────── prompts ─────────────────────────────────────────
# New line types, added to each app's FORMAT list just before its closing tag.
PROMPT_LINES = {
    'cb_twitch_rx': [('[[/TWITCH]]',
        'TW> pin|username|a pinned message (sits at the top of chat)\n'
        'TW> poll|question|option A|62|option B|38     (pred instead of poll = a channel-points prediction; a third option|number pair is allowed)\n'
        'TW> hype|level|percent to the next level (a hype train, when subs and bits pile up)\n'
        'TW> redeem|username|channel-point reward|cost\n')],
    'cb_discord_rx': [('[[/DISCORD]]',
        'DC> embed|site name|link title|one-line description   (a link preview, directly BELOW the msg that posted it)\n'
        'DC> voice|voice channel name|who is in it, comma-separated\n'
        'DC> thread|thread name|message count|its last line\n'
        'DC> new                                 (the red NEW line: everything below it is unread)\n'
        'DC> date|October 12                     (a day divider)\n')],
    'cb_x_rx': [('[[/X]]',
        'XT> poll|option A|61|option B|39|12,408 votes · 3 hours left   (belongs to the post above it)\n'
        'XT> note|a community note: the context readers added under the post\n'
        'XT> trend|category (Trending · Music)|the trending topic|post count (48.2K posts)\n')],
    'cb_reddit_rx': [('[[/REDDIT]]',
        'RD> mod|a stickied moderator comment (thread locked, a rule reminder, "OP has been verified")\n')],
    'cb_press': [('[[/TABLOID]]',
        'PR> ticker|a BREAKING line that scrolls under the masthead (goes right after outlet)\n'
        'PR> byline|reporter or blogger|date · read time\n'
        'PR> tags|comma-separated topic tags\n'
        'PR> related|a "read next" headline (one or two, at the end)\n')],
    'cb_dating_rx': [('[[/DATING]]',
        "DT> compat|87|the app's one-line reason you two would get along\n")],
    'cb_browser_rx': [('[[/BROWSER]]',
        'BR> notice|a banner on the page (a paywall, a cookie wall, "Are you still there?", a login prompt)\n'
        'BR> dl|file name|size · status (a download at the bottom of the window)\n')],
    'cb_insta_rx': [('[[/INSTA]]',
        'IG> highlights|names of the story highlights on a profile, comma-separated\n'
        'IG> grid|what the top three to six photos on the profile show, comma-separated (a few words each)\n'
        'IG> reel|what the reel shows|audio name|play count\n')],
    'cb_private_rx': [('[[/PRIVATE]]',
        'PX> react|an emoji reaction left on the line above it\n'
        'PX> typing|Kael is typing…\n')],
    'cb_fanplatform_rx': [
        ('[[/BUBBLE]]', 'FP> trans|a translation of the message above it (when the idol writes in another language)\n'),
        ('[[/LIVE]]', 'FP> goal|what the hearts are for (a song, an encore)|percent reached\n'
                      'FP> pin|a pinned notice from the staff\n')],
}
# Wording that only the full-length prompts have.
PROMPT_TWEAKS = {
    'cb_twitch_rx': [('one or two events at most.', 'one or two events at most. pin / poll / pred / hype / redeem only when the stream would really have one.')],
}
# One shared line: how {{user}}'s own taps and typed lines arrive.
ON_SCREEN = ("\nON-SCREEN INPUT: a bracketed note such as [On screen, {{user}} …] means she tapped or typed in one of these apps "
             "(a like, a vote, a follow, a line in chat). Treat it as something she did: show it in the next panel where it belongs, "
             "and let the people who would notice react.")

REMOVE_PREFIXES = (
    'CB · Chat inline', 'CB · Twitch inline', 'CB · Discord inline', 'CB · X inline', 'CB · Reddit inline', 'CB · Dating inline',
    'CB · Browser inline', 'CB · Instagram inline', 'CB · App inline',
    'CB · Twitch row', 'CB · Discord row', 'CB · Press row', 'CB · X row', 'CB · Reddit row', 'CB · Dating row', 'CB · Browser row',
    'CB · Instagram row', 'CB · Private row', 'CB · Fan platform row', 'CB · Chat/Press row — catch-all',
    'CB · Shell — Twitch', 'CB · Shell — Discord', 'CB · Shell — Press', 'CB · Shell — X post', 'CB · Shell — Reddit',
    'CB · Shell — Dating', 'CB · Shell — Browser', 'CB · Shell — Instagram', 'CB · Shell — Private', 'CB · Shell — Fan platform',
    'CB · App —', 'CB · Apps —', 'CB · On screen —',
)
VERSIONS = {
    'full': ('CALLBOARD v1.6.9', 'CALLBOARD v1.7.0'),
    'lite': ('CALLBOARD LITE v1.6.9', 'CALLBOARD LITE v1.7.0'),
    'lab': ('CALLBOARD LAB v0.12 (experimental, built on CALLBOARD v1.6.8)', 'CALLBOARD LAB v0.13 (experimental, built on CALLBOARD v1.7.0)'),
}


def build(src, dst, label):
    d = json.loads(Path(src).read_text(encoding='utf-8'))
    rx = d['extensions']['regex_scripts']
    template = {k: v for k, v in rx[0].items() if k not in ('id', 'scriptName', 'findRegex', 'replaceString')}

    def make(name, find, rep, placement=(1, 2), prompt_only=False, substitute=0):
        s = copy.deepcopy(template)
        s.update(id=str(uuid.uuid5(uuid.NAMESPACE_URL, 'callboard/' + name)), scriptName=name, findRegex=find, replaceString=rep,
                 placement=list(placement), promptOnly=prompt_only, markdownOnly=not prompt_only, minDepth=None, maxDepth=None,
                 disabled=False, runOnEdit=True, substituteRegex=substitute, trimStrings=[])
        return s

    gone = lambda s: s['scriptName'].startswith(REMOVE_PREFIXES)
    first = {}
    for key, test in (('inline', lambda n: ' inline' in n), ('row', lambda n: ' row' in n and 'catch-all' not in n),
                      ('shell', lambda n: n.startswith('CB · Shell'))):
        first[key] = next(s['scriptName'] for s in rx if gone(s) and test(s['scriptName']))
    out = []
    for s in rx:
        n = s['scriptName']
        if n == first['inline']:
            out += [make(*x) for x in INLINE]
        if n == first['row']:
            out += [make(*x) for x in ROWS]
        if n == first['shell']:
            out += [make(*x) for x in SHELLS]
        if n.startswith('CB · Chat/Press row — catch-all'):
            out.append(make(*CATCH_ALL))
        if n.startswith('CB · Visuals — collapse old chat/press blocks'):
            out += [make(a, b, c, placement=kw['placement'], prompt_only=kw.get('prompt_only', False)) for a, b, c, kw in SAY]
            out += [make(a, b, c, **kw) for a, b, c, kw in sheet_scripts()]
        if not gone(s):
            # The Lab's console and effects stylesheets get the same "the Suite serves it" guard.
            if 'stylesheet' in n and s['findRegex'].startswith('/^(?=') and '<style>' in s['replaceString']:
                s = dict(s, findRegex='/' + GUARD + s['findRegex'][1:], substituteRegex=1)
            out.append(s)
        if n.startswith('CB · Chat/Press — join rendered rows'):
            out.append(make(*CAROUSEL))
    d['extensions']['regex_scripts'] = out

    P = {p['identifier']: p for p in d['prompts']}
    for ident, inserts in PROMPT_LINES.items():
        if ident not in P:
            continue
        text = P[ident]['content']
        for close, lines in inserts:
            assert text.count(close + '\n') == 1, (ident, close)
            if lines.split('|')[0] not in text.replace(close, ''):
                pass
            text = text.replace(close + '\n', lines + close + '\n', 1)
        for old, new in PROMPT_TWEAKS.get(ident, []):
            text = text.replace(old, new, 1)
        P[ident]['content'] = text
    if 'cb_ooc' in P and 'ON-SCREEN INPUT' not in P['cb_ooc']['content']:
        text = P['cb_ooc']['content']
        assert '</ooc_protocol>' in text
        P['cb_ooc']['content'] = text.replace('\n</ooc_protocol>', ON_SCREEN + '\n</ooc_protocol>')
    old, new = VERSIONS[label]
    assert old in P['cb_readme']['content'], 'version line not found'
    P['cb_readme']['content'] = P['cb_readme']['content'].replace(old, new)
    Path(dst).write_text(json.dumps(d, ensure_ascii=False, indent=4), encoding='utf-8')
    names = [s['scriptName'] for s in out]
    assert len(names) == len(set(names)), [n for n in names if names.count(n) > 1]
    print(f'{dst}: {len(d["prompts"])} prompts, {len(out)} regex scripts (was {len(rx)})')


if __name__ == '__main__':
    build(*sys.argv[1:4])
