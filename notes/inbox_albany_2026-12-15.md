# Inbox run, December 15, 2026

One submission was waiting: a form row sent December 12, 2026 (ref form-456db71889), a photo spot marked Standing, Curiosities & relics, view from the public way, at 42.65831, -73.77635, with the words "Two stone slabs seem deliberate". `tools/inbox.py` did not print it as signed by the owner's phone, so it was treated as a reader's tip (see Tips for why).

No place was added and no place was changed. The point is in Washington Park, Albany, at its south-west corner, by South Lake Avenue and Madison Avenue, about 76 m west of washington-park-buried-brick-walk. On the leaf-off aerial it is lawn and bare trees beside a curving park path; on the bare-ground LiDAR it is close to where the corner's paths meet. No slab can be made out on either. Read for any mention of slabs there: Wikipedia's article on the Washington Park Historic District, the Washington Park Conservancy's park history, the HMdb page for the park (138130), the Cultural Landscape Foundation's page, and the Troy Irish Genealogy Society's page on the State Street Burying Grounds. None has one. The burying grounds were at the east end of the park, not here, so nothing read supports calling the slabs gravestones; the Taylor house and grounds were where the tennis courts are, close by, but nothing read ties the slabs to them either. Not checked: park plans and reports, old maps, and whether a photograph was sent from the same spot (the pictures job's work).

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Reader's tip: two stone slabs, Washington Park | Albany, NY, 42.65831, -73.77635 (south-west corner of the park, by South Lake Avenue and Madison Avenue) | Sent December 12, 2026: two stone slabs that "seem deliberate", standing, seen from the public way. City park land; not visible on the aerial or the LiDAR | What they are: a photograph with their size and any cut marks, or a park plan or history that shows a step, seat, gate or base there. Then an odd find with `tip='2026-12-12'` |

## Tips
- A signature is not read when words follow it. This row's text has the app's mark first and the sender's words after it, and `sigrule.py` looks for the mark only at the very end of the text (`TAG` ends in `$`). `inbox.py` then prints the raw mark inside "says" and gives no line about it, neither signed nor "did not hold". For the maintainer to look at: the tool was not changed in this run, and the row was not taken as signed.
