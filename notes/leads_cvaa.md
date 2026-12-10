# leads_cvaa: Leads: a 1926 fire lookout, a Peekskill hotel, Yale's oldest dormitory, a canal lockhouse at Point of Rocks, a Chattanooga Elks lodge and Lowell's Hildreth Building
state: Connecticut, Maryland, Massachusetts, New Mexico, New York, Tennessee
region: ctsw, md, midh, nm, nshore, tn
date: 2026-12-10
places: 6
file: data_leads_cvaa.py

## What this batch is
A scheduled leads run. Handed 16 leads from the queue (leadq.py next 16); all 16 settled: 6 added, 1 onmap, 2 gone,
1 dropped, 6 nosource, 0 later, 0 not reached. Added: Weed Lookout Tower (Forest Service page, Wikipedia), the Standard
House in Peekskill (Wikipedia, Register record), Farnam Hall at Yale (Lost New England, Buildings of New England),
Lock 28 and Lockhouse 28 at Point of Rocks (C&O Canal Trust, Park Service, HMdb marker), the 1907 Elks Lodge in
Chattanooga (Downtown Chattanooga district form of 2020, Chattanoogan.com 2015) and the Hildreth Building in Lowell
(City of Lowell, Merrimack-Middle Streets district form, Lost New England). Pages read with page.py, wiki_raw.py and
form.py; nothing from a video. Onmap: the Hartford Orphan Asylum's Children's Village. Gone: Forest Park High School's
1924 building in Baltimore (torn down 1981) and the old St. Joseph's Church in Los Angeles (burned 1983). Dropped:
Tunnelton's Big Tunnel (active CSX line, no lawful viewpoint named). Nosource: Hermitage building (Grand Rapids),
the old State Bank / Sutter Club building (Sacramento), Columbia Theatre (Columbia, Missouri), Worcester YWCA (present
building is 1961 International Style; old one too thin), Marshall State School (Missouri), and Old Main at the South
Dakota School for the Deaf (no source says whether it stands since the 2019 campus sale).
Not checked: anything on the ground; park or building hours (none of the six is acc open); present use of the
Chattanooga Elks Lodge; whether the Old Campus at Yale may be walked into. Weed Lookout's pin is the Wikipedia point,
marked area only: the tower could not be picked out on the aerial. Lockhouse 28's parking point is the Park Service lot
at Point of Rocks about a kilometre east; the Canal Trust says some parking is half a mile away, which was not found.
Farnam Hall's finish year differs (1870 Lost New England, 1871 Buildings of New England; conf mixed). The Hildreth
Building's address is 45 Merrimack Street to the city, 35 in the Register form. The Standard House is painted brick
(red in the photograph, but painted), recorded brick no / painted. Pictures: three chosen, three none.

Where I hesitated: Columbia Theatre (Cinema Treasures says the ground floor survived the 1929 fire; one reader-written
page was not enough); the Sacramento State Bank building (identified at 4th and J, fate not found; the West End there
was cleared, but no page said this building went); SD School for the Deaf (likely standing, but nothing read says so).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| California State Bank Building (old Sutter Club rooms) | Sacramento, CA (NW corner 4th and J) | Nacht & Lewis: opened 1890, Ione stone, Sutter Club on top three floors, Hemmings rooms of 1910 | Whether it stands (West End redevelopment cleared that area) |
| Columbia Theatre remnant | Columbia, MO, 1103 E. Broadway | Cinema Treasures: 1907 theatre, top two floors lost to fire 1929, ground floor kept | A second source and what stands today |

## Tips
- The Lockhouse 28 HMdb marker page gives a position in degrees and minutes; page.py --all prints it.
- photo_find.py look took five minutes for five places without a Commons login.
