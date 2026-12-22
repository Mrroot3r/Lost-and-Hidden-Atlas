# leads_tdkr: Leads settled (Dec 22)
state: Alabama, Arkansas, British Columbia, Massachusetts, Pennsylvania, South Dakota
region: al, ar, bc, bos, paw, sd
date: 2026-12-22
places: 6
file: data_leads_tdkr.py

## What this batch is
A scheduled leads run (December 22, 2026). Handed 16 leads from `leadq.py next 16`; 15 settled or put back: 6 added, 1 on the map already (Seven Oaks School, Kansas City), 1 gone (Westgate Hotel, Kansas City: demolished 1954, KC Yesterday), 0 dropped, 3 nosource (Altenheim, Cincinnati; Lowell General Hospital; Mohawk Rubber factory, Akron), 4 later (Smith School, Sioux City; Rose Dispensary, Terre Haute; Prospect Bluff, Florida; Dunbar Brook sawmill, Monroe MA). Not got to: 1 (Gila County group, Arizona).

Added: Omni William Penn Hotel (Pittsburgh), the Masonic Temple of the Grand Lodge of Massachusetts (Boston), Southside Baptist Church (Birmingham), Greenwood Courthouse (Greenwood, BC), Davidsonville townsite (Arkansas state park), G. L. Stocker Blacksmith Shop (Gettysburg, SD). Sources were read with `wiki_raw.py`, `page.py` and `form.py`; web search found addresses to read. Pins are address matches (four), the Wikipedia coordinate (Davidsonville, Stocker), all looked at on the aerial. Build dates recorded for the Boston temple (cornerstone June 1898, dedicated December 27, 1899) and the William Penn (work begun 1915, opened March 11, 1916).

Not checked: hours for the hotel, the courthouse and the blacksmith shop (`hours='?'`); red brick for the hotel, the temple and the shop (Wikipedia would not answer `photo_find.py` for places with articles, so their pictures were not checked either). Southside Baptist's brick answer is from a 2012 Commons photograph (pale smooth walls, `bcol='maybe'`).

Hesitations:
- Stocker Blacksmith Shop: the Dakota Sunset Museum acquired it in 2000 and gives free tours, but no source read says whether it still stands on Main Street (where the Register and Wikipedia put it) or was moved to the museum grounds; the aerial could not tell it from neighbouring buildings. Entered with `conf='mixed'` and the access note says to ask at the museum. The lead's row said "moved in 1920"; no source read said so, and it was left out.
- Boston Masonic Temple: the video meant "an older one and the present building". The entry is the present building (1898-99); the earlier temples (1830s at Temple Place, and the 1860s building on this corner) are in its story. No architect was found in what was read.
- Davidsonville: the pin is the park's Wikipedia point, which falls on a park building among trees; the field of the townsite was not picked out (`prec='area'`). The source says the 1822 courthouse was apparently built on an earlier Native American mound; the park invites visitors, so the entry stands.
- Smith School, Sioux City: probably the Smith Villa School (SAH Archipedia: 1892-93, quartzite), but SAH gave only its facts box and its mirror reset, so it went back to the queue.
- Rose Dispensary: a search lists a photograph record titled "Rose Dispensary demolition", but the record page answered HTTP 429; put back rather than closed on a title alone.

Pages that failed: digital.library.in.gov (429), pendergastkc.org (403), archipediavm.upress.virginia.edu (reset), bhamwiki.com (403), fs.usda.gov Prospect Bluff pages (403), mass.gov Monroe State Forest hikes PDF (403), freepages.rootsweb.com (403), arkansas.com Davidsonville article (404).

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Muse of Missouri statue | 9th, Main and Delaware, Kansas City, MO | KC Yesterday: the statue now marks the site of Vaughan's Diamond and the Westgate Hotel | A source for the statue itself (date, sculptor), if not on the map already |

## Tips
- Greenwood, BC: the City of Greenwood's "visiting" page (greenwoodcity.com/tourism-visitors/visiting/) reads in full with `page.py` and describes the courthouse, the museum hours and Lotzkar Memorial Park.
- bhamwiki.com answers 403 to `page.py`; the Encyclopedia of Alabama's media pages read in full.
