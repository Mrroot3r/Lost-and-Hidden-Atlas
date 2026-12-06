# December 6, 2026: five places taken from the leads queue, each checked in sources opened for this batch: the National
# Register record and form for Hastings High School (06000502), with two 2026 news reports on its present use; the
# Register form for the Cedars of Lebanon State Park Historic District (95001274) and the state park's own pages; Wikipedia,
# the AIA Tampa Bay architecture tour and the venue's own page for the Ritz Ybor (once the Rivoli Theatre); Legends of
# America and New Mexico Ghost Towns for the Brown Store at White Oaks; the Register record and the North Carolina copy of
# the form (VN0013) for Zollicoffer's Law Office. Nothing comes from a video.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]

BATCH={'key':'leads_xtxn','label':'Leads: a Florida school, a WPA park lodge, an Ybor City theatre, a ghost-town store and a law office','added':'2026-12-06 16:51'}

PLACES=[
N('hastings-high-school-fl','Hastings High School','Hastings','fl','civic','standing',29.71169,-81.50881,'site','view','drive','','1924–1985',
  "A Mediterranean Revival school of hollow tile and brick under shell stucco, designed by the St. Augustine architect Frederick A. Henderich and built by the O. P. Woodcock company of Jacksonville. Work began in May 1924; the Register form says the builder finished it in December 1924 and, in its summary, that it was completed in 1925. It was the town's high school until 1985. Saved from the wreckers in 1993 by an alumni foundation, it held the town offices and a county library branch; in 2026 the library moved to a new building, and the old school is being made over as a campus of First Coast Technical College.",
  look="A long two-storey building with tiled hip roofs, loggias round courtyards, arched windows with cast-stone trim, carved rafter ends and an arched main entrance with wrought-iron lamps; the form counts 236 windows and a 650-seat auditorium. Interior not checked: the building was under renovation in 2026.",
  hook="A 1924 Mediterranean Revival school, saved from the wrecking ball by its alumni.",
  accn="At 6195 South Main Street (County Road 13) at the south end of Hastings, owned by the public (the school board deeded it to the town in 1993; St. Johns County is renovating it, News4Jax, January 2026). Look from the street; it was a construction site in 2026 and the opening date of the college campus was not set.",
  links=[L('National Register record: Hastings High School','https://npgallery.nps.gov/AssetDetail/NRIS/06000502'),
         L('National Register nomination form','https://npgallery.nps.gov/GetAsset/3666dfa6-f9b5-40b4-a9f6-66bd7c4d0426'),
         W('Hastings High School (Florida)'),
         L('News4Jax: Hastings High School becomes a workforce training hub (2026)','https://www.news4jax.com/news/local/2026/01/07/grand-old-lady-reborn-101yearold-hastings-high-school-becomes-new-workforce-training-hub'),
         L('Jacksonville Today: new Hastings library opens (2026)','https://jaxtoday.org/2026/11/13/new-hastings-library-branch/')],
  conf='mixed',brick='no',bcol='maybe',hours='',
  arch='Frederick A. Henderich',builder='O. P. Woodcock Construction Company',archw='National Register form: "St. Augustine architect Frederick A. Henderich prepared the plans and the O. P. Woodcock Construction Company of Jacksonville supervised its construction."',
  th=None,thn=None),
N('cedar-forest-lodge-cedars-of-lebanon','Cedar Forest Lodge and Jackson Cave overlooks (Cedars of Lebanon State Park)','Lebanon','tn','inst','standing',36.08574,-86.32415,'area','public','walk','','1937–1944',
  "The heart of the Lebanon Cedar Forest, a New Deal project on worn-out cedar farmland, built by local Works Progress Administration labour from limestone quarried nearby and cedar from the park. The park opened on September 25, 1937, with the laying of the lodge's cornerstone. Beside the lodge the WPA built two stone overlooks above Jackson Cave, trails and a bridge across the cave's hollow, and a stone storage building; the state added a pyramid-shaped stone fountain about 1944. Soldiers on manoeuvres used the lodge and the cave in 1943 and 1944.",
  look="A rustic lodge of rough limestone with cedar-log gables, cedar doors and a big limestone fireplace with an old millstone above the mantel; a block at the east corner reads \"Cedar Forest Lodge 1937\" (Register form). Round the cave hollow are the two stone overlooks with log-posted cedar roofs and the trails between them. The lodge itself is a hall rented for gatherings, March 1 to December 15 (state park venues page); inside not checked otherwise.",
  hook="A WPA lodge of 1937 on a cliff above a cave, built of the park's own stone and cedar.",
  accn="Tennessee State Parks, Cedars of Lebanon State Park, off U.S. 231 about 10 miles south of Lebanon; entry is free. The park office and visitor centre are at 328 Cedar Forest Road, open 8 a.m. to 4:30 p.m. (park page). The park warns of deep sinkholes: stay on the marked trails. A cabin building project was under way from November 2026 to about February 2027.",
  links=[L('National Register record: Cedars of Lebanon State Park Historic District','https://npgallery.nps.gov/AssetDetail/NRIS/95001274'),
         L('National Register nomination form','https://npgallery.nps.gov/GetAsset/9ec49a43-aaec-496b-b253-31159855334d'),
         L('Tennessee State Parks: Cedars of Lebanon','https://tnstateparks.com/parks/cedars-of-lebanon'),
         L('Tennessee State Parks: Cedars of Lebanon venues','https://tnstateparks.com/parks/cedars-of-lebanon/venues'),
         W('Cedars of Lebanon State Park')],
  conf='',brick='no',bcol='none',hours='',
  builder='Works Progress Administration',archw='National Register form: the lodge, storage building, trails and overlooks were "all built by the Works Progress Administration in 1937".',
  stone='CEDAR FOREST LODGE 1937',stonew='Quoted in the National Register form (1993): a stone block at the foundation of the east corner of the gable "states \'Cedar Forest Lodge 1937.\'" The capitals and the line breaks are not known.',
  th=None,thn=None),
N('ritz-ybor-rivoli-theatre-tampa','The Ritz Ybor (Rivoli Theatre)','Tampa','fl','civic','standing',27.96016,-82.44276,'site','open','drive','','1917–',
  "Opened in 1917 in Ybor City as the Rivoli Theatre, a red brick building with a silent-film house on the ground floor and apartments above, serving the neighbourhood's Afro-Cuban community (Wikipedia). It was enlarged in 1931 and reopened as the Ritz. After a renovation of about $2 million it reopened on June 26, 2008, as an events and live-music venue.",
  look="The red brick theatre on East 7th Avenue in the Ybor City historic district. Inside are three rooms, one of them named the Rivoli Room (Wikipedia); interior fabric not checked.",
  hook="Ybor City's silent-movie house of 1917, now a music hall.",
  accn="A privately run events venue at 1503 East 7th Avenue, Ybor City. You go in for a show: door times and age limits are given for each show on the venue's own page. Otherwise look from the street.",
  links=[W('The Ritz Ybor'),
         L('AIA Tampa Bay: Ritz Theater (Rivoli Theater)','https://tourtampabayarchitecture.com/?p=533'),
         L('The Ritz Ybor (venue page)','https://www.theritzybor.com/')],
  conf='',brick='yes',bcol='red',hours='Open for shows only: door times and age limits listed for each show',
  th=None,thn=None),
N('brown-store-white-oaks-nm','Brown Store building','White Oaks','nm','civic','standing',33.74991,-105.73766,'site','view','drive','','1893',
  "A store of 1893 in the gold camp of White Oaks (Legends of America). Over the years it held a dry goods store, a school, the post office, a general store, a dentist's office, rooms to rent, meetings and dances (New Mexico Ghost Towns; Legends of America).",
  look="A two-storey building whose stone sides were quarried near White Oaks; its original brick front has been replaced by tin and painted (New Mexico Ghost Towns). Interior not checked.",
  hook="A ghost-town store that was also school, post office and dance hall.",
  accn="On the main road through White Oaks (County Road A044), about 3 miles off U.S. 54 on State Road 349 north-east of Carrizozo. Who owns it was not found: look from the road and do not enter.",
  links=[L('Legends of America: White Oaks','https://www.legendsofamerica.com/nm-whiteoaks/'),
         L('New Mexico Ghost Towns: White Oaks','https://newmexicoghosttowns.net/white-oaks-nm'),
         L('National Register record: White Oaks Historic District','https://npgallery.nps.gov/AssetDetail/NRIS/70000403')],
  conf='',brick='no',hours='',
  th=None,thn=None),
N('zollicoffers-law-office-henderson','Zollicoffer\'s Law Office','Henderson','nc','civic','standing',36.32811,-78.40161,'exact','view','drive','','1887',
  "A small two-storey brick law office in restrained Italianate style, built about 1887 on Garnett Street for A. C. Zollicoffer, a Henderson lawyer and later state senator, on a lot cleared by the great fire of 1885 that burned much of the street. The Register form of 1978 called it one of the few Victorian commercial buildings left intact on the main street; it was then still owned and used by the Zollicoffer family's law firm.",
  look="Two bays wide and two deep, with shallow segmental-arched windows (nine-over-nine sash) under brick arches, and brick pilaster strips that rise to the cornice to frame a recessed panel on the front. The interior, two rooms, had been thoroughly remodelled by 1978 (Register form).",
  hook="A law office of 1887 built on the ashes of Henderson's great fire.",
  accn="At 215 North Garnett Street, in the Henderson business district; a private office (in 1978 owned by the Zollicoffer family). Look from the street.",
  links=[L('National Register record: Zollicoffer\'s Law Office','https://npgallery.nps.gov/AssetDetail/NRIS/78001975'),
         L('National Register nomination form (North Carolina copy)','https://files.nc.gov/ncdcr/nr/VN0013.pdf'),
         W("Zollicoffer's Law Office")],
  conf='',brick='?',hours='',
  th=None,thn=None),
]

PIN_NOTES={
 'hastings-high-school-fl':'Address point for 6195 South Main Street (ArcGIS geocoder); on the aerial it falls on the large tile-roofed school with its courtyards.',
 'cedar-forest-lodge-cedars-of-lebanon':'A building mapped in OpenStreetMap close to Jackson Cave; on the aerial a small roof shows in the trees, and it was not confirmed as the lodge, so the pin marks only the area of the lodge, the cave and the picnic grounds.',
 'ritz-ybor-rivoli-theatre-tampa':'Wikipedia coordinate for the Ritz Ybor.',
 'brown-store-white-oaks-nm':'OpenStreetMap building named The Brown Store.',
 'zollicoffers-law-office-henderson':'Address point for 215 North Garnett Street (ArcGIS geocoder).',
}
