# Architects run, December 2, 2026 (archs_yqtf)

Scheduled architects job (job 11). 30 places were handed out by `archs.py next 30` and all 30 were looked at. None of their write-ups named anybody, so every answer comes from the place's own sources, read with page.py and form.py (Wikipedia, the Canadian Register, Park Service records and forms, the Wisconsin Historical Society, the North Carolina district nomination).

- Got a name: 7.
  - An architect (6): muncie-carnegie-library (Wing and Mahurin), friends-hospital-pa (William Tuke; Addison Hutton), henderson-fire-station-municipal-building (E. G. Flanagan; built by Robert Bunn and S. S. Toler and Sons), darlington-carnegie-library (Claude and Starck), cathedral-immaculate-conception-fort-wayne (Julian Benoit), post-office-walla-walla (James Knox Taylor; built by Dieter-Wenzel Construction Company).
  - A builder only (1): cfj-park-carousel (Allan Herschell Company, the carousel's maker).
- Recorded as looked, nobody named: 23.

Places where I hesitated:
- friends-hospital-pa: the 1999 Register form lists Tuke, Scattergood and Hutton under Architect/Builder. Tuke designed the York Retreat that the 1817 building copied; Scattergood (the form's field says William, its text Thomas) only suggested a change to the plan, so he is left out; Hutton's 1871 remodelling is a design the form "attributes" to him. Kept because the form's own field names him; a stricter reader may want him off.
- henderson-fire-station-municipal-building: the district nomination names Flanagan as architect (also spelled Flannagan in the same form) and Robert Bunn as builder; the Park Service record of the 1978 listing puts Bunn under Architects. The row gives both versions.
- harmsworth-hall-grand-falls: the Canadian Register puts the Anglo-Newfoundland Development Company in its Architect/Designer field, but the text says the company (the paper company that owned the town) had it constructed. Recorded as looked, because the owner who had it built is not a name; a person may decide otherwise.
- cathedral-immaculate-conception-fort-wayne: the designer is the parish priest, Father Julian Benoit, as Wikipedia says.
- stanley-whitman-house: only the architects of the 1900s and 1934 restorations are named, not the builder of about 1720; recorded as looked.
- whittall-mills, henley-hotel-st-joe, squires-castle-willoughby-hills, moulin-seigneurial-pointe-du-lac: only the owner who had it built is named; recorded as looked.

Not checked: the Park Service form for the Pumpkin House (98000573) is not digitized; the Kansas Historical Society county list did not show the Lucy Hobbs Taylor listing.

Tips for the next session: on Canadian Register pages, the Architect / Designer and Builder fields are in the page text near the end (`page.py --all ... | grep -o "Architect / Designer\..\{0,120\}"`); all but one of the nine opened here read n/a.
