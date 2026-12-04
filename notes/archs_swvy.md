# Architects run, December 4, 2026 (archs_swvy)

Scheduled architects job (job 11). 30 places were handed out by `archs.py next 30` and all 30 were looked at. None of the 30 had a write-up that named anybody, so every row comes from the place's own sources read with page.py (Wikipedia, the Park Service's National Register records and forms through form.py, the Canadian Register, Clio, Cinema Treasures, St. Louis City Talk, the Tennessee Historical Commission's nomination, society and park pages).

- Got a name: 9.
  - An architect (7): lincoln-heights-carnegie-library-ca (Lester H. Hibbard; H. B. Cody), woodland-carnegie-library-ca (Dodge & Dolliver; W. H. Weeks for the later wing; built by William Henry Curson), soldiers-sailors-monument-east-rock (Moffit & Doyle), fire-house-no-2-billings (Curtis E. Ohme, from the Register record), st-louis-carpenter-carnegie-library-mo (Trueblood & Graf), center-theatre-woodbourne (Abraham H. Okun; Jacob Bernard Sacks), guard-island-light-ketchikan (J. T. Elliot, from the Register record).
  - A builder only (2): wpa-beach-house-gardner-lake (Works Progress Administration; the form gives the architect/builder as unknown), ow-bridge-big-south-fork (Nashville Bridge Company).
- Recorded as looked, nobody named: 21.
- Recorded as later: 0. One page refused (Living New Deal, 403, for the Gardner beach house), but the Register form answered the question, so no place was left open.

Places where I hesitated:
- soldiers-sailors-monument-east-rock: Wikipedia spells the firm "Moffit & Doyle" (John M. Moffit and the sculptor Alexander Doyle); kept as the source spells it. Other sources may spell it "Moffitt".
- st-louis-carpenter-carnegie-library-mo: the source names "the W.T. Trueblood and Hugo K. Graf Architectural Firm"; recorded as the firm, "Trueblood & Graf".
- guard-island-light-ketchikan: the Register record names J. T. Elliot without saying whether for the 1904 light or the 1924 rebuild; the form itself was not read.
- woodland-carnegie-library-ca: W. H. Weeks designed only the later west wing; kept beside Dodge & Dolliver because the source says so.
- ow-bridge-big-south-fork: the nomination says the Nashville Bridge Company constructed the truss "sometime between 1847 and 1900" and it was installed second hand in 1915; recorded as builder only, as the source gives it.
- wpa-beach-house-gardner-lake: the form's Architect/Builder line says unknown, but its text says the building was part of the WPA lake project built by transient laborers; the WPA is recorded as builder.
- fort-decker-port-jervis and guy-park-manor: the sources name only owners who had them built (Frederick Haynes and Martinus Decker; Guy Johnson), which the rules do not count, so recorded as looked.

Not checked: the Guard Island and Fire House No. 2 nomination forms beyond the Park Service's record line.

Tips for the next session: the Canadian Register again gave "n/a" for architect and builder on both pages opened (15903, 3111). Wikipedia pages give their Register reference number in the infobox; grep for "reference number" in `page.py --all` output to feed `form.py`.
