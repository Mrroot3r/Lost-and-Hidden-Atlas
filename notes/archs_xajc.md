# Architects run, December 12, 2026 (archs_xajc)

Scheduled architects job (job 11). `archs.py next 30` handed out 30 places; 28 of them were marked "tried before" because a page would not open last time. All 30 were looked at, with page.py and form.py only (no web fetch tool).

- Got a name: 6.
  - An architect (5): hope-lutheran-westcliffe (John Reininga), logansport-state-hospital-in (Joseph G. Rogers), franklin-carnegie-library-ne (Alan McDonald), lincoln-northeast-carnegie-branch-ne (George A. Berlinghof), university-of-oklahoma-carnegie-building-ok (A. J. Williams).
  - A builder only (1): cable-building-bay-roberts (D.C. Weeks & Son).
- Recorded as looked, nobody named: 7 (johnson-stage-station-gunnison-co, main-street-commercial-building-magdalena-nm, mining-exchange-colorado-springs, st-bernards-cohoes, old-house-lansingburgh, english-morse-the-ship-kc, cape-forchu-lightstation).
- Recorded as later, a page would not open: 17. For each it was the second try, so the tool now rests them: intramural-sports-building-ann-arbor (record.umich.edu 403), battery-hoskins-fort-crockett-galveston (FortWiki 404), bulow-plantation-ruins (Florida State Parks 403), michoud-sugar-mill-chimneys (myneworleans.com 403), beaver-falls-trestle-depot-lbr (parks.ny.gov nomination PDF 404), cheney-library-hoosick-falls (site drawn by script), pioneers-park-treasury-columns-lincoln (lincoln.ne.gov 403), hermits-castle-erving (mass.gov plan 403), union-carnegie-library-sc (scpictureproject.org 403), coeymans-landing (spotlightnews.com 429), buzbys-general-store-chatsworth (Register form is unreadable scan noise), sitka-womans-club-building (Sitka Sentinel 404), palmetto-carnegie-library-fl (manateeclerk.com 403), janesville-carnegie-library-senior-center (janesvillewi.gov 403), rock-springs-carnegie-library-wy (Sweetwater Libraries page drawn by script), weston-historical-museum-mo (museum site 403), forge-farm-warwick (Archipedia connection reset).

Places where I hesitated:
- logansport-state-hospital-in: the only name comes from Asylum Projects (a wiki), which says the first medical superintendent, Dr. Joseph G. Rogers, designed the ward buildings and their placing. A physician, not a trained architect, and one source; an earlier session left it for a second source. Recorded because the source plainly says he designed them; a person may want to check it.
- hope-lutheran-westcliffe: Wikipedia says the Rev. John Reininga both designed and built the church; recorded as architect only.
- johnson-stage-station-gunnison-co: the nomination says the proprietor Charlie Johnson "built" the cabins and saloon in 1884. Read as the owner having them built, so not recorded as builder.
- mining-exchange-colorado-springs: SAH Archipedia (it opened this time) says only that the mine owner Winfield Scott Stratton built it; the owner is not a name.
- lincoln-northeast-carnegie-branch-ne and university-of-oklahoma-carnegie-building-ok: the Atlas's own write-ups already named the architect ("by George A. Berlinghof", "by A. J. Williams"), but `archs.py next` reported that none of the 30 write-ups spoke of one. Its `speaks()` pattern seems to miss a bare "by <Name>"; worth a look by whoever keeps the tool.
- franklin-carnegie-library-ne: the Nebraska Carnegie cover document's table gives 1916; the Atlas gives 1915. Not changed.

Tip: theclio.com and sah-archipedia.org opened from the shell in this run, though the tool's advice lists them as unreachable.
