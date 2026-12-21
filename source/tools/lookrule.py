#!/usr/bin/env python3
"""A look that found nothing, and a look that could not be made: the difference, for the dates and architects jobs.

A record with no answer closes a place: it is not handed out again. That is right when the sources were READ and say
nothing ("Looked: ..."). It is wrong when a page simply would not open: the place was then lost for good for a reason
that had nothing to do with it. On December 3, 2026 about fifty build-date records and as many architect records said in
their own words that a page answered 403, was reset or would not load (the owner: "I don't want to skip over places for
no reason").

So a record with no answer is one of two things:
  looked   the sources were read and give nothing: the place rests
  later    a page failed ("Later: ...", or an older "Looked: ..." whose words say so): the place is handed out again,
           after the fresh ones, with what failed, so the next session tries another road. After TRIES failures it rests.
An answer (dates, a name) always wins over either, in whichever file it is; a look that read its sources wins over a
failed one. tools/builtrule.py and tools/archrule.py say what an answer is; tools/builtrule_test.py and tools/arch_test.py
try all of this.
"""
import re, glob, ast
LOOKED = 'Looked: '
LATER = 'Later: '
TRIES = 2      # how many sessions may find a place's page shut before the place is left to rest
# The job that reads through the owner's own browser (PROMPTS.md, job 13) is handed resting places too, but not for ever: a page
# that has failed this many times in all (behind a robot check, or gone) is left alone, or that job, run every hour, would go on
# drawing the same shut pages and its pile could never run dry (December 21, 2026).
LAST = TRIES + 2
_FAILED = re.compile(r"(?<![\d,.])(?:40[1379]|429|50[0234])(?![\d,]|\.\d| (?:[A-Z][a-z]+ )?(?:Street|St\b|Avenue|Ave\b|Road|places|rows))"
                     r"|\b(?:would|did|does)(?: not|n.t) (?:open|load|answer|respond)"
                     r"|\b(?:could|can)(?: not|n.t|not) (?:be )?(?:open|read|reach|fetch|load)"
                     r"|\bconnection (?:was )?(?:reset|refused)|\breset the connection|\btim(?:ed|es|e|ing)[ -]?out\b"
                     r"|\brefus(?:ed|es|ing) (?:the|to|my|our|a|every|all)\b|\bblocked\b|\bunreachable\b|\bnot reachable\b|\bno response\b"
                     r"|\bfail(?:ed|s)? to (?:open|load|fetch|answer)|\bcaptcha\b|\baccess denied\b|\bforbidden\b"
                     r"|\brate[- ]?limit|\btoo many requests\b|\bnot (?:be )?opened\b|\bHTTP (?:error )?[45]\d\d\b", re.I)


def failed(text):
    """do these words say that a page would not open (so the look was never really made)?"""
    return bool(_FAILED.search(str(text or '')))


def kind(how):
    """'later', 'looked', or None for words that begin with neither"""
    how = str(how or '').strip()
    if how.startswith(LATER): return 'later'
    if how.startswith(LOOKED): return 'later' if failed(how) else 'looked'
    return None


def read(pattern, name):
    """[(file, {id: row})] for the record files that match, in file order"""
    out = []
    for f in sorted(glob.glob(pattern)):
        s = open(f, encoding='utf-8').read(); out.append((f, ast.literal_eval(s[s.index(name + '=') + len(name) + 1:])))
    return out


def merge(files_rows, cls):
    """one row for each place, and how many failed tries each has. cls(row) is 2 for an answer, 1 for a look that read its
    sources, 0 for a failed one. The better kind wins whatever the file; between equals the later file, as before."""
    rows, tries, best = {}, {}, {}
    for f, d in sorted(files_rows):
        for k, v in d.items():
            c = cls(v)
            if c == 0: tries[k] = tries.get(k, 0) + 1
            if k not in rows or c >= best[k]: rows[k] = v; best[k] = c
    return rows, tries


def handout(pid, rows, tries, cls):
    """may this place be given to a session? Nobody has looked, or its page failed fewer than TRIES times"""
    return pid not in rows or (cls(rows[pid]) == 0 and tries.get(pid, 0) < TRIES)
