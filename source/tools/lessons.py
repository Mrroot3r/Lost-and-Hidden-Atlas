#!/usr/bin/env python3
"""What research sessions have learned (GUIDE.md section 16), cut to what a run can carry.

    python3 tools/start.py --lessons [word ...]      (this file does the work; start.py passes the words on)

Section 16 has three kinds of list: "### Every run", a handful every run needs; "### Every state", everything else that holds
anywhere; and one list for each state. tools/start.py printed the last two whole to every run. By December 28, 2026 the every-state
list was 113 lessons and 57,000 characters, a session's screen is cut at 30,000, and so the tips, the open pull requests and the
order of work that start.py prints after the lessons were never seen; every later step of the run also carried the text again.

Now the briefing (brief) prints
  - the state's own list, whole while it is short (under CAP characters); a long one (New York's is 22,000) whole only for the
    lessons that name the ground asked for, and the opening words of the rest;
  - the "Every run" list, whole;
  - for "Every state" a count, the tools the lessons name most, and the command that prints the ones a run needs.
Nothing is deleted from the guide: `--lessons` with no word prints every one, `--lessons page.py HMdb` the ones that name a word,
`--lessons "New York"` a state's own list whole. The tidy job adds to "Every state" and the states' lists as before; a lesson is
moved to "Every run" only by the maintainer, and that list stays a handful (tools/lessons_test.py holds it under ten).
Test: tools/lessons_test.py."""
import re, os, sys

CAP = 8000        # a state's own list is printed whole while it is under this many characters
HEAD = 150        # the opening words kept of a lesson that is not printed whole


def read(g):
    """{'run': [...], 'every': [...], 'states': {name: [...]}}: the lines of each list, as written (each begins "- ")."""
    out = {'run': [], 'every': [], 'states': {}}
    m = re.search(r'^## 16\.[^\n]*\n(.*?)(?=^## \d|\Z)', g or '', re.M | re.S)
    if not m: return out
    for h, body in re.findall(r'^### ([^\n]+?)[ \t]*\n(.*?)(?=^### |\Z)', m.group(1), re.M | re.S):
        lines = [l.strip() for l in body.split('\n') if l.strip().startswith('- ')]
        if h == 'Every run': out['run'] = lines
        elif h == 'Every state': out['every'] = lines
        else: out['states'][h] = lines
    return out


def names(lesson, words):
    """does the lesson hold any of the words (whatever their case)?"""
    t = lesson.lower()
    return any(w and w.lower() in t for w in words)


def tools_named(lessons, top=12):
    """[(tool, how many lessons name it)], most named first: so a run knows what it can ask for"""
    c = {}
    for l in lessons:
        for t in set(re.findall(r'\b([a-z_]+\.(?:py|sh))\b', l)): c[t] = c.get(t, 0) + 1
    return sorted(c.items(), key=lambda x: (-x[1], x[0]))[:top]


def _head(l):
    return l if len(l) <= HEAD + 20 else l[:HEAD].rstrip() + ' \u2026'


def brief(g, sname, ground):
    """the lines tools/start.py prints of section 16 for a run in state `sname` whose ground is named by `ground` (town, county)"""
    r = read(g); out = []
    here = r['states'].get(sname, []) if sname else []
    ground = [w for w in (re.sub(r'\s+(County|Parish|Borough)$', '', str(x or '').strip()) for x in ground) if len(w) >= 4 and w.lower() != (sname or '').lower()]      # the state's own name is no ground word: every lesson of New York names it
    if here:
        if sum(len(l) for l in here) <= CAP:
            out.append(f'== What earlier sessions learned in {sname} (GUIDE.md section 16): {len(here)}')
            out += ['  ' + l for l in here]
        else:
            whole = [l for l in here if names(l, ground)]
            out.append(f'== What earlier sessions learned in {sname} (GUIDE.md section 16): {len(here)}. Printed whole: the {len(whole)} that name this ground. '
                       f'Of the rest, the opening words; the whole of them: tools/start.py --lessons "{sname}"')
            out += ['  ' + (l if l in whole else _head(l)) for l in here]
    if r['run']:
        out.append(f'== What every run needs (GUIDE.md section 16, "Every run"): {len(r["run"])}')
        out += ['  ' + l for l in r['run']]
    if r['every']:
        tn = tools_named(r['every'])
        out.append(f'== {len(r["every"])} more lessons hold in every state and are NOT printed here ({sum(len(l) for l in r["every"]):,} characters: printed whole they pushed '
                   'the tips, the open pull requests and the order of work off the end of the screen).')
        out.append('  When a tool or a site gives trouble, print the lessons that name it:  python3 tools/start.py --lessons <word> [word ...]')
        out.append('  (a tool, a site, a kind of source: page.py, HMdb, Canada, parking, hours). All of them: --lessons with no word, sent to a file.')
        if tn: out.append('  They name most often: ' + ', '.join('%s (%d)' % x for x in tn) + '.')
    return out


def asked(g, words):
    """the lines for `--lessons [word ...]`: no word, every lesson that holds in every state; words, the lessons that name any of them
    (in any list); a state's name, that state's own list whole as well"""
    r = read(g); out = []
    if not words:
        allof = r['run'] + r['every']
        out.append(f'== Every lesson that holds in every state (GUIDE.md section 16): {len(allof)}, {sum(len(l) for l in allof):,} characters. '
                   'That is more than a screen holds: send it to a file (> research/lessons.txt) and grep it, or give words.')
        return out + ['  ' + l for l in allof]
    for st in r['states']:
        if any(w.lower() == st.lower() for w in words):
            out.append(f'== What earlier sessions learned in {st} (GUIDE.md section 16), whole: {len(r["states"][st])}')
            out += ['  ' + l for l in r['states'][st]]
    hits = [l for l in r['run'] + r['every'] if names(l, words)]
    other = [(st, l) for st in r['states'] if not any(w.lower() == st.lower() for w in words) for l in r['states'][st] if names(l, words)]
    if hits:
        out.append('== Lessons that hold in every state and name %s: %d' % (' or '.join(words), len(hits)))
        out += ['  ' + l for l in hits]
    if other:
        out.append('== Lessons from single states that name %s: %d' % (' or '.join(words), len(other)))
        out += ['  [%s] %s' % (st, l[2:]) for st, l in other]
    if not out:
        tn = tools_named(r['run'] + r['every'], 20)
        out.append('No lesson names %s. The tools the lessons name: %s. Other words that find some: a site (HMdb, nps.gov, Commons), a country (Canada), a state.' % (' or '.join(words), ', '.join(t for t, _ in tn)))
    return out


def guide(repo=None):
    """GUIDE.md's text, from the clone start.py reads (the .repo file setup.sh writes, $REPO, the usual place)"""
    W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for c in ([open(os.path.join(W, '.repo')).read().strip()] if os.path.exists(os.path.join(W, '.repo')) else []) + [repo or '', os.environ.get('REPO', ''), '/home/claude/lost-and-hidden-atlas', os.path.join(W, '..', 'lost-and-hidden-atlas')]:
        if c and os.path.exists(os.path.join(c, 'GUIDE.md')): return open(os.path.join(c, 'GUIDE.md'), encoding='utf-8').read()
    return None


if __name__ == '__main__':
    g = guide()
    if g is None: sys.exit('GUIDE.md not found from here (set REPO=<clone>).')
    print('\n'.join(asked(g, sys.argv[1:])))
