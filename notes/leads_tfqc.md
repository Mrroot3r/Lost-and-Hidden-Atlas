# leads_tfqc: Leads: Trinity Auditorium and Grant's Cabin
state: California, Virginia
region: ca, va
date: 2026-12-10
places: 2
file: data_leads_tfqc.py

## What this batch is
A scheduled leads run that was handed 16 leads from the queue (`leadq.py next 16`). Outcomes: 2 added, 3 already on the map, 1 gone, 3 dropped, 4 nosource, 3 later (a page would not open); none left untouched. Added: the Trinity Auditorium (Embassy Hotel) in Los Angeles, from Wikipedia and the Los Angeles Theatres blog (read with `page.py`; it is updated into 2026 and gives the cornerstone and opening dates, the 2025-26 events and that the hotel floors stay closed), and General Grant's Cabin at City Point, Hopewell, Virginia, from the National Park Service's cabin and City Point walking pages, the HMdb marker text and the PhillyHistory blog. Not checked: the inside of either; whether the Trinity is open on any day (it is marked view-only); the Trinity's brick (left `?`). The Trinity pin was moved off the street onto the domed building on the aerial; the cabin pin is OpenStreetMap's outline and its parking is the Cedar Lane lot the Park Service's walking page describes. The cabin's red brick chimney is from the Commons picture chosen for it. The Trinity's build time is counted from the cornerstone (November 1913) to the opening (September 1914); Wikipedia says construction ran from 1911, which is in the dates note.

Leads where I hesitated: the Main Sewerage Pumping Station (onmap: the same building as main-pumping-station-dc, 125 O Street SE, Didden; the lead's coordinate was 400 m off). Spring Garden, Laurel, Delaware (nosource rather than dropped: a 1782 brick house worth a look, but private and the Register coordinate falls on a school field, so it could not be pinned). Mispillion Lighthouse (dropped: the Lewes building is a rebuilt, enlarged replica that is a private home in a residential square). Bayles Addition (dropped: Ranch and Minimal Traditional subdivision houses).

Pages that failed: parks.ny.gov forms for General Electric Buildings 31 and 32 (404; the Park Service has no record or form yet); elpalacio.org (404) and millpictures.com (409) for Molino de los Duranes; hemlockfair.org (403), the Livingston County Chamber event page (403) and I Love NY (404) for the Hemlock Fairground.

## Leads
None new: the three leads that met a closed page stay in the queue with a 'later' record.

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- `photo_find.py look` on one place ran past two minutes; start it in the background as PROMPTS.md says.
- The USC Dornsife walking-tour page cited by Wikipedia for the Trinity Auditorium now opens on the college's front page; losangelestheatres.blogspot.com reads in full with `page.py` and is the better source for downtown Los Angeles theatres.
