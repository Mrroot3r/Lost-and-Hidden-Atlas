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
# A number such as 403 or 500 is a page's error code only when the words say it as one ("answered 403", "a 500 from the site",
# "403 Forbidden"). Until December 27, 2026 the bare number was enough, and an outcome that told of a hall seating 500, a lot at
# 500 Main or a farm of 403 acres was refused as a page that would not open.
_CODE = r"(?:40[1379]|429|50[0234])"
_NOT_A_COUNT = r"(?![\d,]|\.\d| (?:dollars|feet|foot|acres|seats|people|men|miles|yards|pounds|tons|places|rows|years|members|students|volumes|books|spindles|looms|(?:[A-Z][a-z]+ )?(?:Street|St\b|Avenue|Ave\b|Road)))"
_FAILED = re.compile(r"(?:\b(?:answer(?:ed|s|ing)?|g[ao]ve|gives?|giving|return(?:ed|s|ing)?|got|gets|getting|sent|sends|said|says|status|code|errors?|refus(?:ed|es|ing)|fail(?:ed|s|ing))(?:,| with| back)?(?: an?| the| only| a plain| me| us)? |[:(] ?)" + _CODE + _NOT_A_COUNT +
                     r"|(?<![\d,.$#])" + _CODE + r"(?= (?:errors?|from|twice|again|each time|every time|both times|three times|on (?:every|each|both)|response|status|\())"
                     r"|\b(?:would|did|does)(?: not|n.t) (?:open|load|answer|respond)"
                     r"|\b(?:could|can)(?: not|n.t|not) (?:be )?(?:open|read|reach|fetch|load)"
                     r"|\bconnection (?:was )?(?:reset|refused)|\breset the connection|\btim(?:ed|es|e|ing)[ -]?out\b"
                     r"|\brefus(?:ed|es|ing) (?:the|to|my|our|a|every|all)\b|\bblocked\b|\bunreachable\b|\bnot reachable\b|\bno response\b"
                     r"|\bfail(?:ed|s)? to (?:open|load|fetch|answer)|\bcaptcha\b|\baccess denied\b|\bforbidden\b"
                     r"|\brate[- ]?limit|\btoo many requests\b|\bnot (?:be )?opened\b|\bHTTP (?:error )?[45]\d\d\b", re.I)


# The short way sessions write it: the site's name, the code, and a stop ("Wikipedia 429; the record gave no text", "NPS form 504").
# The word before the number says which it is: a site or a page, or a count, a road or a house ("seats 500.", "Route 403,", "NY 403.").
_SHORT = re.compile(r"([A-Za-z][\w.'-]*)\)? " + _CODE + r"(?=[;,.)]|\s*$)")
_COUNTS = set('about some nearly almost over under around roughly approximately circa c of for at to than from between through by in with and or the a an was were is are seats seated seating holds held housed numbered number no lot cost paid sold weighs weighed room rooms building pier route highway interstate road box suite unit apartment mile milepost elevation population pop capacity id item p pp vol volume'.split())
def failed(text):
    """do these words say that a page would not open (so the look was never really made)?"""
    t=str(text or '')
    if _FAILED.search(t): return True
    return any(m.group(1).lower().rstrip('.') not in _COUNTS and not re.fullmatch(r'[A-Z]{2}',m.group(1)) for m in _SHORT.finditer(t))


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
