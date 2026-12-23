# oldviews-vmfv: old views for towns (job 12)

14 towns looked at: 4 got a view (0 of them a drawing), 10 recorded none.

- Butte historic district: Granite Street looking east, 1900 (Harry C. Freeman).
- Georgetown, Washington, D.C.: the town across the Potomac from the Virginia bank, November 1865 (William Morris Smith). Hesitated only over how it was recorded: see the first tip.
- Cape May: a street with carriages, about 1868 to 1885, a stereograph card with a crack across it. The card says "Street scene" and does not name the street. Chosen over Congress Hall behind its lawn, which is one hotel.
- Brick Store, Bath, New Hampshire: the village and its bridge from above the railroad, about 1869 to 1890, a stereograph card. The village is small and far off, but it is the whole village.
- None, nothing on Commons under the name: Buffalo Gap SD, New Echota, Hamilton NV, Gainesville AL.
- None, candidates showed something else: Adirondac (one 1888 view of the valley from Tahawus, a field), Kinishba (Camp Apache), Caughnawaga (a map and a church in Fonda), Green Springs (a woman named Louisa), Little Falls MN (pension papers, fire insurance maps).
- None, and the one real hesitation: Greenwood Avenue, Tulsa. Commons has several photographs of the district on the day it was burned, June 1, 1921, and of its ruins. They show the right place, but the rule says not an event, and none shows the street standing. The owner may want one all the same: "Tulsa Aftermath.jpg" is the widest view, with no people posed or hurt in it that could be seen at preview size.

## Commons login
A login is set in the project's environment and it works. With the tools as they are on main the first try failed (Wikimedia answered "too many requests" to the login's own first question, and the tool went on without it: one town took over three minutes and the second was refused). With the two tool files from pull request 2682, which make the login wait and ask again, it signed in every time, and 13 towns took 56 questions and under two and a half minutes of asking. Those files were used in the workspace only and are not in this pull request.

## Tips
- The tool does not know "D.C." as a way of writing District of Columbia, so it refuses every file that says "Washington, D.C." The Georgetown row was recorded with the tool's own `set`, run with that one abbreviation added in memory. A one-line addition to `OLDABBR` in `oldview.py` would settle it for the other Washington places.
- A district with a one-word name inside a city is never asked for by its own name (Georgetown was asked for only as "Washington"): `own_name()` wants two words.
- The questions spell the state out, and the stereograph cards do not. Asking for "Bath, N.H" and for "Cape May" with "Robert N. Dennis" found both of those views, which the tool's own questions had missed. Three of this batch's four views came from asking again this way.
- Twelve candidates end the search, so a town whose name is on a pile of papers never gets to its photographs: Little Falls filled up with pension claims.
- Old towns under another name (Adirondac, which is filed as Tahawus) need asking under that name.
