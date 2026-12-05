# Architects run, December 5, 2026 (archs_yeqk)

Scheduled architects job (job 11). 30 places were handed out by `archs.py next 30` and all 30 were looked at. Every row comes from the place's own sources, read with page.py and form.py (Wikipedia, the Park Service's records and nominations, the Canadian Register, the Livermore Falls landscape report, church, museum and park pages).

- Got a name: 7.
  - An architect (5): aqueduct-bridge-abutment (William Turnbull), neiman-marcus-building-dallas (George Dahl), quappelle-town-hall (William Marshall Dodd; E. C. Hopkins), livermore-falls-pulp-mill-ruins (Berlin Iron Bridge Co.; Alden and Woods), wesley-methodist-church-salem (Lawrence B. Volk, with builders J. F. Farrin, Joseph N. Parsons, Joseph N. Peterson).
  - A builder only (2): swope-park-shelter-5-kc (Works Progress Administration), waveland-state-historic-site (Washington Allen, contractor).
- Recorded as looked, nobody named: 22.
- Later: 1, st-lukes-methodist-church-clinton-ave-albany (the Empire Archival Discovery record nali_322 answered HTTP 202 with no page).

Facts that rode along (tools/facts_txvm.py): four styles and one built_as, each from the source read.

Places where I hesitated:
- quappelle-town-hall: the Canadian Register says "William Dodd", the architect of the Regina and Calgary city halls. `archrule.SAME` maps "William Dodd" to "William J. Dodd", the Chicago/Louisville/Los Angeles architect, who is a different man. Wikipedia's Calgary City Hall article gives the Calgary architect as William M. Dodd, partner of Edward Collis Hopkins, and another row already calls him "William Marshall Dodd", so that spelling is used here. **For a person:** the existing row for `calgary-city-hall-old` (tools/archs_cnpq.py) reads "William J. Dodd" through that SAME line and so links Calgary's city hall to the wrong Dodd; the SAME line 'William Dodd':'William J. Dodd' is unsafe as it stands.
- neiman-marcus-building-dallas: Wikipedia's lead says the 1914 store was designed by George Dahl, and that the 1927 addition was too. Recorded as the source says; a second source would be good.
- wesley-methodist-church-salem: the church's own history says "Lawrence B. Volk of New York"; Wikipedia's infobox says "Robert B. Valk, Robert G. Norton". The church's version is recorded, Wikipedia's kept in the how-it-is-known text. The spelling may be a typo on either side; not settled.
- livermore-falls-pulp-mill-ruins: one entry for several structures. Berlin Iron Bridge Co. designed and erected the bridge; Alden and Woods drew plans for the Fibrewood Company mill (1889), whose foundation is the largest in the Hollow. The Henry mill on the west bank names nobody. "Berlin Iron Bridge Co." and "Berlin Iron Bridge Company" both appear in the archs files; a SAME line would join them.
- swope-park-shelter-5-kc: erected by the Kansas City Parks Board "under the auspices and funding of the WPA"; recorded the WPA as builder.
- waveland-state-historic-site: John McMurtry is named only as the inspiration, so not recorded as architect.
- boggs-mill-seneca-rocks: the form says "most likely" built by Jacob Carr, the first owner: a guess and the owner, so not recorded.
- drayton-hall-sc, lansing-manor-blenheim, jacksons-mill-weston: the sources call the owner the builder; recorded as looked.
