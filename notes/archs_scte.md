# Architects run, December 9, 2026 (archs_scte)

Scheduled architects job (job 11). 30 places were handed out by `archs.py next 30` and all 30 were looked at. Every row comes from the place's own sources, read with page.py and form.py (Wikipedia, the Park Service's records and nominations, the Canadian Register, HistoryLink, HMdb, town and state park pages).

- Got a name: 10.
  - An architect (7): st-james-episcopal-lake-george (Robert Fulton Crary; Charles S. Peabody), st-marys-church-albany (Nichols & Brown), hornet-lookout-flathead-forest (US Forest Service, also builder), cuthbert-chapel-berthierville (P. Roy Wilson), trinity-court-house-gaol (William Henry Churchill), overlook-castle-asheville (Fred Loring Seely), walla-walla-carnegie-library (Henry Osterman).
  - A builder only (3): houx-hoefer-rehkop-house-higginsville-mo (George W. Houx, brick mason), cora-f-cressey-hulk (Percy & Small, the shipyard), gw-johnson-park-carousel (Allan Herschell Company).
- Recorded as looked, nobody named: 14 (hull-rust-mahoning-mine-view, ohio-street-methodist-watervliet, brazil-carnegie-library, first-broiler-house-georgetown, maxwell-farm-jackson, ayer-laboratory-lowell, fm-mack-general-store-augusta-mt, rikas-roadhouse-big-delta, gambrill-mill-monocacy, enosburg-opera-house, sundance-state-bank-wy, hatch-house-franklin-id, fort-griffin-shs, laurel-house).
- Later, a page would not open: 6.
  - hermits-castle-erving: the DCR Erving State Forest management plan (mass.gov download) and the Franklin County Chamber page, HTTP 403.
  - rodney-presbyterian-church: rodneyhistory.org reset the connection; the web fetch tool wanted an approval nobody could give.
  - north-judson-carnegie-library: blog.library.in.gov reset the connection.
  - vinton-furnace-oh: abandonedonline.net, HTTP 403.
  - zion-episcopal-morris: Wikipedia answered 429 (rate limit) with no archived copy; its Register infobox may name an architect.
  - hancock-house-hancocks-bridge: the NJ State Park Service page gave back nothing readable.

One style fact rode along: st-marys-church-albany, Romanesque Revival (Wikipedia), in facts_heyn.py.

Places where I hesitated:
- cuthbert-chapel-berthierville: the Canadian Register's Architect / Designer field names P. Roy Wilson, but the chapel dates from 1786 and the register does not say what he did; he may have been a later restorer. A person may want to check the Quebec Répertoire du patrimoine culturel and move or drop the name.
- overlook-castle-asheville: the Park Service record puts Fred Loring Seely, the man the house was built for, in its architect field, and Wikipedia says built by him. Recorded as architect from the record; the nomination could not be read.
- st-james-episcopal-lake-george: Wikipedia's infobox gives Crary and Peabody for work of 1866-1867 and 1909 without saying who did which (perhaps one the church, the other Tuttle Hall).
- houx-hoefer-rehkop-house-higginsville-mo: the form's Builder/Architect line names George W. Houx, and its text says he was a brick mason who built the house; recorded as builder only.
- hornet-lookout-flathead-forest: an agency, as earlier sessions recorded other Forest Service lookouts.
- enosburg-opera-house: Wikipedia's "built by B.J. Kendall Co." is the company of the man who paid for it, so the owner; recorded as looked.
- laurel-house: an 1881 newspaper says Peter Schutt intended to rebuild to plans by "Mr. Button, the architect of the Hotel Kaaterskill", with no first name and no word that it was carried out; recorded as looked, with that in the row.

Not checked: the smoke test was not run separately in this session (publish.sh ran check.py: 0 errors); GitHub's check runs it on the pull request.
