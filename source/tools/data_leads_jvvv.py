# December 12, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Five places added: Sheldon Library at St. Paul's School, Concord, New Hampshire; the Walnut Street Theater (Scoop
# Theatre), Louisville, Kentucky; Union United Methodist Church, Crown Heights, Brooklyn; St. Martin's Catholic Church and
# Grotto, Oelrichs, South Dakota; and the Old Tory Fort site on Kaaterskill High Peak in the Catskills.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]

BATCH={'key':'leads_jvvv','label':'Leads settled: a Flagg library, a Louisville vaudeville house, a Brooklyn church, a prairie grotto and a Tory fort','added':'2026-12-12 22:52'}

SPS=('St. Paul\'s School is a private boarding school on a large campus off Dunbarton Road, west of downtown Concord. '
     'OpenStreetMap marks a guest parking lot on Dunbarton Road. Look from the paths and respect the school\'s rules; '
     'no source read gives visiting hours for the grounds, and the building is for the school\'s students and staff.')

PLACES=[
N('sheldon-library-st-pauls-school-concord-nh','Sheldon Library, St. Paul\'s School','Concord','nhs','civic','standing',43.19230,-71.57718,'exact','view','walk','','1901',
  'The first library building of St. Paul\'s School, given by the Sheldon family in memory of William C. Sheldon, a trustee from 1877 to 1896, and designed by Ernest Flagg in the Beaux-Arts style. It stands where the Miller\'s Cottage, home of the boys\' first Sunday library, had been. The school\'s pages give it as opened in 1901 and as dedicated in 1902. It was the library until Ohrstrom Library opened in 1991, then held the admissions office for about 35 years; from the 2025-26 school year it is being returned to students for study and meetings.',
  look='A neoclassical building with a columned staircase at the entrance and a central rotunda under a domed ceiling, facing Library Pond; its portico, glassed in during its library days and opened up later, is being enclosed again for study. Seen from outside only; the walls\' material was not checked.',
  hook='Ernest Flagg\'s "Taj Mahal of the Western Hemisphere", as the boys called their library.',
  accn=SPS,
  links=[L('St. Paul\'s School: Sheldon\'s Renewal','https://sps.edu/about/strategic-plan/sheldons-renewal'),L('St. Paul\'s School: Fleischner Family Admissions Center','https://sps.edu/about/strategic-plan/fleischner-family-admissions-center'),W('St. Paul\'s School (New Hampshire)')],
  th=[43.19589,-71.57379],thn='Guest parking, Dunbarton Road',brick='?',
  arch='Ernest Flagg',archw='St. Paul\'s School, Sheldon\'s Renewal: "Ernest Flagg designed Sheldon in the Beaux-Arts style"'),

N('walnut-street-theater-louisville','Walnut Street Theater (Scoop Theatre)','Louisville','ky','civic','standing',38.25098,-85.75859,'exact','view','walk','','1910',
  'A vaudeville house that opened on Walnut Street (now Muhammad Ali Boulevard) on August 29, 1910, by Cinema Treasures. When it turned to films is given two ways: a 1913 trade-journal notice quoted by Cinema Treasures says it would shortly open as a picture house, while Wikipedia says it stayed vaudeville until 1930. It was later called the Ritz, the Drury Lane and, as a newsreel theater in the 1940s, the Scoop; James Graham Brown made it convention space in the early 1950s, and it was restored as offices in 2000 (Wikipedia\'s list of Louisville theatres). It may be an early work of John Eberson, which neither source confirms. Listed on the National Register in 1978.',
  look='A three-story front of five stone arches holding the windows of the upper two floors, with terracotta-colored brick between them, panels of colored tile or polychrome terracotta, big stone cornice brackets and a corbel table (the 1978 Register form). The form found the limestone ground floor covered with store fronts; Cinema Treasures says a later renovation brought the first-floor front back nearer its first design and added windows down the side for the offices. Interior not checked.',
  hook='A 1910 vaudeville house with a colored-tile front that became offices.',
  accn='Offices at 416 West Muhammad Ali Boulevard, between Fourth and Fifth Streets: look from the sidewalk. Downtown street and garage parking.',
  links=[L('National Register record 78001370','https://npgallery.nps.gov/AssetDetail/NRIS/78001370'),L('National Register nomination form (1978)','https://npgallery.nps.gov/GetAsset/71af263e-d5bc-4950-b235-3fe784ebc15b'),L('Cinema Treasures: Scoop Theatre','https://www.cinematreasures.org/theaters/16591'),W('List of theatres in Louisville, Kentucky')],
  brick='yes',bcol='red',conf='mixed'),

N('union-united-methodist-church-brooklyn','Union United Methodist Church (New York Avenue Methodist Church)','Brooklyn','nyc','worship','standing',40.67626,-73.94674,'exact','view','walk','','1889–1891',
  'Built from 1889 to 1891 as the New York Avenue Methodist Church for a wealthy congregation, to designs by J. C. Cady\'s firm, known for Romanesque Revival churches and the south wing of the American Museum of Natural History. The church, its Sunday school and parsonage run the length of the block on New York Avenue between Dean and Bergen Streets, in the Crown Heights North Historic District.',
  look='A massive Romanesque Revival group of red brick and sandstone in seven joined masses: entrance porch, vestibule, auditorium, tower, Sunday school, parlor and rectory, with little ornament and detailed brickwork. Inside (Brownstoner): a Hutchens organ chosen for the sanctuary and a round Sunday school room under a large stained glass dome. Service times not checked.',
  hook='A Methodist fortress a block long, by the architect of the old Metropolitan Opera House.',
  accn='An active church at 121 New York Avenue: look from the sidewalk. Street parking only.',
  links=[L('Historic Districts Council, Six to Celebrate: Union United Methodist Church, School and Parsonage','https://6tocelebrate.org/site/union-united-methodist-church-school-and-parsonage/'),L('Brownstoner, Building of the Day: 121 New York Avenue','https://www.brownstoner.com/brooklyn-life/building-of-the-day-121-new-york-avenue/')],
  brick='yes',bcol='red',
  arch='J.C. Cady & Co.',archw='Historic Districts Council, Six to Celebrate: "Josiah C. Cady & Co., 1889-91"; Brownstoner names the architect as Josiah Cleveland Cady'),

N('st-martins-church-grotto-oelrichs','St. Martin\'s Catholic Church and Grotto','Oelrichs','sd','worship','standing',43.18003,-103.23139,'site','view','drive','','1885; church 1907; grotto c. 1933',
  'A store built in 1885 that was made into Oelrichs\'s Catholic church in 1907, when the entry and bell tower were added, with a rectory of 1925 behind it. About 1933 Father Gerhard Stakemeir had a grotto to the Virgin Mary built between the two of rock, fossils, petrified moss and wood brought from Wind Cave, some forty miles north (Wikipedia gives 1932 to 1934 and names the parishioner Nick Bogner as his helper). The church closed in 1999 and was sold to a private owner, who meant to live in the rectory and keep the church and grotto as they were (the Register nomination).',
  look='A plain one-story church on a stone foundation with aluminum siding, a metal roof and its 1907 bell tower and entry; the rectory and a small privy stand behind it, the grotto between them. Condition since the 2005 listing not checked, and the grotto may not be visible from the street.',
  hook='A frontier store turned church, with a priest\'s rock grotto out back.',
  accn='Private property at 612 Main Street: look from the street only. Street parking.',
  links=[L('National Register record 03000764','https://npgallery.nps.gov/AssetDetail/NRIS/03000764'),L('National Register nomination (text)','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/03000764_text'),W('St. Martin\'s Catholic Church and Grotto'),L('South Dakota Public Broadcasting: grottos of South Dakota','https://www.sdpb.org/blogs/arts-and-culture/grottos-of-south-dakota')],
  brick='no',bcol='none',conf='mixed'),

N('old-tory-fort-kaaterskill-high-peak','Old Tory Fort site','Haines Falls','cat','fort','traces',42.16730,-74.08869,'site','public','hike','forts','1770s–1780s',
  'A legendary camp of Loyalists and their Indian allies under Joseph Brant during the Revolution, high on Kaaterskill High Peak above Tory Swamp. The 1884 Beers history of Greene County describes a small stone fort built against the slope with a log stockade, and says its remains could still be seen; a note on a 1976 survey map calls it a holding station for prisoners on the way to Fort Niagara. No account from the Revolution itself has come to light, so the story rests on later tradition.',
  look='Very little: the 1976 survey note describes a depression in the ground with the remains of a stone wall or rampart on its east side, beside the stream at the west edge of Tory Swamp, and a 2018 visit found it just so, a place of tumbled stones in the woods that looks like many others. Two survey marks set in rocks near a maple were still there in 2018.',
  hook='A Tory hideout from the Revolution, now a ring of stones in a Catskill swamp.',
  accn='In the Kaaterskill Wild Forest, state Forest Preserve land managed by the New York State Department of Environmental Conservation (federal land map). There is no marked trail to the spot: Catskill Mountaineer describes reaching it from the DEC parking lot by the snowmobile trail round Kaaterskill High Peak and then off trail on the north side, about 70 per cent bushwhacking in all. Map, compass and experience needed. Forest Preserve rules not checked.',
  links=[L('John P. O\'Grady, Landmarks Revisited: Old Tory Fort (2018)','https://www.tuckabold.com/landmarks-revisited/old-tory-fort/'),L('Catskill Mountaineer: Kaaterskill High Peak and Roundtop','https://catskillmountaineer.com/KM-KHP-RT.html')],
  th=[42.171417,-74.1137],thn='DEC parking lot (Catskill Mountaineer)',brick='no',conf='mixed'),
]

PIN_NOTES={
 'sheldon-library-st-pauls-school-concord-nh':'OpenStreetMap\'s building named Sheldon on Library Road; looked at on the aerial.',
 'walnut-street-theater-louisville':'Address lookup of 416 West Muhammad Ali Boulevard (the Register gives 416 W. Walnut St.), close to the Register list point; looked at on the aerial.',
 'union-united-methodist-church-brooklyn':'Address lookup of 121 New York Avenue, moved 16 m east off the street onto the church roof seen on the aerial.',
 'st-martins-church-grotto-oelrichs':'The point Wikipedia gives for the listing, at a street corner on Main Street in Oelrichs; the aerial shows small buildings round the corner and did not settle which is the church.',
 'old-tory-fort-kaaterskill-high-peak':'OpenStreetMap\'s mapped ruin named Tory Fort; the woods hide it on the aerial, so the pin marks the site as mapped and is not confirmed on the ground.',
}
