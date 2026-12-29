#!/usr/bin/env python3
"""Start a batch: write its data file, named, timed and with one commented example entry.

    python3 tools/new_batch.py <state> "<County>"      a new tools/data_<county>_<state>_<four letters>.py, printed whole
    python3 tools/new_batch.py --now <data file>       set the batch time to this minute (UTC) just before publishing
    python3 tools/new_batch.py --fields                what else an entry may say (architect, stone, brick colour ...)

<state> is its key (ms) or its name ("Mississippi"). Do not open an old data file to learn the format: runs did, at 12,000
characters and more a time, and carried it on every later step (measured on county research runs, December 28, 2026). The example
in the new file names every part of an entry in order. Write your places under it in the same shape, then delete the example:
check.py reminds you while it is still there. The four letters are the workspace's own (tools/steady.py), the same as on its
built_, facts_ and skip_ files. Test: tools/new_batch_test.py, which un-comments the example and holds it to what check.py takes."""
import os, sys, re, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
MARK = '# ---- EXAMPLE (new_batch.py)'        # check.py looks for this line in a new list


def state(word):
    from states import STATES
    w = str(word or '').strip().lower()
    return next((s for s in STATES if s['k'] == w or s['name'].lower() == w), None)


def utc_now():
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M')


def text(s, county, key, when):
    """the new file's text: s a state of tools/states.py, county its bare name, key the batch key"""
    regs = [r[0] for r in s['regions']]; reg = regs[0]; hub = s['hubs'][0] if s.get('hubs') else ('', 'Exampletown', 40.0, -90.0)
    town = hub[1]; la, lo = hub[2], hub[3]; slug = 'old-mill-' + re.sub(r'[^a-z0-9]+', '-', town.lower()).strip('-')
    unit = 'Parish' if s['k'] == 'la' else 'County'
    regline = ("reg: this state's region code, %s" % reg) if len(regs) == 1 else ('reg: one of this state\'s region codes: ' + ' '.join(regs) + ' (tools/start.py marks the ones used near your ground)')
    today = datetime.datetime.now(datetime.timezone.utc); day = '%s %d, %d' % (today.strftime('%B'), today.day, today.year)
    return f"""# {day}: {county} {unit}, {s['name']}. WRITE HERE, in a few lines: how the places were found, which sources were read (every
# fact comes from a source opened in this session), how the pins were set, and what was not checked.
from data_b import N
from data_ma import W          # W('Article title') makes a Wikipedia link; give it the title as it is written
def L(t,u): return [t,u]       # L('Whose page: what it is','https://...') makes any other link
BATCH={{'key':'{key}','label':'{s['name']}: {county} {unit}','added':'{when}'}}      # added is UTC, from the clock. Before publishing:  python3 tools/new_batch.py --now data_{key}
PLACES=[
{MARK}: one entry with every part named. Write yours below in the same shape, then DELETE the example, down to "END OF EXAMPLE".
# N('{slug}',      # id: small letters and hyphens, the name and then the town; never renamed once published
#   'Old Mill','{town}','{reg}',      # name, town, reg. {regline}
#   'mill','ruins',      # cat: the kind, by what it was built as (the table in GUIDE.md section 4). st, what is left: standing | ruins | traces | marker | gone | water
#   {la:.5f},{lo:.5f},'exact',      # lat, lon, prec: exact (on the structure) | site (inside its footprint) | area (the vicinity only). Look at every pin with tools/pincheck.py
#   'open','walk',      # acc, how you get to see it: public | open (give hours=) | view (from the public way) | ask | permit | boat. eff: drive | walk | hike | boat
#   '','1840s\u20131931',      # tags: a series tag, nearly always ''. years: begin with when it was built; '' when no source says
#   'Two to four plain sentences: what it was and what happened to it. Give both versions where sources disagree.',      # story
#   'What a visitor can see today, what original fabric survives, and whether the public can go in ("interior not checked" when no source says).',      # look
#   'One line on why it is worth the trip; it may be empty.',      # hook
#   'Who owns or manages it, where to park, the trail, fees and rules, and whose page the hours came from. Never how to get past a barrier.',      # accn
#   [W('Old Mill ({town})'),L('The county historical society: the mill','https://example.org/mill')],      # links: the place's own Wikipedia article first, then the pages you read
#   stars=2,      # 1 to 5, how exciting it is to find. Most places are a 2 or a 3; between two take the lower; a 5 also says starsw='why, in a few words'
#   brick='?',      # red brick: 'yes' | 'some' | 'no' | '?' not checked. From a source or a picture you opened, never from the kind of building
#   th=[{la + 0.0008:.5f},{lo + 0.0006:.5f}],thn='The gravel lot by the bridge',      # th, thn: where to park and its name, when the pin is not it (tools/parking.py)
#   hours='Sat and Sun 1 to 4, May to October',      # only with acc='open': from the page of whoever runs it; hours='?' when no page read gives any
#   conf='mixed'),      # leave conf out when the entry is sourced. 'mixed': a detail unconfirmed or disputed. 'lead': unverified
## A source may also give: arch= builder= archw=, stone= stonew=, bcol=, name2=, was=, apart= ...  (python3 tools/new_batch.py --fields)
# ---- END OF EXAMPLE
]
PIN_NOTES={{
# '{slug}':'How this pin was set and what the aerial showed: the address point, moved 20 m onto the roof with tools/pix.py.',      # an example: delete it
}}
"""


def fields():
    """the notes under def N in data_b.py: what else an entry may say"""
    out = []; on = False
    for l in open(os.path.join(HERE, 'data_b.py'), encoding='utf-8'):
        if l.startswith('def N('): on = True; continue
        if on:
            if l.strip().startswith('#'): out.append(l.strip()[1:].strip())
            else: break
    return out


def main(a):
    root = os.path.dirname(HERE)
    if '--root' in a: i = a.index('--root'); root = a[i + 1]; a = a[:i] + a[i + 2:]
    if a and a[0] == '--fields':
        print('What else an entry may say, each only when a source you read says it (GUIDE.md section 4 has the whole table):')
        print('\n'.join('  ' + l[:400] for l in fields())); return 0
    if a and a[0] == '--now':
        if len(a) < 2: print('Usage: python3 tools/new_batch.py --now <data file, for example data_greene_ms_abcd>'); return 2
        f = os.path.join(root, 'tools', os.path.basename(a[1]) + ('' if a[1].endswith('.py') else '.py'))
        if not os.path.exists(f): print('No such file: ' + f); return 2
        s = open(f, encoding='utf-8').read(); when = utc_now()
        s2, k = re.subn(r"('added'\s*:\s*')[^']*(')", lambda m: m.group(1) + when + m.group(2), s, count=1)
        if not k: print('No batch time found in %s (BATCH={..., \'added\':\'YYYY-MM-DD HH:MM\'}).' % os.path.basename(f)); return 2
        open(f, 'w', encoding='utf-8').write(s2); print('%s: the batch time is now %s (UTC).' % (os.path.basename(f), when)); return 0
    if len(a) < 2 or a[0].startswith('-'):
        print('Usage: python3 tools/new_batch.py <state> "<County>"      (the state\'s key or name: ms, "Mississippi")\n       python3 tools/new_batch.py --now <data file>   |   python3 tools/new_batch.py --fields'); return 2
    s = state(a[0])
    if not s: print('No state or province "%s" (tools/states.py). Give its key (ms, ny, on) or its name in full ("Mississippi").' % a[0]); return 2
    county = re.sub(r'\s+(County|Parish)$', '', ' '.join(a[1:]).strip(), flags=re.I)
    slug = re.sub(r'[^a-z0-9]+', '', county.lower())
    if not slug: print('Give the county\'s name: python3 tools/new_batch.py %s "<County>"' % s['k']); return 2
    import glob, steady
    had = glob.glob(os.path.join(root, 'tools', 'data_%s_%s_*.py' % (slug, s['k'])))
    if had: print('%s is already there: write your places in it, or give this batch another name.' % os.path.relpath(had[0], root)); return 2
    key = '%s_%s_%s' % (slug, s['k'], steady.key(os.path.join(root, 'tools', '.batch_key')))
    path = os.path.join(root, 'tools', 'data_%s.py' % key); t = text(s, county, key, utc_now())
    os.makedirs(os.path.dirname(path), exist_ok=True); open(path, 'w', encoding='utf-8').write(t)
    print('Wrote tools/data_%s.py (batch key %s). It is printed here whole: there is no need to open it or any other data file to see the format.\n' % (key, key))
    print(t); return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
