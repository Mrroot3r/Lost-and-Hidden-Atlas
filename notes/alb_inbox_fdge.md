# alb_inbox_fdge: Albany: a house the owner photographed
state: New York
region: alb
date: 2026-12-07
places: 1
file: data_alb_inbox_fdge.py

## What this batch is
One place in Albany, New York: the Benjamin Walworth Arnold House at 465 State Street (National Register 82003342), with one photograph. It came in two ways from the owner's phone on December 7, 2026: a spot sent through the form (`tools/inbox.py`: "SIGNED by the owner's phone", ref form-b5b2f37c9a, now in `source/inbox/done.txt`) and five photographs sent with "Add your photo" for the same pin (`tools/photo_inbox.py`: each "SIGNED by the owner's phone", each file's hash matching its row). These are the first photographs to come through the receiver from a phone. One of them shows the address cut in the marble base, which is how the building was identified; the pin is on OpenStreetMap's building at that corner, about 20 m from the sender's point, and was looked at on the New York leaf-off aerial. History is from the Park Service's record (`tools/form.py`: name, address, architect, style, years, listing date) and Wikipedia's article (`tools/page.py`). Brick, the ironwork, the bowed front and the pegs under the cornice are from the photographs; Wikipedia's description names "modillion blocks and guttae".

The photograph on the place is the whole front, cut down at the right-hand side and the top so that a passer-by on a bicycle and most of the sky are not in it (the saved copy was cropped from the sent file after `photo_inbox.py take`, and its row's width and height changed to match). The other four are close views of the same house (two of a balcony railing, two of the cornice and a window head): a place shows one photograph, so they wait at the receiver, not yet recorded as taken or skipped.

Not checked: who uses the house today (Wikipedia says the New York State Catholic Conference; the Conference's own contact page, read with the web fetch tool, gives another Albany address, so the entry says it was not checked); the carriage house at 307 Washington Avenue (not seen, no pin of its own); the Register nomination itself (the Park Service has only a placeholder, New York's older forms are in CRIS); build dates closer than the record's "1902, 1904" (Wikipedia says commissioned in 1904; both are in the text, and nothing was recorded with `built.py`).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Benjamin Walworth Arnold Carriage House | 307 Washington Avenue, Albany, NY | Same Register listing (82003342), by Stanford White; Wikipedia: two-storey brick on a marble foundation with a Doric cornice and balustrade, an auto repair shop after 1945, offices since 1977 | A look at it and a pin; whether it should be its own entry or a line on the house |

## Tips
- `gaps.py ny "Albany"` gives this listing a point 40 km west of Albany (42.66275, -74.25649): the longitude is wrong in the list, so its "nearest Atlas place" is no guide.
- `photo_inbox.py take` cannot cut a picture down. A crop was made by hand on the saved copy; a `--crop` on `take` (or on `ownphoto.py`) would keep that inside the tool.
- nyscatholic.org/contact is drawn by script: `page.py` gets 206 characters, the web fetch tool reads it.
