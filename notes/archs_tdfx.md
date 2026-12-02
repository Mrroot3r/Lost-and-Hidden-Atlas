# Architects run, December 2, 2026 (archs_tdfx)

Scheduled architects job (job 11). `archs.py next 30` handed out 30 places; the write-up of none of them named anybody, so every place's own sources were read with page.py, twelve National Register listings with form.py, and five Canadian Register pages for their Architect / Designer and Builder fields. 29 places were recorded; one was left alone because none of its sources would open.

- Got a name: 8.
  - An architect (5): alexandria-carnegie-library-mn (Henry A. Foeller; built by H. W. Hinkley), marshalltown-carnegie-library-ia (Patton & Miller; built by J. F. Atkinson), kilbourn-carnegie-library (Claude & Starck), liberty-hall-lamoni (Thomas Jacobs), castle-gould-hempstead-house (August Allen).
  - A builder only (3): lancaster-mills (William F. Merrifield), elsinore-sugar-factory-ut (E.H. Dyer & Sons), kaslo-masonic-hall (D.C. McGregor).
- Recorded as looked, nobody named: 21 (ashintully, old-military-hospital-stjohns, fort-walla-walla-historic-district, elk-city-carnegie-library-ok, mancelona-carnegie-library, fort-fred-steele, annandale-rear-range-light, gold-hill-mines-park, kate-mullany-house, knox-dam-victoria-cross, lexington-carnegie-library-ne, mesier-homestead-wappingers, shaifer-house, indiana-territorial-capitol-vincennes, heywood-wakefield, pittsboro-presbyterian-church, mohasco-power-house, binghamton-dlw-station, inverarden-house-cornwall, utica-fire-and-city-hall, malone-freight-depot).
- Not recorded: hotel-symmes-aylmer. Its Wikipedia page answered 404 and historicplaces.ca reset the connection from the shell for that page; the next session may reach the Canadian Register page another way.

Places where I hesitated:
- castle-gould-hempstead-house: the only name is the Park Service record's "Allen, August et al." (Wikipedia's summary box copies it). It is recorded as written, "August Allen"; the record's short form may stand for a fuller first name, and "et al." means others whom no page read names. A source that names the estate's architects in full would settle it.
- lancaster-mills: the Register nomination calls the contractor William F. Merrifield (1807-1895), Wikipedia "William T. Merrifield". The form's spelling is used and the row gives both. The form's Architect/Builder line also lists Hoadley, Thissell, Richmond and Lockwood, Greene & Co. without saying what each built; they are left out.
- elsinore-sugar-factory-ut: the Park Service record puts E.H. Dyer & Sons under architect, Wikipedia says "built by". Recorded as builder.
- kaslo-masonic-hall: the Canadian Register's Builder field is D.C. McGregor, but its text ties him to the second story added in 1897; who built the ground floor of 1894 is not said. The row says so.
- knox-dam-victoria-cross: the landowner Donald (Daniel) MacKenzie, a contractor, built the first dam after 1901, but no source says who built the concrete dam and power plant whose remains are there now, and he was also the owner, so nobody is recorded.
- ashintully: the Marble Palace was built by its owner, Robb de Peyster Tytus, and the gardens designed by the later owner, John S. McLennan Jr.; owners are not names, so nobody is recorded.
- malone-freight-depot: Wikipedia says "Built by Northern Railroad", the company that owned it; not recorded as a builder.

Not checked: archipediavm.upress.virginia.edu (Marshalltown) and nlc.nebraska.gov (Lexington) reset the connection from the shell; neither was needed for the answer recorded.

Tips for the next session: the Canadian Register (historicplaces.ca) has "Architect / Designer" and "Builder" fields near the end of each page; `page.py --all <address> | grep -o "Architect / Designer.\{0,120\}"` reads both in one line. Wikipedia's summary box gives the Register number as "No. 12345678" for form.py.
