# later_sqet: the later pile, through the owner's Chrome (December 23, 2026)

A scheduled run of job 13. Twelve places whose pages would not open for the dates job were tried again in one tab of the owner's Chrome, read only. No new places, no pins, no text about places. The architects queue had nothing waiting (`archs.py next 6 --tried` said "Nothing waits").

Seventeen addresses were opened and all seventeen loaded and were read. No page showed a robot check, a sign-in or a paywall. Two places could still not be settled, each because the text that would answer is one step past the address listed (below).

Two places got dates, eight were recorded as looked and two as later; for both it was the second failed try, so the tool says they rest.

## Dates (12 places: 2 got dates, 8 looked, 2 later)

| Place | Page tried in the browser | Opened? | Recorded |
|---|---|---|---|
| marion-carnegie-library-sc | scpictureproject.org/marion-county/marion-county-library.html | yes | looked: "completed in 1905", no start; fact fire "1920 damaged" (interior destroyed, restored) |
| ss-klondike-whitehorse | en.wikipedia.org/wiki/SS_Klondike | yes | looked: launched May 1937; no start of building, no finish |
| | historicplaces.ca/en/rep-reg/place-lieu.aspx?id=9348 | yes | "launched in 1937" |
| miramar-newport | en.wikipedia.org/wiki/Miramar_(mansion) | yes | set: work begun 1911, completed 1915 (fact box); note: reception August 20, 1915 |
| | sah-archipedia.org/buildings/RI-01-NE164 | yes | dates the house 1914 (in the note) |
| mackerman-building-downieville | hmdb.org/m.asp?m=43913 | yes | looked: "Constructed circa 1852" |
| | en.wikipedia.org/wiki/Downieville,_California | yes | does not speak of the building |
| first-congregational-church-elgin | fcc-elgin.org/history | yes | looked: "constructed ... in 1889 at a cost of $35,000" |
| | hmdb.org/m.asp?m=299988 | yes | the marker speaks of 1836 and 1838 only |
| clearwater-county-courthouse-bagley | mncourts.gov/find-courts/clearwater/courthousehistory | yes | looked: "during construction in 1938", no dates; facts cost $92,606, floors 3 |
| navajo-bridge-marble-canyon | en.wikipedia.org/wiki/Navajo_Bridge | yes | set: work begun June 1927, dedicated June 14, 1929; note: opened to traffic January 12, 1929; facts cost $390,000, material steel |
| | npgallery.nps.gov/AssetDetail/NRIS/81000134 | yes | years 1927, 1928, 1929 only |
| copper-beech-farm-greenwich | en.wikipedia.org/wiki/Lauder_Greenway_Estate | yes | looked: "Built ... in 1896", "Completed 1896" |
| trafalgar-lodge-westmount | historicplaces.ca/en/rep-reg/place-lieu.aspx?id=13136 | yes | looked: construction date 1848 only |
| st-pauls-episcopal-jackson-mi | sah-archipedia.org/buildings/MI-01-JA7 | yes | looked: "built the church in 1850-1852" |
| austin-north-house-billings | npgallery.nps.gov/AssetDetail/NRIS/77000822 | yes | later: the record gives only the years 1902 and 1903; the nomination form is a PDF behind "Download this PDF", which this job does not press |
| first-methodist-episcopal-church-lawrence-ks | kansashistory.gov/natreg/natreg_listings/search/county:DG/records:all | yes | later: the list shows 10 of 129 listings a page and the church is not on the first |

## What was not checked

- Pages a place lists that an earlier run had already read and found empty (Parks Canada for the Klondike, courthouses.co for Bagley, French Wikipedia for Trafalgar Lodge, the church's visitor page at Jackson, the Greenwich Historical Society and Sentinel pages, Wikipedia's list of Carnegie libraries) were not opened again.
- The Marion page says the town "had received $7,500 to construct" the library. That is the Carnegie grant, not a stated cost, so no cost was recorded for it.
- The Bagley page names the designer (Foss and Company of Fargo) and the builder (Hendenburg and Company). The dates tool records neither; the place was not in the architects queue.

## Tips for the next session

- SAH Archipedia, scpictureproject.org, mncourts.gov, hmdb.org and historicplaces.ca all open in the browser without a check. SAH Archipedia entries give a year span and an architect, seldom a day.
- A place whose only unread source is a National Register PDF on NPGallery cannot be settled by this job: the PDF sits behind a download button. `tools/form.py <reference number>` from the shell is the road for those (Austin North House is 77000822).
- The Kansas Historical Society's county list is paged, ten listings at a time; the listed address shows only the first page. A place's source should be the listing's own page.
