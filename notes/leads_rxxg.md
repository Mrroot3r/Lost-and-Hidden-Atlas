# leads_rxxg: Leads: a Milwaukee courthouse, a Davenport monument, a Portland hotel, a Boise bank, a Kingston house, Peekskill
state: Idaho, Iowa, Maine, Massachusetts, New York, Wisconsin
region: ia, id, mes, midh, south, wi
date: 2026-12-08
places: 7
file: data_leads_rxxg.py

## What this batch is
A scheduled leads run (`leadq.py next 16`). Sixteen leads handed out: 6 added (7 places, since the Peekskill lead named both the downtown district and its post office), 2 already on the map (the McQuillan homestead near Baldwin City; St. Mary's in Davenport), 0 gone, 3 dropped, 3 nosource, 2 later, 0 not reached. Sources were read with `wiki_raw.py`, `page.py`, `form.py` and a few web searches; Clio and SAH Archipedia pages through the web fetch tool. Added: Milwaukee County Courthouse (Wikipedia, Wisconsin Historical Society record HI16298, the Register record); the Soldier's Monument in Davenport (Wikipedia, Clio, HMdb, which quotes the inscription); the Lafayette Hotel in Portland, Maine (Wikipedia and one Maine Memory Network caption, which disagree on James Cunningham, so it is `conf='mixed'`); the Boise City National Bank, whose added top floor was built for the Boise Commercial Club the video named (Wikipedia, the Register record, Intermountain Histories); the Bradford House in Kingston (Wikipedia, the full Register form); the Peekskill Downtown Historic District and the Peekskill post office (Wikipedia only). Not checked: any interior, any hours but the Bradford House's (which could not be read: the Jones River Village Historical Society's old domain, jrvhs.org, now carries a betting site), and parking anywhere. Red brick is `?` for the hotel, the district and the post office: no picture of them was opened. The Boise bank's dates (work begun April 1891, the bank moved in March 26, 1892, both from Wikipedia citing the Idaho Statesman) earn the "seems impossible" mark; both dates are this building's.

Pins: all are Wikipedia's points except the Bradford House. Wikipedia's point for it fell in woods; the pin is the address lookup of 50 Landing Road, about 1 km north, beside the Jones River with the railroad just south, as the Register form describes, but the house itself could not be picked out, so it is `prec='area'`. The Commons photograph chosen for it was taken about 1 km from that pin, which may mean Wikipedia's point is right after all: a person on the ground should settle it. The Davenport monument pin marks the site; the monument could not be picked out on the aerial.

Leads that ended otherwise: Circle Cross Ranch (New Mexico) dropped, a private ranch with no source for a public view; the Atchison Rail Museum dropped, a small-gauge ride train beside the Santa Fe depot, which is already on the map; St. Joseph's Hospital in Lancaster dropped, what stands is a 1952 hospital block being made into apartments. Nosource: the Vancouver bundle of four video names (which Merchants Bank is meant cannot be told: there is one at 369 Carrall Street in Gastown, but the other three names point to Mount Pleasant); Lennox, Patrick and Company in Lynn (nothing found by that name); the Hagaman mill dam (one waterfall page only, owner of the lot unknown). Later: St. Luke's in Utica (ldsgenealogy.com's Memorial History of Utica answered 403) and the 1892 Chamber of Commerce in Tacoma (the Tacoma library's Northwest Room page shows a browser check).

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Merchants Bank (Montreal Merchants Bank, Vancouver branch) | 369 Carrall St, Vancouver, BC | Vancouver Heritage Foundation site finder: Beaux-Arts, 1912–1913, Somervell and Putnam, sandstone facade, by Pigeon Park | A second source (Canada's Historic Places id=1518) and a pin |

## Tips
- jrvhs.org, the Jones River Village Historical Society's old address, now serves a betting site: do not take anything from it.
- ldsgenealogy.com answers HTTP 403 to `page.py`, with no archived copy.
- The Tacoma Public Library's Northwest Room pages (northwestroom.tacomalibrary.org) show a "Just a moment" browser check to both `page.py` and the web fetch tool.
