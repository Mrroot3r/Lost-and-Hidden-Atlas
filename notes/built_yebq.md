# Dates run, November 30, 2026 (built_yebq)

Scheduled dates job (job 10). `built.py next 25` handed out 25 places and all 25 were looked at. Each place's own sources were read with page.py (form.py for six National Register listings); ten web searches found one more source to open for six places (Pueblo, the Sunset branch, the Majestic, Oklahoma City, Keyhole Castle, Monon). Nothing was taken from a write-up, a place's years or memory.

- Got a date: 8.
  - first-presbyterian-pueblo: cornerstone October 1889, dedicated September 7, 1890 (History Colorado's State Register nomination, 5PE.489).
  - memorial-stadium-arch-terre-haute: ground broken October 1, 1922, dedicated May 4, 1925 (Wikipedia).
  - wisconsin-home-feeble-minded-chippewa-falls-wi: opened June 17, 1897 (the state marker, as HMdb gives it).
  - north-fort-worth-high-school: opened September 11, 1919 (the National Register form).
  - majestic-theatre-trinity-rep-providence: opened April 9, 1917 (Cinema Treasures).
  - san-francisco-sunset-carnegie-library-ca: opened March 25, 1918 (the San Francisco Public Library's history of the branch).
  - molokai-light-kalaupapa: completed 1909 (Wikipedia). A year only; the June 1908 start and the first lighting are in the note.
  - ponce-de-leon-inlet-light: completed 1887 (the National Historic Landmark form). A year only; the foundation's start and the first lighting are in the note.
- Recorded as looked, no date: 17 (st-peters-episcopal-harrisonville-mo, wakely-mountain-fire-tower, weston-methodist-church-mo, monon-carnegie-library, grassy-butte-post-office, caleb-pusey-house, chester-courthouse-1724, new-lancaster-general-store-ks, gouldings-trading-post-ut, central-high-school-okc, keyhole-castle, cold-brook-feed-mill, old-allegany-county-courthouse-angelica, gem-theater-18th-vine-kc, cornelius-muller-house-claverack, thomas-massey-house, newton-taber-marvin-farm). Their sources give a year only, or an approximate one.
- Marked "Seems impossible": one.
  - first-presbyterian-pueblo: built in 11 months, cold months December, January and February at the Pueblo airport station. It rests on History Colorado's State Register nomination for the church, which says "The cornerstone was laid in October 1889 with dedication ceremonies in September 1890" and, in its history, "The church was dedicated on September 7, 1890". I read both sentences a second time: both are about the present stone church at Tenth and Court (the nomination says the congregation had outgrown its earlier "little church" by 1889, and gives no cornerstone for that one). The record is left as the source has it.

Places where I hesitated:
- first-presbyterian-pueblo: the same nomination quotes a Pueblo Chieftain report of September 29, 1889, that the church was already "being built", so work on the ground began before the cornerstone; the source names no groundbreaking, so none is recorded and the clock starts at the cornerstone. It also quotes "Contract up May 30" (1890) from a trade paper. Both are in the note. The nomination's own sources are Chieftain articles; I did not read the newspaper itself.
- memorial-stadium-arch-terre-haute: Wikipedia's fact box gives the groundbreaking as October 1, 1922, but its text says "constructed in 1923-1924" and lists the stadium among venues completed in 1924. The two do not sit well together. I recorded the groundbreaking and the dedication as given and put the rest in the note; a person may want to check the 1922 date against a newspaper. The dates are the stadium's; the place is the arch that is left of it.
- wisconsin-home-feeble-minded-chippewa-falls-wi: the date is the institution's opening, not one building's. The Atlas's write-up says a National Register form gives June 16; I did not open that form, and say so in the note.
- majestic-theatre-trinity-rep-providence: the opening day comes from Cinema Treasures, a site its readers write, whose page cites the opening-day advertisement. The Register form gives no day.
- molokai-light-kalaupapa and ponce-de-leon-inlet-light: the finish is a bare year. I recorded them, as an earlier run did for a year tied to a named event, because each source says "completed" and gives a dated start and first lighting that are worth having in the note. "Construction began" (Molokai) and "construction began on the foundation" (Ponce) are not groundbreakings, so neither has a start and neither gets a build time.
- central-high-school-okc: the form and Wikipedia tell the story in some detail (a graduation in the unfinished auditorium on May 26, 1910; classes in the autumn; a formal opening "in the middle of the second term") but give no day for any finish, so it is recorded as looked, with that in the row.
- grassy-butte-post-office: the two sources give different years (1912 and 1914); both are in the row, no date recorded.

Tips for the next run:
- `tools/form.py <state> "<part of the name>"` finds a listing when the place gives no reference number.
- History Colorado keeps State Register nominations as PDFs (historycolorado.org/sites/default/files/media/documents/...); they quote the newspapers and page.py reads them.
- sfpl.org has a history page for each San Francisco branch with its opening day; the other Carnegie branches there will likely have one too.
- The Weston Historical Museum's churches page did not open with page.py.
