# Dates run, November 30, 2026 (built_ffwp)

Scheduled dates job (job 10). `built.py next 25` handed out 25 places and all 25 were looked at. Each place's own sources were read with page.py, eight National Register listings were looked up with form.py, and a web search found one more source to open for Detroit and for Dallas. Nothing was taken from a write-up, the place's years or memory.

- Got a date: 8.
  - detroit-public-library-main-carnegie: ground broken January 1915, cornerstone November 1917, dedicated June 3, 1921 (HistoricDetroit.org). The tool's build time: 3 years 7 months.
  - st-john-berchmans-cathedral-shreveport: cornerstone July 31, 1927, completed 1928 (Wikipedia). The tool's build time: under 2 years.
  - san-diego-trust-savings-bank-building: opened April 14, 1928 (Wikipedia).
  - magnolia-building-dallas: completed August 1922 (the National Register nomination, the Texas Historical Commission's copy).
  - ruby-falls-cavern-castle: opened December 30, 1929 (the National Register nomination).
  - pottsville-free-public-library: opened May 1, 1922 (the library's own history page).
  - mount-ayr-carnegie-library-ia: opened January 1, 1917 (Carnegie Libraries in Iowa Project).
  - asheville-masonic-temple: opened April 1915 (Wikipedia).
- Recorded as looked, no date: 17 (belmont-hotel-fountain-arts, first-presbyterian-church-kalamazoo, first-national-bank-davenport, connecticut-street-armory-buffalo, cedar-rapids-post-office-witwer-building, middleville-stone-arch-bridges, yorktown-heights-station, asa-packer-mansion, britannia-mill-3, riverview-carnegie-library-mn, first-christian-church-olathe-ks, bancroft-tower, first-universalist-church-elgin, rothschild-house-wa, stillwater-blockhouse, old-salem-county-courthouse, gridley-carnegie-library-ca).
- Marked "Seems impossible": none. Only Detroit and Shreveport have both a start and a finish, and neither is fast.

Places where I hesitated:
- Bare years. A source that gives only "built in 1900" or "completed in 1861" was recorded as looked, with the year in the row, as the job's prompt says. The run built_esvs recorded a bare year when it was tied to a named event; this run did so only for Shreveport's finish, because it stands beside a cornerstone with a day.
- st-john-berchmans-cathedral-shreveport: Wikipedia's text says the cornerstone was laid on 31 July 1927, and its summary box calls the same day the groundbreaking. The cornerstone is recorded and the box is in the note. "Finished by June 1928" is recorded as completed 1928, a year and no more; the consecration of 16 January 1929 is in the note.
- detroit-public-library-main-carnegie: HistoricDetroit.org says the library had been open since March 29, 1921; Wikipedia (and the Atlas's write-up) say March 21. The formal dedication, June 3, on which both agree, is the finish; both opening days are in the note.
- ruby-falls-cavern-castle: the date is the opening of the lower caverns, which the nomination says was held with speeches and dancing in the Cavern Castle; no source gives a day the Castle itself was finished. The nomination says the limestone came from the elevator shaft, drilled and blasted in 1928-1929; that is in the note and is not recorded as a start.
- asheville-masonic-temple: Wikipedia says "opened in April 1915" and, separately, that the building was accepted from the contractor on April 29, 1915. The month is recorded as opened; the acceptance day and the May 1913 contract are in the note. A contract is not a groundbreaking.
- san-diego-trust-savings-bank-building and magnolia-building-dallas: "construction began in 1927" and "begun in 1921" are not groundbreakings; they are in the notes only.
- mount-ayr-carnegie-library-ia: the Atlas's write-up says "dedicated on New Year's Day 1917"; the source's field is "Opening Date", so the kind recorded is opened.
- riverview-carnegie-library-mn: Placeography says construction began in 1916 and the library was completed and opened "in the summer of 1917"; Wikipedia's category says completed in 1916. A season is not a date, so it is recorded as looked with both versions in the row.
- cedar-rapids-post-office-witwer-building: the National Register form says the first building was completed in 1897 and remade to its present look in 1906; Wikipedia says completed in 1908. Years only, and of two different campaigns: recorded as looked.

Not checked: none of the eight dates was checked against a second source beyond what the rows say. Pages that would not open: the Unitarian Universalist Church of Elgin's history page (403), the Kalamazoo Public Library's page on First Presbyterian Church, and the Park Service's Asheville travel page for the Masonic Temple. The Register forms for the Belmont Hotel, the Connecticut Street Armory, the Elgin church and (at the Park Service) the Magnolia Building are not digitized.

Tips for the next session: for a Texas listing the Texas Historical Commission keeps the nomination at atlas.thc.texas.gov/NR/pdfs/<reference number>/<reference number>.pdf, and page.py reads it. HistoricDetroit.org gives groundbreaking, cornerstone and dedication for Detroit buildings where Wikipedia gives only the opening. The Carnegie Libraries in Iowa Project's pages have a "Cornerstone Date" field, often blank, and an "Opening Date" with a day.
