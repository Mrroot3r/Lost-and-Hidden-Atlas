# leads_pfns: Leads: a fire tower, a state-line canal, Africville and three city buildings
state: Alabama, Maine, Massachusetts, New Jersey, New York, Nova Scotia
region: adk, al, mes, njn, ns, worc
date: 2026-12-08
places: 6
file: data_leads_pfns.py

## What this batch is
A scheduled leads run (December 8, 2026): sixteen leads from `leadq.py next 16`, all settled. **Added 6**: the Mount Adams fire tower and observer's cabin (Newcomb, NY), the Newichawannock Canal on the Maine-New Hampshire line (Acton, ME), Africville and the Africville Museum (Halifax), the Title Guarantee Loan and Trust Building (Birmingham, AL; the video's "guaranteed land and trust building"), the old St. Michael's Hospital (Newark, NJ) and St. Mary Church (Southbridge, MA). **Onmap 1** (Ralph Connor House, Winnipeg). **Gone 3** (Oaks Hotel, Hammond, burned 1979; Broadway Methodist, Louisville, site now a Norton cancer building; old St. Joseph Hospital, South Bend, demolished about 2009). **Dropped 1** (the Petroleum Building, Oklahoma City: stripped and rebuilt by Kerr-McGee in 1964, now the Dowell Center). **Nosource 3** (Genet and McCulloch houses, East Greenbush; old Lynn Classical High School; Maison de Marie Thérèse, Bermuda, LA). **Later 2** (Illinois Veterans Home, Quincy: the HABS PDF on dnrhistoric.illinois.gov timed out; Elks Club, Sioux Falls: Wikipedia's List of Elks buildings answered 429). None left untouched.

Sources were read with `wiki_raw.py`, `page.py`, `form.py`, `hours.py page` and, for Bhamwiki and NJIT's Newark archive (403 and no connection from the shell), the web fetch tool. Pins were looked at on the aerial: the Mount Adams pin is on the fire-tower parcel in forest (the tower is not visible under the trees), the canal pin sits beside the canal line in trees, Africville's on open park grass, the three city pins on buildings at their addresses. Not checked: anything on the ground; parking except at Mount Adams; Mass times at St. Mary (stjp2parish.org refused); whether the cab of the Mount Adams tower is open; who owns the canal walls; which building at the St. Michael's corner is the 1871/1888 block (the pin is the address point). Mount Adams figures disagree between the two Wikipedia articles (56 or 47 ft tower; 3,250 or 3,520 ft summit), so it is `conf='mixed'`.

Hesitations: the Birmingham identification rests on an old photograph caption ("Guarantee Land and Trust Building, Third Avenue and 21st Street, circa 1906") matching the corner Bhamwiki gives for the 1903 Title Guarantee Loan & Trust Building; and the Title Building entry rests on Bhamwiki alone. For South Bend, the HMdb note says the whole former medical centre was demolished for St. Joseph High School; the turreted old building is taken to have been part of it. St. Michael's Hospital's picture is a 19th-century stereoview of the 1871 building, which was expanded in 1888. St. Mary's and St. Michael's carry no Wikipedia link on purpose: the articles are about another building (the burned St. Peter's church) and the modern medical centre, and the app would have shown their pictures.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Maison de Marie Thérèse (Coincoin-Prudhomme House) | Bermuda, LA (Register 31.673889, -93.018333, falls in a field) | Register 79001070 (1786); NSU folklife page: c. 1786 Creole raised cottage, bousillage, owned by a Coincoin-Metoyer descendant; Red River Historian (from HABS LA-417): built 1820s from 1780s materials, tours offered in 2014 | The house's real position (not found on the aerial within 450 m) and whether it can be seen from a public road |

## Tips
- photo_find's automatic picture comes from the first Wikipedia link on a place: a link to an article about a neighbouring or earlier building (St. Peter's for St. Mary's in Southbridge) puts that building's picture on the page. Leave such links off, or put the place's own page first.
- The web fetch tool asked for approval on an en.wikipedia.org list page after a redirect from www.wikipedia.org; in an unattended run that call was lost for five minutes. Use `wiki_raw.py` again later instead.
