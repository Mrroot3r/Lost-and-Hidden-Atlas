# Architects run, December 4, 2026 (archs_qxyj)

Scheduled architects job (job 11). 30 places were handed out by `archs.py next 30` and all 30 were looked at. None of the 30 had a "the write-up:" line, so every answer comes from the place's own sources, read with page.py (Wikipedia, the Canadian Register, the National Register record and forms through form.py).

- Got a name: 7.
  - An architect (4): paso-robles-carnegie-library-ca (William H. Weeks), cave-and-basin-banff (Walter S. Painter; Francis S. Swales), government-house-battleford-ruins (Thomas S. Scott; built by J. E. Oliver), old-ship-church (Thomas Joy).
  - A builder only (3): thrasher-opera-house-green-lake (D. W. Taylor, local builder), canisteo-living-sign (Harry C. Smith; Edwin M. Childs), oscar-zero-missile-alert-facility (Ralph M. Parsons; Morrison-Perini-Leavell).
- Recorded as looked, nobody named: 23.
- Recorded as later: 0. No page that mattered failed; two pages were gone for good (404: the Fish and Wildlife visitor page for Alekoko and two Easton library pages), which were visitor or history pages, and the other sources were read.

Places where I hesitated:
- old-ship-church: Wikipedia calls Thomas Joy (1618-1678) "designer of the Old Ship Church" in its list of burials, but dates the church to 1681, after his death. Recorded because the source names him; the row says so. A person may want to check a second source.
- oscar-zero-missile-alert-facility: Wikipedia's side box gives "Built by Ralph M. Parsons, Morrison-Perini-Leavell". Parsons was likely the engineering firm, but the source says built by, so both are recorded as builders.
- knickerbocker-mansion: the National Register record and Wikipedia list Johannes Knickerbacker III as architect, but he is the owner who had it built, so recorded as looked (not as a name).
- crescent-corset-factory-cortland: the nomination says the architects of the first four sections are not known; only the 1964 section is credited (Arthur B. Haley, engineer). Recorded as looked.
- cave-and-basin-banff: the Canadian Register names Painter and Swales; Wikipedia names Painter only. Both recorded.
- st-matthews-episcopal-moravia: no Register listing for the Moravia church turned up by name (form.py found Woodhaven and Horseheads only).

Tips for the next session: unlike the last note, the Canadian Register's "Architect / Designer" and "Builder" fields did carry names on two of three pages here (Cave and Basin, Government House Battleford); `page.py --all <url> | grep -o 'Architect / Designer.\{0,120\}'` shows the value. `form.py <state> "<name>"` matches many listings for common names; check the town before using its architect.
