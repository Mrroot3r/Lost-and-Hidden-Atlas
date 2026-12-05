# leads_bxxa: Leads: Boise, Brooklyn, Janesville, Wichita, Newark (Ohio), Wadhams
state: Idaho, Kansas, New York, Ohio, Wisconsin
region: adk, id, ks, nyc, oh, wi
date: 2026-12-05
places: 6
file: data_leads_bxxa.py

## What this batch is
A scheduled leads session: twelve leads from `tools/leadq.py next 12`, all settled. Outcomes: 6 added, 0 onmap, 4 gone, 1 dropped, 1 nosource, 0 later (tools/lead_bxxa.py). Added: the Elks Temple in Boise, the Union League Club of Brooklyn, the First National Bank building in Janesville, the Kansas Masonic Home in Wichita, the Pennsylvania Railroad Station in Newark, Ohio, and the Wadhams Grange Hall. Gone: the West Hotel in Minneapolis (razed 1940, Wikipedia), the Fraternal Brotherhood Building in Los Angeles (Calisphere photo plus a SkyscraperPage forum post: replaced by a 1969 bank), the Troy fire alarm building (razed 2022, Wikipedia), and the Coeymans Creek gunboat encampment (a one-sentence Pomeroy marker on NY 144, nothing to see). Dropped: the quarry superintendent's house ruins at Garson, Manitoba (no owner or public way named by any source). Nosource: the first Masonic Widows and Orphans Home in Louisville (Wikipedia and Register form 02000916 say it was replaced in 1927; nothing says whether it stands). Sources were read with page.py, wiki_raw.py and form.py; one BoiseDev page refused page.py (403) and was read with the web fetch tool. Pictures from Commons were chosen for three places and used for the red-brick answers. Not checked: any interior, hours, parking (all street parking), present use and owner of the Wadhams Grange Hall, and whether the Janesville children's museum has opened.

Where I hesitated:
- Elks Temple, Boise: the Register point falls on a state parking lot, and Wikipedia's picture caption reads "Site of the Elks Temple". BoiseDev (June 2025) says the building stands as Jefferson Place, 350 N. 9th St., and was painted dark grey-green, so the pin was moved to that address and brick is `no` / `painted`. Three addresses are given in the sources; all are in the text.
- First National Bank, Janesville: about 75% of the building was rebuilt for the museum (J. P. Cullen); the red-brick answer comes from a June 2024 photograph taken before the rebuild.
- Newark station: 1876 (county library, county records blog, Commons captions) against 1880 (Register record, Clio, west2k): both given, `conf='mixed'`.
- Kansas Masonic Home: the video named "Kansas Masonic Home, 1896"; the 1896 home burned in 1916, so the entry is the campus that stands, with that history.
- Fraternal Brotherhood Building: the only page saying it was torn down is a forum post; recorded gone because nothing says it stands and the post names what replaced it.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Masonic Widows and Orphans Home campus (1925–1927) | Louisville, KY, Frankfort Avenue (38.25444, -85.6675, Wikipedia) | Register 02000916, Joseph and Joseph, Olmsted Brothers grounds; 14 original buildings (Register form) | Not on the map; a separate place from the first home. Access to a senior-care campus and a pin check |

## Tips
- form.py and page.py run from the workspace can leave a `research/` folder in the clone (it held one page here); publish.sh then stops with "uncommitted changes". Move it away before publishing.
