// 📱 App panels: makes the Twitch, Discord, X, Reddit, Press, Dating, Browser, Instagram,
// Private Photos and Fan Platform panels tappable, and serves their stylesheet once for
// the whole page instead of once per message.
//
// The preset's regex writes plain HTML with a few data- attributes; everything here hangs
// off those through one click listener on the chat:
//   data-cb-tap="liked {who}'s post: {txt}"   a toggle. On the newest reply it also queues a
//                                             hidden note that rides with your next message.
//   data-cb-draft="twitch: @{who} "           puts a line in the message box for you to finish.
//   data-cb-do="play|fold|heart|hearts"       replay a live chat, fold a Reddit thread, etc.
// {who}, {txt} and {me} are filled from the row the button sits in.

const PROMPT_KEY = 'callboard_taps';
const MAX_TAPS = 6;
const taps = new Map();      // key → note text
let getSettings = () => ({});
let regex = null;
let sheetOn = false;
let sheetKey = '';
let hinted = false;

const ctx = () => SillyTavern.getContext();
const clip = (s, n = 140) => (s.length > n ? s.slice(0, n - 1).trimEnd() + '…' : s);
const clean = (s) => String(s ?? '').replace(/\s+/g, ' ').trim();

export function setDraft(text, { append = false } = {}) {
    const ta = document.getElementById('send_textarea');
    if (!ta) return null;
    ta.value = append && ta.value.trim() ? ta.value.replace(/\s*$/, '\n') + text : text;
    ta.dispatchEvent(new Event('input', { bubbles: true }));
    ta.focus();
    ta.setSelectionRange(ta.value.length, ta.value.length);
    return ta;
}

// ─────────────────────────── reading a row ───────────────────────────

/** The nearest element matching `sel`: in this row, else in the rows above it, else further up the panel. */
function near(el, sel) {
    const panel = el.closest('[data-cb-app]');
    let node = el.closest('[data-cb-row]') ?? el;
    while (node && panel?.contains(node) && node !== panel) {
        for (let n = node; n; n = n.previousElementSibling) {
            const hit = n.matches(sel) ? n : n.querySelector(sel);
            if (hit) return hit;
        }
        node = node.parentElement;
    }
    return panel?.querySelector(sel) ?? null;
}

/** An element's own words, without the text of the small tags inside it (an OP tag, a badge). */
function ownText(el) {
    if (!el) return '';
    const own = [...el.childNodes].filter(n => n.nodeType === Node.TEXT_NODE).map(n => n.textContent).join(' ');
    return clean(own) || clean(el.textContent);
}

function fill(template, el, quoted = true) {
    return template.replace(/\{(who|txt|me)\}/g, (_, key) => {
        if (key === 'who') return ownText(near(el, '[data-w]')) || 'someone';
        // Quoted here, not in the template: SillyTavern restyles quote marks it finds in message HTML, attributes included.
        const quote = (t) => (t && quoted ? `“${t.replace(/^["“”']+|["“”']+$/g, '')}”` : t);
        if (key === 'txt') return quote(clip(clean(near(el, '[data-t]')?.textContent)));
        const me = el.querySelector('[data-me]') ?? el.parentElement?.querySelector(':scope > [data-me]');
        if (me) return quote(clip(clean(me.textContent), 80));
        return clip(clean(el.textContent).replace(/\s*\d[\d.,]*[KkMm]?$/, ''), 80);
    }).replace(/:\s*$/, '');
}

// ─────────────────────────── counts ───────────────────────────

function countNode(el) {
    return el.querySelector('[data-n]')
        ?? el.parentElement?.querySelector(':scope > [data-n]')
        ?? el.closest('[data-cb-row]')?.querySelector('[data-n]')
        ?? null;
}

/** Bumps a plain number ("412", "1,204"); rounded ones ("1.2K") are left alone. */
function bump(el, by) {
    const node = countNode(el);
    if (node) {
        const text = node.textContent.trim();
        if (!/^-?\d[\d,]*$/.test(text)) return;
        const next = Number(text.replace(/,/g, '')) + by;
        node.textContent = text.includes(',') || Math.abs(next) >= 10000 ? next.toLocaleString('en-US') : String(next);
        return;
    }
    // a reaction pill: "💀 4"
    const last = el.lastChild;
    if (last?.nodeType === Node.TEXT_NODE) {
        const m = last.textContent.match(/^(.*?)(\d+)(\s*)$/s);
        if (m) last.textContent = m[1] + Math.max(0, Number(m[2]) + by) + m[3];
    }
}

// ─────────────────────────── taps → hidden notes ───────────────────────────

function noteText() {
    if (!taps.size) return '';
    const list = [...taps.values()].map((t, i) => (taps.size > 1 ? `(${i + 1}) ${t}` : t)).join(' ');
    return `[On screen, ${ctx().name1} just did this in the app shown above: ${list} Show it where it belongs in the next panel, and let the people who would notice react.]`;
}

function syncTaps() {
    const { setExtensionPrompt } = ctx();
    if (typeof setExtensionPrompt === 'function') setExtensionPrompt(PROMPT_KEY, noteText(), 1, 0, false, 0);
    renderTray();
}

function clearTaps() {
    if (!taps.size) return;
    taps.clear();
    syncTaps();
}

function renderTray() {
    let tray = document.getElementById('cb-taps');
    if (!taps.size) {
        tray?.remove();
        return;
    }
    if (!tray) {
        tray = document.createElement('div');
        tray.id = 'cb-taps';
        const form = document.getElementById('send_form');
        if (!form) return;
        form.before(tray);
        tray.addEventListener('click', (ev) => {
            const key = ev.target.closest('[data-cb-untap]')?.dataset.cbUntap;
            if (key === undefined) return;
            if (key === '*') {
                document.querySelectorAll('#chat [data-cb-tapkey]').forEach(el => setOn(el, false));
                taps.clear();
            } else {
                document.querySelectorAll(`#chat [data-cb-tapkey="${CSS.escape(key)}"]`).forEach(el => setOn(el, false));
                taps.delete(key);
            }
            syncTaps();
        });
    }
    const esc = (s) => s.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
    tray.innerHTML = '<span class="cb-taps-label" title="These go to the model with your next message, as a hidden note.">📱 With your next message</span>'
        + [...taps].map(([key, text]) => `<span class="cb-tap-chip">${esc(clip(text, 70))}<i data-cb-untap="${esc(key)}" title="Undo">✕</i></span>`).join('')
        + (taps.size > 1 ? '<span class="cb-tap-chip cb-tap-clear" data-cb-untap="*">clear all</span>' : '');
}

function setOn(el, on) {
    const was = 'on' in el.dataset;
    if (was === on) return;
    if (on) el.dataset.on = '1'; else delete el.dataset.on;
    bump(el, (Number(el.dataset.cbD) || 1) * (on ? 1 : -1));
    if (!on && el.dataset.cbTapkey) {
        taps.delete(el.dataset.cbTapkey);
        delete el.dataset.cbTapkey;
    }
}

function tap(el, mes) {
    const on = !('on' in el.dataset);
    const group = el.dataset.cbGroup;
    if (on && group) {
        for (const other of el.parentElement.querySelectorAll(`:scope > [data-cb-group="${group}"]`)) {
            if (other !== el) setOn(other, false);
        }
    }
    setOn(el, on);
    if (!on) return syncTaps();
    if (!mes?.classList.contains('last_mes')) {
        if (!hinted) {
            hinted = true;
            toastr.info('Taps on older replies are just for show. On the newest reply they also reach the story.', 'CALLBOARD');
        }
        return syncTaps();
    }
    if (taps.size >= MAX_TAPS) {
        setOn(el, false);
        toastr.info(`Up to ${MAX_TAPS} taps ride with one message. Undo one first.`, 'CALLBOARD');
        return;
    }
    const text = fill(el.dataset.cbTap, el).replace(/[.\s]*$/, '.');
    const key = `${mes.getAttribute('mesid')}|${text}`;
    el.dataset.cbTapkey = key;
    taps.set(key, text);
    syncTaps();
}

// ─────────────────────────── things a button can do ───────────────────────────

const byClass = (root, part) => root.querySelector(`[class*="${part}"]`);

/** Live chats (Twitch, fan livestream): play the messages back one at a time. */
function play(panel, button) {
    const feed = panel.querySelector('[data-cb-feed]');
    if (!feed) return;
    const stop = () => {
        clearTimeout(feed.cbTimer);
        feed.cbTimer = null;
        for (const r of feed.children) { r.removeAttribute('data-cb-wait'); r.removeAttribute('data-cb-new'); }
        if (button?.isConnected) button.textContent = '▶ Replay';
    };
    if (feed.cbTimer) return stop();
    const rows = [...feed.children].filter(r => !r.hasAttribute('data-cb-keep'));
    if (!rows.length) return;
    rows.forEach(r => r.setAttribute('data-cb-wait', ''));
    if (button) button.textContent = '⏸ Stop';
    const viewers = panel.querySelector('[data-cb-keep] [data-n]');
    let i = 0;
    const step = () => {
        if (!feed.isConnected) return;
        const row = rows[i++];
        if (!row) return stop();
        row.removeAttribute('data-cb-wait');
        row.setAttribute('data-cb-new', '');
        feed.scrollTop = feed.scrollHeight;
        if (viewers && /^\d[\d,]*$/.test(viewers.textContent.trim())) {
            const n = Number(viewers.textContent.replace(/,/g, '')) + Math.round((Math.random() - 0.35) * 14);
            viewers.textContent = Math.max(1, n).toLocaleString('en-US');
        }
        const next = rows[i];
        feed.cbTimer = setTimeout(step, next ? Math.min(1400, 260 + clean(next.textContent).length * 14) : 400);
    };
    feed.scrollTop = 0;
    feed.cbTimer = setTimeout(step, 350);
}

/** Reddit: fold a comment and the replies under it. */
function fold(button) {
    const row = button.closest('[data-d]');
    if (!row) return;
    const folded = !row.hasAttribute('data-cb-fold');
    row.toggleAttribute('data-cb-fold', folded);
    button.textContent = folded ? '[+]' : '[–]';
    const depth = Number(row.dataset.d);
    for (let n = row.nextElementSibling; n?.hasAttribute('data-d') && Number(n.dataset.d) > depth; n = n.nextElementSibling) {
        n.toggleAttribute('data-cb-hid', folded);
    }
}

/** Fan livestream: a burst of hearts floating up the stream. */
function hearts(panel) {
    const lane = byClass(panel, 'cba-fp-hearts');
    if (!lane) return;
    for (let i = 0; i < 7; i++) {
        const h = document.createElement('i');
        h.textContent = '♥';
        h.style.cssText = `left:${4 + Math.random() * 22}px;color:${['#ff7ab8', '#b9a6ff', '#ffd166', '#ff5d8f'][i % 4]};`
            + `--dx:${Math.round((Math.random() - 0.5) * 26)}px;animation:cba-rise ${1.3 + Math.random()}s ease-out ${i * 0.09}s forwards;`;
        h.addEventListener('animationend', () => h.remove());
        lane.append(h);
    }
}

/** Instagram: double-tap a photo to like it. */
function onDoubleClick(event) {
    const photo = event.target.closest?.('#chat [data-cb-do="heart"]');
    if (!photo) return;
    event.preventDefault();
    photo.removeAttribute('data-cb-heart');
    void photo.offsetWidth;
    photo.setAttribute('data-cb-heart', '');
    const like = byClass(photo.closest('[data-cb-app]'), 'cba-ig-lk');
    if (like && !('on' in like.dataset)) tap(like, photo.closest('.mes'));
}

function onClick(event) {
    const el = event.target.closest?.('[data-cb-tap], [data-cb-draft], [data-cb-do]');
    if (!el || !el.closest('#chat') || el.dataset.cbAct) return;
    const panel = el.closest('[data-cb-app]');
    const mes = el.closest('.mes');
    if (!panel) return;
    const act = el.dataset.cbDo;
    if (act === 'heart') return;   // double-click only
    event.preventDefault();
    if (act === 'play') return play(panel, el);
    if (act === 'fold') return fold(el);
    if (act === 'hearts') {
        hearts(panel);
        if ('on' in el.dataset) return;
    }
    if (el.dataset.cbDraft !== undefined) return void setDraft(fill(el.dataset.cbDraft, el, false).replace(/\s*$/, ' '), { append: true });
    if (el.dataset.cbTap) tap(el, mes);
}

function onKey(event) {
    if (event.key !== 'Enter' && event.key !== ' ') return;
    const el = event.target.closest?.('#chat [data-cb-app] [role="button"]');
    if (el && !el.dataset.cbAct) onClick(event);
}

/** When a reply lands: play its live chat once, if the setting is on. */
function onReply() {
    if (!getSettings().appsAutoplay || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    const panel = [...document.querySelectorAll('#chat .mes.last_mes [data-cb-feed]')].at(-1)?.closest('[data-cb-app]');
    if (panel) play(panel, panel.querySelector('[data-cb-do="play"]'));
}

// ─────────────────────────── one stylesheet for the whole page ───────────────────────────
// The preset's stylesheet scripts append their <style> to every message that needs it, and
// SillyTavern parses each copy again on every redraw (every streaming tick). Each of those
// scripts starts with (?!{{cb_css}}): when this macro returns nothing they skip themselves,
// and the same CSS is served here, once.

const NEWEST = ':is([class~="last_mes"] *)';
const SUITE = ':is(body[class~="cb-apps"] *)';

function splitSelectors(text) {
    const out = [];
    let depth = 0;
    let cur = '';
    for (const ch of text) {
        if (ch === '(' || ch === '[') depth++;
        else if (ch === ')' || ch === ']') depth--;
        if (ch === ',' && depth === 0) { out.push(cur); cur = ''; } else cur += ch;
    }
    out.push(cur);
    return out.map(s => s.trim()).filter(Boolean);
}

/**
 * Same result as SillyTavern's own treatment of message styles: `.mes_text ` in front of
 * every selector and custom- on class names. Declarations are passed through untouched.
 */
function scopeCss(css) {
    let out = '';
    let i = 0;
    while (i < css.length) {
        const open = css.indexOf('{', i);
        if (open < 0) break;
        const head = css.slice(i, open).trim();
        let depth = 1;
        let j = open + 1;
        while (j < css.length && depth) {
            if (css[j] === '{') depth++;
            else if (css[j] === '}') depth--;
            j++;
        }
        const body = css.slice(open + 1, j - 1);
        if (/^@(media|supports)\b/.test(head)) out += `${head}{${scopeCss(body)}}\n`;
        else if (head.startsWith('@import')) out += '';
        else if (head.startsWith('@')) out += `${head}{${body}}\n`;
        else {
            // "Only on the newest message" and "only with the Suite" are written as attribute tests so they
            // survive SillyTavern's own scoping; here they become plain class selectors, which browsers track far more cheaply.
            const sel = splitSelectors(head).map((s) => {
                let prefix = '.mes_text ';
                if (s.includes(NEWEST)) { s = s.split(NEWEST).join(''); prefix = '.mes.last_mes .mes_text '; }
                if (s.includes(SUITE)) { s = s.split(SUITE).join(''); prefix = 'body.cb-apps ' + prefix; }
                return prefix + s.replace(/\.(?!custom-)(-?[_a-zA-Z][\w-]*)/g, '.custom-$1');
            }).join(',');
            out += `${sel}{${body}}\n`;
        }
        i = j;
    }
    return out;
}

function presetCss() {
    let scripts = [];
    try { scripts = regex?.getRegexScripts?.({ allowedOnly: true }) ?? []; } catch { return ''; }
    return scripts
        .filter(s => !s.disabled && String(s.findRegex).includes('{{cb_css}}'))
        .flatMap(s => [...String(s.replaceString).matchAll(/<style>([\s\S]*?)<\/style>/g)].map(m => m[1]))
        .join('\n');
}

export function refreshSheet() {
    const raw = getSettings().sharedSheet === false ? '' : presetCss();
    if (raw === sheetKey) return;
    sheetKey = raw;
    let css = '';
    if (raw) {
        try {
            css = scopeCss(raw.replace(/\/\*[\s\S]*?\*\//g, ''));
        } catch (err) {
            console.warn('[CALLBOARD] Could not prepare the shared stylesheet; messages keep their own.', err);
        }
    }
    let tag = document.getElementById('callboard-sheet');
    if (!css) {
        tag?.remove();
    } else {
        if (!tag) {
            tag = document.createElement('style');
            tag.id = 'callboard-sheet';
            document.head.append(tag);
        }
        tag.textContent = css;
    }
    sheetOn = !!css;
}

function registerCssMacro() {
    // Empty = "the Suite serves the styles": the preset's stylesheet scripts then skip themselves.
    const handler = () => (sheetOn ? '' : 'cb_css_off');
    const c = ctx();
    try {
        if (c.macros?.register) c.macros.register('cb_css', { description: 'CALLBOARD: empty while the Suite serves the panel styles once for the page.', handler });
        else c.registerMacro?.('cb_css', handler);
    } catch (err) {
        console.warn('[CALLBOARD] cb_css macro not registered; messages keep their own styles.', err);
    }
}

// Registered as the module loads, so it is there before the first chat is drawn.
registerCssMacro();

export function initApps(opts) {
    getSettings = opts.getSettings;
    regex = opts.regex;
    document.body.classList.add('cb-apps');
    document.addEventListener('click', onClick);
    document.addEventListener('keydown', onKey);
    document.addEventListener('dblclick', onDoubleClick);
    refreshSheet();
    const { eventSource, event_types: E } = ctx();
    for (const ev of [E.MESSAGE_RECEIVED, E.CHAT_CHANGED]) {
        if (ev) eventSource.on(ev, clearTaps);
    }
    for (const ev of [E.OAI_PRESET_CHANGED_AFTER, E.PRESET_CHANGED, E.CHAT_CHANGED]) {
        if (ev) eventSource.on(ev, () => setTimeout(refreshSheet, 0));
    }
    if (E.GENERATION_ENDED) eventSource.on(E.GENERATION_ENDED, () => setTimeout(onReply, 150));
    syncTaps();
}
