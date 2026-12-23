# lpold_mde: Oldest buildings, Maryland, part 5
state: Maryland
region: md
date: 2026-12-23
places: 35
file: data_lpold_mde.py

## What this batch is

The last 36 rows of Wikipedia's list of the oldest buildings in Maryland: 35 places added, one left as a lead. Read: the Wikipedia article for each that has one, the National Register form for nearly all, and the pages of the parishes, the state park service, Visit Maryland, the Episcopal and Catholic parish listings, the Hammond-Harwood House, Belmont Manor, Cloverfields' foundation, SAH Archipedia, a tree-ring report and a historical marker. Where the list, the article and the form give different dates the entry says which is which. Every pin was looked at on the aerial. Not checked: the hilltop house pinned for Priest Neale's Mass House fits the form's map and description, but its street number could not be matched; whether the houses marked "view" can be seen in summer leaf; the Claggett Center's own page; service times at St. Paul's, Kent; and any "Blunt Farm" of 1751 in Granite, which the list names and no source read does. Red brick is given from the forms' words, not from pictures.

## Leads

| Name | Town, State | What is known | What is missing |
|---|---|---|---|
| Mount Pleasant | Upper Marlboro, Maryland | Private brick gambrel-roofed house of the Waring family, Register no. 72001482, about two-thirds of its first length left; the Register says about 1750, Wikipedia 1764 to 1785. The likely roof is at 38.84289, -76.71256 (3401 Mount Pleasant Road), inside the form's rectangle. | Proof that this roof is the old house, and any public view: it stands at the end of a private lane. |

## Tips

- When form.py gives only photo sheets, `python3 tools/page.py https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/<reference number>.pdf -n 200000 --all` often opens the whole form for Maryland listings.
- mht.maryland.gov and dnr.maryland.gov do not open from the shell; the Trust's inventory PDFs came back empty from the web fetch tool more often than not.
- Wikipedia's points for these houses are off by 100 m to 1.6 km (Belmont Manor, Old Durham Church, Broom's Bloom, the Buckingham House). Esri's public geocoder run backwards from a roof gives its street number, which settles most of them.
