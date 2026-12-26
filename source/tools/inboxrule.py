"""The word the inbox job gets before it sets up: go, or stop in one line.

The owner, December 5, 2026: the submissions task runs once a day and works "once there's 5 ... or after a certain amount
of time". FLOOR waiting are worth a run; so is anything that has waited DAYS days, so that one lone tip is not left for a
month. `python3 source/tools/inbox.py --check` prints the line from a bare clone, before setup.sh and before the guide is
read: on STOP the session writes that line as its whole report and ends. Test: tools/inboxrule_test.py."""
import datetime, re
FLOOR = 5      # this many waiting make a run worth its setup
DAYS = 3       # or the oldest has waited this long
END = ' Do not set up, read further, build or open a pull request: write this one line as your whole report and end the session.'


def day(text):
    """the day a submission was sent: GitHub gives 2026-11-28, the form's sheet 11/28/2026. None when it cannot be read."""
    t = str(text or '').strip()
    m = re.match(r'^(\d{4})-(\d{1,2})-(\d{1,2})', t) or None
    try:
        if m: return datetime.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        m = re.match(r'^(\d{1,2})/(\d{1,2})/(\d{4})', t)
        if m: return datetime.date(int(m.group(3)), int(m.group(1)), int(m.group(2)))
    except ValueError: pass
    return None


BUG_PLACE = 'The Atlas app (not a place)'      # what the app writes in the place box of a bug report (shareLinks() in app.js)


def is_bug(place, text):
    """a report of a bug in the app, not about a place ("Report a bug" in the app's Settings, December 25, 2026). It comes in the
    way a problem with a place does, because the form and the issue template know that kind; it is told apart by the place box,
    or by its first words, "App bug:" (after the "Problem:" the form's row may open with)."""
    p = str(place or '').strip().lower(); t = re.sub(r'^problem:\s*', '', str(text or '').strip(), flags=re.I).lower()
    return p.startswith('the atlas app') or t.startswith('app bug:')


def verdict(whens, today, unread=()):
    """(go, the one line to print). whens: the day each waiting submission was sent, as text; unread: the doors that could not be read."""
    n = len(whens); shut = ' (could not be read this time: %s)' % '; '.join(unread) if unread else ''
    ages = [(today - d).days for d in (day(w) for w in whens) if d]
    old = max(ages) if ages else 0
    if n >= FLOOR: return True, 'GO: %d submission(s) wait in the inbox%s.' % (n, shut)
    if n and old >= DAYS: return True, 'GO: %d submission(s) wait in the inbox, the oldest for %d days%s.' % (n, old, shut)
    if not n and unread: return False, 'STOP: the inbox could not be read (%s), so there is nothing to work on.' % '; '.join(unread) + END
    if not n: return False, 'STOP: Nothing waits in the inbox.' + END
    return False, ('STOP: only %d submission(s) wait in the inbox, the oldest for %d day(s); a run needs %d, or one that has waited %d days%s.'
                   % (n, old, FLOOR, DAYS, shut)) + END
