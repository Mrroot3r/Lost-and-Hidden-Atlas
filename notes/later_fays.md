# later: a three-place test from a project thread (December 26, 2026)

Job 13 run once by hand, to see whether a thread in the project can reach the owner's Chrome. It can:
the thread was linked to the PC and Claude in Chrome answered. A tab of its own, closed at the end; read
only; no robot check, sign-in or paywall was met. Whether an approval box showed on the PC is not known
from the session's side, and a run started by a timer was not tried.

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| feltons-mill-covered-bridge-breezewood | en.wikipedia.org/wiki/Feltons_Mill_Covered_Bridge | yes | built none: "constructed in 1892" only |
| | coveredbridges.net/pennsylvania-bridges/feltons | yes | builder W. S. Mullins |
| | bedford.pagenweb.org/bedford_cvrbrdg.htm | yes | "built in 1892" only |
| | uncoveringpa.com/?p=42602 | yes | says built in 1882, against 1892 elsewhere |
| | npgallery.nps.gov .../64000704_text (county bridge nomination, PDF) | yes, as page pictures; its text read with page.py | does not name the bridge |
| warners-ranch-warner-springs | en.wikipedia.org/wiki/Warner's_Ranch | yes | built none: 1857 adobe, no dated start or finish |
| | sohosandiego.org/main/hourswcrh.htm, and its History page | yes | no date |
| bryan-county-courthouse-durant | en.wikipedia.org/wiki/Bryan_County_Courthouse_(Oklahoma) | yes | built none: "built in 1917" only |

## Tips for the next run
- All three were waiting on a Wikipedia 429. `tools/wiki_raw.py` read the Felton's Mill article from the
  shell the same morning, so those may not need a browser. About 187 of about 706 places waiting for a date
  name a Wikipedia 429 as the failure.
- Chrome shows a PDF but `get_page_text` gets no text from it: try `tools/page.py` on the same address first.
- `archs.py next --tried` handed out nothing: the pile is all dates today.

## Lead for a date
- Warner's Ranch: the SOHO history page links Kathleen Flanigan, "The Ranch House at Warner's", Journal of
  San Diego History, Fall 1996 (PDF). Not opened: it is a hop past the pages the job allows.
