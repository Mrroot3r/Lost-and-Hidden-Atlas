# leads_scfh: Leads settled: the Shrine Auditorium, Port Burwell lighthouse, Moira's Union Church, a Shays' Rebellion memorial and Dutch Harbor
state: Alaska, California, Massachusetts, New York, Ontario
region: ak, berk, ca, nny, on
date: 2026-12-05
places: 5
file: data_leads_scfh.py

## What this batch is
A scheduled leads run: `leadq.py next 12` gave twelve leads and eleven were settled (tools/lead_scfh.py): 5 added, 0 onmap, 4 gone, 0 dropped, 2 nosource, 0 later. One lead was left in the queue unrecorded (the Kansas City group, below). No page failed in a way that blocked a lead; bhamwiki.com and prcno.org answered 403 to page.py (the web fetch tool read bhamwiki; Synagogues of the South and Wikipedia stood in for prcno), journals.ku.edu answered 500, and the Ontario Heritage Trust plaque page answered 404.

Added: the Shrine Auditorium, Los Angeles (Wikipedia raw text and the National Register form 87000577; view only, events only inside); the Port Burwell lighthouse, Ontario (Canadian Register of Historic Places, Wikipedia, and the Municipality of Bayham's page, which says the lighthouse is closed to visitors for structural concerns, so it is view, with the museum's season hours in the access note); the Union Church at Moira, New York (only the 1932 state marker's text and HMdb's November 2014 photographs, which show the red brick church standing: conf='mixed', who uses it now and the interior not checked); the Last Battle of Shays' Rebellion memorial, Sheffield, Massachusetts (HMdb 37487 and Wikipedia; HMdb says Great Barrington, Wikipedia Sheffield, and the entry says both); and Dutch Harbor Naval Operating Base and Fort Mears, Unalaska, pinned on the restored aerology building that is now the Aleutian WWII visitor center (Wikipedia, the Register record and photo captions 85002733, the Park Service's visitor-center, hours, fees and driving-guide pages, the City of Unalaska). Pins: address lookups for Los Angeles and Port Burwell, HMdb positions for Moira and the Shays stone, OpenStreetMap's outline of the aerology building at Unalaska; all five looked at on the aerial. Not checked: the Dutch Harbor visitor center's actual opening times (the Park Service says only that they vary and that it opens when the ferry is in port), the brick of the aerology building and of the Shays stone's setting, and whether the Moira church still stands today (the photographs are from 2014). No build dates were recorded: no source read gave a start date for any of the five.

Gone: Shawnee Springs, Kentucky (fire, August 1982, Wikipedia's Register list); the Southern Club, Birmingham (demolished 1967, Bhamwiki); Cedar Rapids Union Station (demolished 1961, Wikipedia); Temple Sinai of 1872, New Orleans (demolished 1977). Nosource: the Davenport "old German School" (the Freie Deutsche Schule of 1852 is named in Wikipedia's West Third Street district article with no building or address; nothing says which building the video meant) and the Sacramento free library before 1918 (Wikipedia gives the 1872 I Street building and a later main library at 716 I Street but nothing on whether either stands).

Where I hesitated: the Moira church rests on a marker and photographs only, which is thin, but the marker is the state's and the photographs plainly show the building; the Dutch Harbor entry is a whole district written from one pin, and much of what the Register form describes dates from 1983 photographs.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Goodenow Textiles, Aines Farm Dairy, Hiland Telephone Exchange, Kuehne-Schmidt buildings | Kansas City, MO | Missouri's copies of the forms read for Goodenow (3710 Main, 1929, reinforced concrete with brick veneer, vacant in 2003), Kuehne-Schmidt (3737-43 Main, 1909 square-brick-column apartments) and Aines (3110-30 Gillham, 1946); Hiland's state copy not found by name. The Barclay Building of the same lead is already on the map (barclay-building-broadway-kc) | Whether each stands and what it is now; whether any is worth a place of its own (the Aines dairy of 1946 may fall under the modernist rule). Left in the queue, not recorded |

## Tips
- `facts.py set` refuses the whole command when any one "how it is known" is too short ("Wikipedia" alone): give the source and what it says for every key.
- HMdb's own photographs (`https://www.hmdb.org/Photos2/<n>/Photo<id>.jpg`, the numbers are in the cached page's img tags) download with a plain browser user agent, and settled the Moira church's brick when no Commons picture showed the building.
