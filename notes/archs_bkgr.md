# Architects run, December 6, 2026 (archs_bkgr)

Scheduled architects job (job 11). 30 places were handed out by `archs.py next 30` and all 30 were looked at. None of their write-ups named anybody, so every row comes from the place's own sources, read with page.py and form.py (Wikipedia, the Park Service's records and nominations, the Canadian Register, HMdb, a library journal, local pages). Style and built-as facts that rode along are in `tools/facts_rtqq.py`.

- Got a name: 7.
  - An architect (6): prince-of-wales-hotel-waterton (Thomas D. McMahon; built by Oland and Scott Construction), austin-williams-house-farmington (Chauncy Wells; Cephas Skinner), worcester-aud (Frederic C. Hirons; L. W. Briggs Company), dearborn-river-high-bridge (King Bridge Company), paoli-carnegie-library (Norman H. Hill; built by McVey and Lutes and Charles Shirley), garden-of-eden-lucas (Samuel P. Dinsmoor).
  - A builder only (1): ross-park-carousel (Allan Herschell Company).
- Recorded as looked, nobody named: 20 (cathcart-tower, annie-oakley-house-cambridge, chelsea-grammar-school, peirce-klingle-mansion-dc, alamo-ranchhouse-sparks-mansion-nv, st-johns-river-light-mayport, santa-fe-depot-magdalena-nm, oklahoma-state-bank-mulhall, bellinger-dutton-house-middleburgh, odell-house-museum-ns, rex-theatre-whitewood, horton-gristmill-malone, kaw-mission-council-grove, john-brown-cabin-osawatomie-ks, west-delhi-presbyterian-church, chenango-canal-lock-99, maywood-carnegie-library, patterson-carnegie-library-ca, st-josephs-mission-slickpoo, east-hampton-station).
- Later (a page would not open): 3.
  - harris-kearney-house-westport-kc: westporthistorical.com answered 403.
  - battery-hoskins-fort-crockett-galveston: FortWiki's Battery Hoskins page answered 404 (the Internet Archive has a copy this machine cannot reach).
  - beaver-ple-stations: SAH Archipedia node 17169 (the shell cannot reach it; the web fetch tool's approval went unanswered in an unattended run).

Places where I hesitated:
- garden-of-eden-lucas: Dinsmoor was the owner, but he also designed and made the garden himself, and the Register record (via Wikipedia's side box) names him as architect, so he is recorded.
- dearborn-river-high-bridge: the Park Service record puts King Bridge Co. in its architect field; a bridge company designed and made its spans, so a person may prefer it as builder.
- ross-park-carousel: Wikipedia's side box lists the Allan Herschell Co. as architect, but the text says the company constructed it; recorded as builder only.
- austin-williams-house-farmington: the two names come from Wikipedia's side box (the Register record); the article text does not say more about them.
- peirce-klingle-mansion-dc: the Register record lists Joshua Pierce, whom the form says built the house for himself; the owner, so recorded as looked.
- odell-house-museum-ns: the Canadian Register says Corey O'Dell, an innkeeper, built it for himself: the owner, so recorded as looked.
- cathcart-tower: Wikipedia names Alexander Mackenzie only as a foreman on the construction; not recorded as builder.
- paoli-carnegie-library: the same article names Wilson B. Parker as architect of the Orleans library; that is a different building.

Tip: SAH Archipedia entries cannot be read from a scheduled run; a live session could open node 17169 for the Beaver stations.
