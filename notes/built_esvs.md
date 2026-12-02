# Dates run, November 30, 2026 (built_esvs)

Scheduled dates job (job 10). `built.py next` handed out 37 places (25, then 12 more) and all 37 were looked at. Each place's own sources were read with page.py (and form.py for three National Register listings); no web search was needed and nothing was taken from a write-up, the place's years or memory.

- Got a date: 12.
  - independence-hall-philadelphia: ground broken 1733, completed 1753 (Wikipedia). Years only.
  - healy-hall-georgetown: ground broken April 1877 (Wikipedia); no finish with a month.
  - essex-county-hall-of-records-newark-nj: cornerstone 1926 (Wikipedia). A year only.
  - adas-israel-synagogue-dc: dedicated June 9, 1876 (Wikipedia).
  - biltmore-hotel-los-angeles: opened October 1, 1923 (Wikipedia).
  - chinook-carnegie-library-mt: opened January 1922 (Blaine County Journal).
  - fiske-hall-wichita-state: dedicated June 6, 1906 (KMUW; The Sunflower agrees on the month).
  - kankakee-state-hospital-il: opened September 4, 1879 (Wikipedia; Asylum Projects' version is in the note).
  - memorial-stadium-ksu: opened 1924, the east wing (Wikipedia); the first game of October 6, 1922 is in the note.
  - perry-carnegie-library-ok: completed May 21, 1910 (the library's own history).
  - st-augustine-water-works: completed March 1898 (the National Register nomination).
  - st-peters-episcopal-church-seward: consecrated April 1, 1906 (Wikipedia).
- Recorded as looked, no date: 25 (rocky-mount-mills, fort-elizabeth-paulaula, buxton-national-historic-site-museum, seattle-underground-pioneer-square, tivoli-building-cheyenne, buchanan-county-infirmary-stjo-mo, louisiana-carnegie-library-mo, arizona-state-hospital-administration-building-az, fifth-avenue-1819-troy, st-francis-street-methodist-mobile, columbus-college-va-sioux-falls, lightship-overfalls-lewes, bailey-hall-ku-lawrence-ks, mcculloch-house-pictou, ayer-public-library-delavan, griest-building-lancaster-pa, bethlehem-methodist-taylors-island, new-jersey-state-house, joseph-brown-house-providence, presque-isle-harbor-breakwater-light, columbus-carnegie-library-wi, city-hose-company-9-stjo-mo, west-lebanon-carnegie-library, alexander-mcnish-house-salem, old-akron-post-office-art-museum).
- Marked "Seems impossible": none. Only Independence Hall has both a start and a finish, twenty years apart.

Places where I hesitated:
- independence-hall-philadelphia, essex-county-hall-of-records-newark-nj, memorial-stadium-ksu: the sources give years only. I recorded them because each year is tied to a named event (ground broken, cornerstone, the east wing opening), which is more than "built in 1905"; the run before this one (built_qhnb) recorded every bare year as looked. None of the three can be called fast from a bare year. If bare years are not wanted, these three rows are the ones to turn into "looked".
- independence-hall-philadelphia: Wikipedia says ground was broken "soon after" the assembly's decision of August 14, 1733, so only the year is recorded; the same article also says "built between 1732 and 1753". Both are in the row.
- perry-carnegie-library-ok: the date is the day the building committee "accepted construction of the building", recorded as completed. The same page says the library was constructed in 1909.
- kankakee-state-hospital-il: the date is the hospital's opening, not one building's; the place is the whole campus.
- healy-hall-georgetown: ground was broken "on the foundation" in April 1877. No finish is recorded: Wikipedia gives only "1877 to 1879", and says Gaston Hall inside was not completed until 1909.
- st-augustine-water-works: "construction was delayed until the fall of 1897" is not a groundbreaking, so it is in the note only.
- lightship-overfalls-lewes: a ship. Wikipedia gives a launch (June 4, 1938) and a commissioning (September 11, 1938); neither is one of the tool's kinds of finish, so it is recorded as looked with both dates in the row.
- arizona-state-hospital-administration-building-az: the "finished by July 1886" in the Atlas's write-up is the first asylum building, not the 1912 Administration Building the place is about; nothing recorded.
- memorial-stadium-ksu: Wikipedia says the east stands were "completed two years later" than 1922 and, separately, that the east wing "opened for the 1924 season"; the year is taken from the second sentence, not worked out from the first.

Not checked: none of these dates was checked against a second source beyond what the rows say; the Kansas Historical Society's register page for Bailey Hall and the tour's page for the Seattle Underground were not read.

Tips for the next session: `page.py --all` stops at 12,000 characters unless given `-n 400000`; a long Wikipedia article or a Register form needs that to show the sentence round a match. Wikipedia's Carnegie-library and small-church articles almost never give more than a year; a place's own history page (Perry) and a Register nomination with newspaper footnotes (St. Augustine) were the ones with days.
