# Architects job, December 8, 2026 (archs_tzef)

30 places from `archs.py next 30`: **10 got a name**, **18 recorded as looked** (no source names anybody), **2 later**.
Styles that the sources named were recorded with them in `tools/facts_ttwm.py` (4 places).

## Named
- holliston-carnegie-library: J. Lawrence Berry (the Atlas's own write-up).
- clintonville-carnegie-library: Hans T. Liebert (Wisconsin AHI record; the tool spells him Hans Theodore Liebert).
- sac-city-carnegie-library-ia: Proudfoot, Bird & Rawson (Carnegie Libraries in Iowa Project).
- kensington-town-house-nh: Dearborne T. Blake; Josiah B. Sanborn (Park Service record 13000155, Architects field).
- des-moines-city-hall: the four Des Moines firms named in the 1977 nomination (77000549).
- fenwick-hall-holy-cross: Edward Lamb, Elbridge Boyden, P. W. Ford (Fenwick, by stage) and Fuller & Delano (O'Kane), from the Massachusetts area form filed with 80000491. The Park Service record's own field says Unknown.
- Builders only: minden-flour-mill-nv (F. G. Wezer, from the nomination; the millwright "Morgan, Allis Chalmers" is in the row's text only), careys-ford-bridge-osawatomie-ks (Kansas City Bridge Company, the contractor, per Wikipedia), moab-cabin (John Jackson, Wikipedia infobox and the Register record), forestiere-underground-gardens (Baldassare Forestiere himself).

## Where I hesitated
- moab-cabin: the Register record puts John Jackson under "Architects" and Wikipedia under "built by"; recorded as builder. A blog names Randolph Stewart as a *possible* builder: not recorded.
- forestiere-underground-gardens: Wikipedia's infobox calls Forestiere the architect; he dug and built it himself over 40 years, so builder.
- careys-ford-bridge: Wikipedia's infobox lists the Kansas City Bridge Company as architect; its text says the company won the construction contract, so builder.
- garrison-school-liberty-mo: the nomination credits Rev. A. G. Thurman with plans for the district's *church*, not the school, so nobody recorded for the place.
- seneca-knitting-mill: the only Register record is the whole village district ("Multiple").

## Later (pages that would not open)
- westfield-carnegie-library: Wikipedia's List of Carnegie libraries in New Jersey answered HTTP 429 three times.
- garrison-school-liberty-mo: ccaal-garrisonschool.org reset the connection.

## Tips
- Wikipedia answered 429 when about ten pages were fetched at once; fetched one at a time with a few seconds between, they opened.
- historicplaces.ca reset the connection when fetched in parallel but opened one at a time; its "Architect / Designer" and "Builder" fields are near the page's foot (`page.py --all` and grep for them).
