# leads_wrdk: Leads: Cloudcroft, Brooklyn, Madison, Denver
state: Colorado, New Mexico, New York, Wisconsin
region: co, nm, nyc, wi
date: 2026-12-08
places: 4
file: data_leads_wrdk.py

## What this batch is
A scheduled leads run: sixteen leads from `leadq.py next 16`, all sixteen settled. Added 4: Bridge A 249 at Cloudcroft (the National Register form via `form.py`, the Forest Service's Trestle Recreation Area page), the Troop C (Bedford-Union) Armory in Brooklyn (Wikipedia, Brownstoner, Asphalt Green's page), St. James Catholic Church in Madison (Historic Madison, the parish school's two history pages) and Mary Reed Hall at the University of Denver (Wikipedia). On the map already, 1 (the Gordon Park stone bridge is the Schweinfurth railroad bridge of 1898 at Gordon Park, per the Cleveland State "Bridges of Metropolitan Cleveland" book, and is one of the four in `rockefeller-park-bridges-cleveland`). Gone 4 (Strand Theatre, Southbridge; Pike's Opera House, Cincinnati; Herpolsheimer store, Lincoln; the 1910 tuberculosis tent camp at Mountain Brook, marker only). Dropped 1 (Fox Hall, Westmore: private house on a private road, no public view found). Nosource 6 (Pokegama Sanatorium; Whiteside Church, Cambridge NY; Fort Townshend remains in The Rooms; the 1800 stone bridge at East Durham; First Congregational Church, Tacoma; Delaware School, Evansville). Later 0; not reached 0.
Not checked: none of the four was seen on the ground. Mass times for St. James (the Good Shepherd parish site on ecatholic.com answered 403), so `hours='?'`. Whether visitors may go into Mary Reed Hall. What is left inside the armory. The Bridge A 249 pin is the form's own coordinate under trees; its parking point is the Trestle Recreation Area lot as OpenStreetMap maps it. Brick for St. James left `?`: the Commons photograph shows dark brick that a thumbnail cannot call red or brown. Mary Reed Hall's build (cornerstone February 12, 1932, first used January 1933) earns the Seems impossible mark; both dates are from Wikipedia and were read twice. The armory's dates differ (Wikipedia 1903, opened 1908; Brownstoner 1903–1907), so `conf='mixed'`. St. James's architect is named only on a GPSmyCity tour page (Ferdinand Kronenberg, "by 1923"); that page was not counted as a source and no architect is recorded.

Where I hesitated: Pokegama (a real building, but for sale, no address and no public view: nosource rather than dropped); First Congregational, Tacoma (the 1907 church near Wright Park was sold to Mars Hill Church; nothing read gave its address or present use); Delaware School (a USI library record says part was demolished and the school still in use in 2016, but nothing gives the date of what stands); Whiteside Church (the aerial shows a building by the marker that may be the church or a house).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Former First Congregational Church | Tacoma, WA, near Wright Park | FOX 13: the congregation worshipped there from 1907 and sold the 40,000 sq ft building to Mars Hill Church | Address, architect, a description and its present use |

## Tips
- The workspace in this container had been used by an earlier session: `tools/.lead_key` still held that session's letters (`scfh`), so `leadq.py done` appended this run's outcomes to an already-merged `lead_scfh.py` and the data file name clashed. Check `cat tools/.lead_key` (and `.factskey`, `.picskey`, `tools/.built_key`) against `ls source/tools | grep _<letters>` before the first `done`; `setup.sh` might clear these key files.
- `photo_find.py look` on three places took about five minutes without a Commons login; run it in the background.
