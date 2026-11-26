// 🧭 Choices: makes the buttons drawn by the "CB · Choices — buttons" regex work in SillyTavern.
// Tap a choice to send it, ✏️ to put it in the message box, 🌿 to branch the chat there, and
// 🎬 steer chips to add hidden director's notes to the next reply. Buttons only work on the newest reply.

const STEER_NOTES = {
    slow: 'stay in this moment; let it breathe before anything new happens',
    push: 'skip ahead to the next thing that matters',
    stakes: 'make something real at risk in this reply',
    talk: 'let the characters talk it out; less narration',
    quiet: 'a softer, smaller moment between the characters',
    light: 'find the humor in it',
    dark: 'let it turn heavier and more dangerous',
    xavi: 'add one short OOC aside from Xavi with his honest take on where this is going',
};
const MAX_STEER = 3;
const PROMPT_KEY = 'callboard_steer';
const steer = new Set();

const ctx = () => SillyTavern.getContext();
const byClass = (root, name) => root.querySelector(`.custom-${name}, .${name}`);

function steerText() {
    return [...steer].map((k) => `[Director's note for this reply only: ${STEER_NOTES[k]}]`).join('\n');
}

/** The hidden notes ride along with the next generation as an in-chat system note at depth 0. */
function syncSteerPrompt() {
    const { setExtensionPrompt } = ctx();
    if (typeof setExtensionPrompt === 'function') setExtensionPrompt(PROMPT_KEY, steerText(), 1, 0, false, 0);
}

function clearSteer() {
    steer.clear();
    syncSteerPrompt();
    document.querySelectorAll('#chat [data-cb-act="steer"].cb-on').forEach((el) => el.classList.remove('cb-on'));
}

function setDraft(text) {
    const ta = document.getElementById('send_textarea');
    if (!ta) return null;
    ta.value = text;
    ta.dispatchEvent(new Event('input', { bubbles: true }));
    ta.focus();
    return ta;
}

const choiceText = (el) => {
    const row = el.closest('.custom-cb-ch-row, .cb-ch-row');
    const span = row && byClass(row, 'cb-ch-btn')?.querySelector('span');
    return span?.textContent.trim() || '';
};

async function onClick(event) {
    const el = event.target.closest?.('[data-cb-act]');
    if (!el || !el.closest('#chat')) return;
    const mes = el.closest('.mes');
    event.preventDefault();
    event.stopPropagation();
    if (!mes?.classList.contains('last_mes')) {
        toastr.info('Choices only work on the newest reply.', 'CALLBOARD');
        return;
    }
    const act = el.dataset.cbAct;
    if (act === 'steer') {
        const key = el.dataset.cbSteer;
        if (!STEER_NOTES[key]) return;
        if (steer.has(key)) {
            steer.delete(key);
            el.classList.remove('cb-on');
        } else if (steer.size >= MAX_STEER) {
            toastr.info(`Pick up to ${MAX_STEER}. Tap one again to drop it.`, 'CALLBOARD');
            return;
        } else {
            steer.add(key);
            el.classList.add('cb-on');
        }
        syncSteerPrompt();
        return;
    }
    const text = choiceText(el);
    if (!text) return;
    if (act === 'edit') {
        setDraft(text);
    } else if (act === 'send') {
        if (!setDraft(text)) return;
        document.getElementById('send_but')?.click();
    } else if (act === 'branch') {
        const id = Number(mes.getAttribute('mesid'));
        const { executeSlashCommandsWithOptions } = ctx();
        if (!Number.isInteger(id) || typeof executeSlashCommandsWithOptions !== 'function') return;
        const result = await executeSlashCommandsWithOptions(`/branch-create ${id}`);
        if (result?.pipe) {
            setDraft(text);
            toastr.success('Branched the story here. Your choice is in the message box.', 'CALLBOARD');
        }
    }
}

function onKey(event) {
    if ((event.key === 'Enter' || event.key === ' ') && event.target.closest?.('#chat [data-cb-act]')) onClick(event);
}

export function initChoices() {
    document.addEventListener('click', onClick, true);
    document.addEventListener('keydown', onKey, true);
    const { eventSource, event_types: E } = ctx();
    // The notes belong to one reply: clear them once it arrives, and when the chat changes.
    for (const ev of [E.MESSAGE_RECEIVED, E.CHAT_CHANGED]) {
        if (ev) eventSource.on(ev, clearSteer);
    }
    syncSteerPrompt();
}
