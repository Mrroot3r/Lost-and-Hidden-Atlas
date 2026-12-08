# Architects run, December 8, 2026 (archs_pfha)

Scheduled architects job (job 11). 30 places were handed out by `archs.py next 30` and all 30 were looked at. Wikipedia answered page.py with 429 (rate limit) all session, so Wikipedia articles were read as raw wikitext (`index.php?title=...&action=raw`), which opened every time; the rest with page.py and form.py.

- Got a name: 11.
  - An architect (9): zim-house-horseheads (Eugene Zimmerman; built by Alvah Beard), larned-state-hospital-ks (C. H. Chandler), homewood-carnegie-library (Alden & Harlow), solberg-building-la-crosse (William Nichols), hedge-lawn-menands (Ernest Hoffman), mizpah-hotel-nv (M. J. Curtis), quincy-mine-hoist-house (J. H. Hoff; built by McLean Construction Company), hoff-building-boise (Tourtellotte & Hummel; built by Morrison-Knudsen), professional-building-kansas-city-mo (Charles A. Smith; George E. McIntyre).
  - A builder only (2): buckhorn-furnace-oh (James Findley; Seeley, Willard and Company), cedar-grove-furnace-linden (William Dixon; Wallace Dixon).
- Recorded as looked, nobody named: 16 (stacker-house-dover, castle-on-19th-street, keith-branch-ford-upper-jay, santa-cruz-chapel-ojo-caliente-nm, schneider-haus-kitchener, bonelli-house-kingman, saville-dam, atchison-cbq-freight-depot-ks, chickasaw-capitols-tishomingo, clova-station, frederick-carnegie-library-ok, st-andrews-episcopal-mullan, shannondale-springs-ruins, ile-des-moulins-terrebonne, beauharnois-power-station-qc, horace-mann-school-schenectady).
- Later: 3. fort-tompkins-staten-island (the Lee attribution's source, dmna.ny.gov, cannot be reached from the shell), marion-carnegie-library-sc (South Carolina Picture Project, 403), hartington-carnegie-library-ne (libraries.ne.gov reset the connection).

Places where I hesitated:
- buckhorn-furnace-oh: three versions of who built it. Two are kept from the Waymarking page that opened (James Findley; Seeley, Willard and Company). The third, "T. Price", is in the write-up but comes from a page that answered 403 and gives an initial only, so it is left out. These were the ironmasters' firms, the people who had the furnace put up, which some would call owners rather than builders.
- cedar-grove-furnace-linden: Wikipedia's text says William Dixon, its side box says Wallace Dixon; probably one man, both kept as the rules ask.
- larned-state-hospital-ks: the name rests on the Asylum Projects wiki alone (the Great Bend Tribune page is gone, 404).
- horace-mann-school-schenectady: Wikipedia's side box says "possibly W. Thomas Wooley"; a hedge, so not recorded. The Register form (not opened) may settle it.
- fort-tompkins-staten-island: Wikipedia says "some sources" name Robert E. Lee as the first designer; left for a session that can read the New York State Military Museum page.
- clova-station: built to the Grand Trunk Railway's standard plan F; the railway is not recorded as architect.
- saville-dam: named for Caleb Mills Saville, the Metropolitan District Commission's chief engineer, but no source read says he designed it.

Tip: when Wikipedia gives 429, `curl -A "<something>" "https://en.wikipedia.org/w/index.php?title=<Title>&action=raw"` reads the article's source text, side box included.
