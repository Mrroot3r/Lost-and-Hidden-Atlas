# Architects run, December 6, 2026 (archs_hpqm)

Scheduled architects job (job 11). 30 places were handed out by `archs.py next 30` and all 30 were looked at. One write-up named somebody (North Branch Library, Nashville); every other row comes from the place's own sources, read with page.py and form.py (Wikipedia, the Park Service's records and forms, the Missouri copy of a form, the Canadian Register, the Wisconsin Architecture and History Inventory, a Wyoming Carnegie library guide, a library architecture site, Placeography, HMdb).

- Got a name: 13.
  - anglican-cathedral-stjohns (George Gilbert Scott; builder William Hay), arbor-lodge-nebraska-city (Jarvis Hunt), beloit-college-carnegie-library-pettibone (Patton & Miller), brucemore-cedar-rapids (Maximillian Allardt; Howard Van Doren Shaw), grant-home-galena (William Dennison), maumee-branch-library-carnegie (David L. Stine and Son), mount-hanley-schoolhouse (William Dawson), mount-moriah-presbyterian-port-henry (F. Charles Merry; builder Smith & Allen), north-branch-library-nashville (Clarence K. Colley), northfield-carnegie-library-mn (Bell, Tyrie and Chapman), northport-carnegie-library (Harry E. Donnell; Vail & Call), thermopolis-carnegie-library-wy (James Callaghan, architect and builder), wright-cycle-company-dayton (Abraham Nicholas; Joseph Nicholas).
- Recorded as looked, nobody named: 17 (dh-freight-house-cohoes, downieville-foundry, ainahou-ranch-house-havo, fort-beausejour, harrisville-mill-village, samuel-sweet-canal-store, kreidersville-covered-bridge, susan-b-anthony-childhood-house, jesse-james-home-stjo-mo, abandoned-pa-turnpike, mills-house-springer-nm, john-hancock-warehouse-york, camp-hero-radar-tower-montauk, jackson-brewery-new-orleans, roslyn-grist-mill, st-peters-courthouse, wellsville-bank-building-ks).
- Later: 0. The Nashville Public Library's two pages answered 403, but the write-up and Wikipedia's Tennessee Carnegie list both name Colley, so the place was not left open.

Facts recorded along the way (tools/facts_maqm.py): styles as the sources name them, and built-as/now for two places.

Places where I hesitated:
- anglican-cathedral-stjohns: the Canadian Register first says Sir George Gilbert Scott designed it, then "the plans of Gilbert Scott, son of Sir George Scott" (the son finished the later parts). Recorded the father, as its Architect / Designer field and Wikipedia do; William Hay is the Register's Builder field (Wikipedia calls him Scott's assistant who oversaw the nave).
- brucemore-cedar-rapids: Wikipedia's side box lists Henry Josselyn and Eugene Taylor too, with no role given; only Allardt (original design) and Shaw (expansion) are recorded. Grant Wood's sleeping porch is left out.
- mount-hanley-schoolhouse: William Dawson is in the Canadian Register's Architect / Designer field, but he was the education superintendent whose pamphlet the plan follows, not an architect of this one building.
- thermopolis-carnegie-library-wy: James Callaghan was a master bricklayer hired "to design and construct"; recorded as both architect and builder.
- wright-cycle-company-dayton: Wikipedia's side box (from the Register) says "Abraham and Joseph Nicholas"; they may have been the builders rather than designers. Recorded as given.
- st-peters-courthouse: built to a standard plan of PEI's Department of Public Works; the Register's Architect field says n/a, so recorded as looked.
- harrisville-mill-village: Wikipedia's side box says "Architect: Multiple", which names nobody.

Tip: page.py -g misses label fields ("Architect . Patton and Miller") on the Wisconsin inventory and Canadian Register pages; read them with --all and grep.
