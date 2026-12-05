#!/usr/bin/env python3
"""Fixes the board display regexes (Uterus Tracker, University Board, NOCTURNE) that could
freeze SillyTavern. Each board's regex chained dozens of "anything, including new lines"
fields; on a half-written board (every streaming update) or a board with one label worded
differently, the regex engine tried an exponential number of ways to match before failing.

Three changes, same matches on a well-formed board:
- right after the opening tag, the regex first checks that the closing tag is there, so a
  board that is still streaming in fails at once;
- every field but the last takes exactly the rest of its line, atomically (a lookahead
  captures it and a back-reference consumes it), so the engine can't retry other splits;
- the space after each "Label:" can only be read one way.

    python3 dev/boards/fix_stall.py <preset.json> [more presets…]     (edits in place)
"""
import json, re, sys
from pathlib import Path

FIELD = '[\\s\\S]*?)'
BOARD = re.compile(r'^CB · (?:🌸|🎓|🩸) .* · display$')
SEP = r':\s*\**\s*'                  # "Label:" then spaces and maybe ** before the value
CLEAN_SEP = r':[ \t]*(?:\*+[ \t]*)?'  # the same, with one way to read it
LINE_FIELD = re.compile(re.escape(SEP) + r'\(\?<(\w+)>\[\\s\\S\]\*\?\)')


def fix(find):
    m = re.match(r'^/<([a-z-]+)>', find)
    if not m or '(?=[\\s\\S]*?<\\/' in find:
        return find
    tag = m.group(1)
    head = f'/<{tag}>'
    body = find[len(head):]
    fields = list(LINE_FIELD.finditer(body))
    # Every one-line field but the last becomes atomic: a lookahead captures the separator and the
    # rest of the line, and back-references consume exactly that. JavaScript never backtracks into
    # a lookahead, so there is one way to read each field instead of several.
    for f in reversed(fields[:-1]):
        name = f.group(1)
        atomic = f':(?=(?<{name}_s>[ \\t]*(?:\\*+[ \\t]*)?)(?<{name}>[^\\n]*))\\k<{name}_s>\\k<{name}>'
        body = body[:f.start()] + atomic + body[f.end():]
    last = fields[-1].start() if fields else len(body)
    body = body[:last].replace(SEP, CLEAN_SEP) + body[last:]
    guard = f'(?=[\\s\\S]*?<\\/{tag}>)'
    return head + guard + body


def main(paths):
    for p in paths:
        d = json.loads(Path(p).read_text(encoding='utf-8'))
        n = 0
        for s in d['extensions']['regex_scripts']:
            if BOARD.match(s['scriptName']):
                new = fix(s['findRegex'])
                if new != s['findRegex']:
                    s['findRegex'] = new
                    n += 1
        Path(p).write_text(json.dumps(d, ensure_ascii=False, indent=4), encoding='utf-8')
        print(f'{p}: {n} board regexes fixed')


if __name__ == '__main__':
    main(sys.argv[1:])
