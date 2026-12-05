#!/usr/bin/env python3
"""The 🦊 Demihuman overlay, added after Omegaverse in the Setting section
(Lab v0.14; Full and Lite v1.7.1).

    python3 dev/lab/demihuman.py <source.json> <output.json> [old Read Me version line] [new one]
"""
import copy, json, sys
from pathlib import Path

IDENT = 'cb_wing_demi'
NAME = '🦊 Demihuman (+ overlay, stacks on any wing)'
CONTENT = '''<overlay id="demihuman">
Demihuman overlay—stacks on whatever setting wing is lit, and on Omegaverse. Demihumans live in this world: people with animal traits in a human shape, most often ears and a tail (fox, wolf, cat, rabbit, deer, dragon-blooded…), fuller blends (harpy, lamia, centaur, merfolk) where the card or lore says so. The card and lorebook decide who is what; otherwise pick kinds that suit the story and keep them fixed.
They are people first. Kind shapes a person; it never replaces them. A wolf can be shy, a rabbit ruthless.
THE BODY TALKS: ears swivel, flatten, go pink at the tips; tails lash, curl, puff, tuck, or wrap a wrist without permission; fur rises, pupils slit, a purr or growl slips out mid-sentence. Tells the character can't fully hide. Use them where they matter, not every line.
Senses and instincts by kind (hearing, scent, night sight; prey startle, predators track movement) fight with manners. Daily life fits the body: clothes cut for tails, hats with ear slits, chairs that don't fit, grooming, shedding, foods that are poison to their kind.
Slot them into the wing's period, law and class: a Regency governess hiding her ears under a cap; modern anti-discrimination law and internet discourse; fantasy clans and old treaties; sci-fi gene-mod patents. Prejudice, fetishization, fascination and solidarity are all story.
{{user}}'s character is demihuman only if her persona says so, or she does. Everyone in a romantic or sexual scene is an adult in body and mind, whatever the kind. Never pets in fact; if the world treats them so, the story knows it is a wrong.
</overlay>'''


def add(src, dst, old_ver, new_ver):
    d = json.loads(Path(src).read_text(encoding='utf-8'))
    P = {p['identifier']: p for p in d['prompts']}
    assert IDENT not in P, 'already added'
    p = copy.deepcopy(P['cb_wing_omega'])
    p.update(identifier=IDENT, name=NAME, content=CONTENT, enabled=False)
    d['prompts'].append(p)
    for po in d['prompt_order']:
        order = po['order']
        i = next((i for i, e in enumerate(order) if e['identifier'] == 'cb_wing_omega'), None)
        if i is not None:
            order.insert(i + 1, {'identifier': IDENT, 'enabled': False})
    rm = P['cb_readme']
    assert old_ver in rm['content']
    rm['content'] = rm['content'].replace(old_ver, new_ver)
    Path(dst).write_text(json.dumps(d, ensure_ascii=False, indent=4), encoding='utf-8')
    print(f'{dst}: {len(d["prompts"])} prompts')


if __name__ == '__main__':
    old, new = (sys.argv[3], sys.argv[4]) if len(sys.argv) > 4 else ('CALLBOARD LAB v0.13', 'CALLBOARD LAB v0.14')
    add(sys.argv[1], sys.argv[2], old, new)
