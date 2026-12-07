# leads_pwhp: Leads settled: Cleveland, Toledo, New Orleans, Denver, New Harmony, Hespeler
state: Colorado, Indiana, Louisiana, Ohio, Ontario
region: co, in, la, oh, on
date: 2026-12-07
places: 6
file: data_leads_pwhp.py

## What this batch is
A scheduled leads session (job 3, sixteen leads from `leadq.py next 16`). Handed 16; all 16 settled: 6 added, 2 on the map already, 5 gone, 1 dropped, 3 nosource, 0 later, none left untouched.

Added: the Old Stone Church in Cleveland (Wikipedia; the church's own page for the Sunday service time), the Ashley federal courthouse in Toledo (Wikipedia; view only, a working court), the Jung Hotel in New Orleans (National Register record 82002785 and its photograph captions, a Hotel Online trade report, the hotel's own page), the Odd Fellows Hall in Denver (two Denver Urbanism pages and Clio), the Rapp-Owen Granary in New Harmony (the Indiana University Indianapolis library page and Architecture Indiana) and the Forbes Textile Mill at Hespeler, Cambridge, Ontario (Parks Canada's directory entry, Wikipedia's list of National Historic Sites in Ontario, and CambridgeToday read with the web fetch tool). Every pin was looked at on the aerial and sits on its building. Build dates recorded for three places, facts for all six. Pictures: four chosen from Commons, Denver none.

Not checked: nothing on the ground; interiors except as sources describe them; hours for the Jung Hotel and the Rapp-Owen Granary (`?`: neither the hotel's page nor any page of the foundation gives times); whether the Hespeler mill's condominium conversion has been done; the Jung Hotel's and the Odd Fellows Hall's brick (left `?`; the Jung Hotel's Commons pictures show brown brick over a pale stone base, but whether it reads as red was not settled).

Where I hesitated:
- Jung Hotel: a trade report says Peter Jung opened the hotel in 1907, the Register dates the building 1925 (both are in the text, `conf='mixed'`). The date of the creditors' takeover was not given in the article read, so the text says only that it happened after Jaeger's death.
- Odd Fellows Hall, Denver: Denver Urbanism says built 1889, Clio says completed 1899; both kept, `conf='mixed'`.
- Rapp-Owen Granary: OpenStreetMap gives 403 Granary Street, Architecture Indiana 413; both named. `acc='open'` rests on the library page's "open for tours when not otherwise scheduled".
- Forbes mill: `brick='yes'` from a Commons photograph titled for the mill; the brick colour may differ after any conversion.
- Lime kiln at Three Rivers, PE: dropped, as its lead said (overgrown kiln base on private wooded land, Canadian Register 11369 read).
- Kellogg school, Wichita: closed as gone; the Kansas Historical Society says the 1890 Romanesque school was replaced on the same block by the 1941 Art Moderne school, but does not say in so many words that the 1890 one was pulled down.
- Bellevue House, Cincinnati: gone, from Wikipedia's Bellevue Hill Park (the park is on the house's former site); no year of loss read.
- Eagle Savings and Loan Building, Brooklyn; St. Paul's Guild House, Concord NH; Methodist church, Indian Lake NY: nosource (building not identifiable, or no source that it stands and where).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- The web fetch tool read cambridgetoday.ca (403 to `page.py`) and theclio.com without asking for approval.
- `photo_find.py look` on four places took about seven minutes without a Commons login: run it in the background from the start.
