# Architects run, December 1, 2026 (archs_wfms)

Scheduled architects job (job 11). 30 places were handed out by `archs.py next 30` and all 30 were looked at. Sources were read with page.py and its -g filter, and eight National Register listings with form.py (or their nomination PDFs).

- Got a name: 11.
  - ywca-colorado-springs (Nicholas Van den Arend, Wikipedia's box), old-orange-county-courthouse (John Berry, National Register record 71000611), mabel-tainter-menomonie (L. S. Buffington, the firm, Wikipedia), interstate-bakeries-headquarters-kc (Andrews & Hutchins; L. P. Andrews & Associates, National Register form), larkin-covered-bridge (builders Menander Wood and Ferdinand Wood, Wikipedia's box), butler-carnegie-library-in (A. H. Elwood; builder J. C. Bontrager, Downtown Butler Historic District nomination), regina-union-station (Canadian Pacific Railway, Canadian Register), fitger-brewing-company-duluth (Francis Willford Fitzpatrick; Louis Lehle; Oliver G. Traphagen, Wikipedia's box), castillo-de-san-marcos (Ignacio Daza; Pedro Ruiz de Olano, Wikipedia), edgerton-carnegie-library (H. A. Foeller, the library's own history page), octagonal-schoolhouse-boquet (builder Benjamin Gilbert, Wikipedia).
- Recorded as looked, nobody named: 19. pipe-spring-winsor-castle, sterling-lake-mine-ruins, white-store-church, patroon-agents-house-rensselaer, first-missouri-state-capitol-st-charles, tipton-haynes-johnson-city, beardstown-carnegie-library-city-hall, jacob-brown-mansion, wyoming-mercantile-aladdin, niskayuna-reformed-church, truman-farm-home-grandview-mo, old-champlain-lock4-waterford, seavey-flarsheim-building-kc, first-presbyterian-chester, commercial-exchange-jackson-mi, stafford-cabin-chiricahua, old-swedes-church-wilmington, ulupo-heiau, whited-grist-mill-elk-city.

## Where I hesitated

- **mabel-tainter-menomonie.** Wikipedia says it was designed by Harvey Ellis or Edgar Joraleman, both in L. S. Buffington's firm. It is not sure which of the two, so only the firm is recorded.
- **edgerton-carnegie-library.** The library's page says "H. A. Foeller of Green Bay"; the map already has "Henry Foeller" (of Green Bay, from another write-up). That is very likely the same man, but no source I read gave both forms together, so I kept the source's spelling. If somebody confirms they are one person, a line in `SAME` in `archrule.py` would join them.
- **fitger-brewing-company-duluth.** Wikipedia's box says "Francis W. Fitzpatrick" (linked to his article). I recorded him as "Francis Willford Fitzpatrick", the spelling the map already uses, so the two places join. The box also says "et al".
- **regina-union-station.** The 1911 station was built by the CPR's Assistant Chief Engineer's Office in Winnipeg, so it is recorded as "Canadian Pacific Railway", as the Lethbridge Viaduct already is. The 1931 enlargement was directed by J. F. Orroch, the CPR's construction engineer; he is in the row's text but not recorded as a name.
- **octagonal-schoolhouse-boquet.** Wikipedia's box lists Benjamin Gilbert as architect, but the text says the mill owner told him, as mill superintendent, to build it. Recorded as the builder.
- **castillo-de-san-marcos.** Ruiz de Olano redesigned and rebuilt the inside from 1738, so he is recorded alongside Daza, who designed the fort.
- **interstate-bakeries-headquarters-kc.** The form lists it as a Modern Movement building (1952 and 1961). It is on the map, so the name is recorded. Whether it should be on the map at all (rule 8) is a separate question for a person.
- **Owners not counted:** tipton-haynes-johnson-city (the National Register record lists "Tipton, John", the owner), wyoming-mercantile-aladdin (Wikipedia's box lists "Robinson, Amos", the store's owner, who built it), truman-farm-home-grandview-mo (the box lists Solomon and Harriet Young, the owners), stafford-cabin-chiricahua (the homesteader built it himself), whited-grist-mill-elk-city (Ruben Whited built his own mill). If owner-builders should count as builders, these five are the ones to revisit.

## Not checked

- niskayuna-reformed-church, first-presbyterian-chester, commercial-exchange-jackson-mi, beardstown-carnegie-library-city-hall: I read only Wikipedia and HMdb or the town's page, not the National Register record or form. The Park Service record (form.py) may name somebody.
- old-orange-county-courthouse: the form is scanned images only, so the record's Architects field is the only source for John Berry.
