import re, sys, collections

src, dst = sys.argv[1], sys.argv[2]
ALIAS = {'mealy': 'Mealy machine', 'moore': 'Moore machine'}


def split_top(s, ch):
    out, depth, cur = [], 0, ''
    for c in s:
        if c == '{':
            depth += 1
        if c == '}':
            depth -= 1
        if c == ch and depth == 0:
            out.append(cur)
            cur = ''
        else:
            cur += c
    out.append(cur)
    return out


def norm(x):
    p = split_top(x, '@')
    disp = p[-1].strip()
    key = p[0].strip().lower()
    if key in ALIAS:
        disp = ALIAS[key]
        key = disp.lower()
    return key, disp


pages = collections.defaultdict(lambda: collections.defaultdict(set))
shown = collections.defaultdict(list)
see = {}
for line in open(src, encoding='utf8', errors='ignore'):
    m = re.match(r'\\indexentry\{(.*)\}\{(.*?)\}\s*$', line.strip())
    if not m:
        continue
    key, page = m.group(1), m.group(2)
    parts = split_top(key, '|')
    key, enc = parts[0], (parts[1] if len(parts) > 1 else '')
    levels = [norm(x) for x in split_top(key, '!')]
    top = levels[0][0]
    shown[top].append(levels[0][1])
    sub = levels[1][0] if len(levels) > 1 else None
    if sub is not None:
        shown[(top, sub)].append(levels[1][1])
    if enc.startswith('see'):
        see[top] = re.sub(r'^see\{(.*)\}$', r'\1', enc)
        pages[top]
        continue
    num = int(page) if page.isdigit() else 0
    pg = '\\%s{%s}' % (enc, page) if enc and enc not in ('(', ')') else page
    pages[top][sub].add((num, pg))


def display(variants):
    low = [v for v in variants if v[:1].islower()]
    return low[0] if low else variants[0]


def plist(s):
    out, seen = [], set()
    for _, p in sorted(s):
        if p not in seen:
            seen.add(p)
            out.append(p)
    return ', '.join(out)


def sortkey(k):
    return re.sub(r'[^a-z0-9 ]', '', k) or k


lines = ['\\begin{theindex}']
last = None
for top in sorted(pages, key=sortkey):
    letter = sortkey(top)[:1].upper()
    if not letter.isalpha():
        letter = 'Symbols and numbers'
    if letter != last:
        if last is not None:
            lines.append('\\indexspace')
        lines.append('\\item \\textbf{\\large %s}' % letter)
        last = letter
    subs = pages[top]
    main = plist(subs.get(None, set()))
    text = '\\item ' + display(shown[top]) + (', ' + main if main else '')
    if top in see:
        text += ', \\emph{see} ' + see[top]
    lines.append(text)
    for sub in sorted([s for s in subs if s is not None], key=sortkey):
        p = plist(subs[sub])
        lines.append('\\subitem ' + display(shown[(top, sub)]) + (', ' + p if p else ''))
lines.append('\\end{theindex}')
open(dst, 'w', encoding='utf8').write('\n'.join(lines) + '\n')
print('index entries', len(pages))
