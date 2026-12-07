# December 7, 2026: six places from the leads queue (a scheduled leads session). Each began as a lead: a row in the
# leads list or in an earlier session's note; the lead is a tip only. Every fact below comes from the sources linked on
# each place: the North Carolina Architects and Builders entry, WLOS and Mountain Xpress (the George Vanderbilt Hotel);
# the Canadian Register of Historic Places and the Moose Jaw Cultural Centre's own page (three Moose Jaw places);
# Wikipedia and the National Register record (the old Riverhead post office); Wikipedia and Grey Sauble Conservation's
# 2023 management plan for Inglis Falls Conservation Area (the Inglis Falls mill ruins). Red brick for the Vanderbilt
# Hotel is from the Commons photograph chosen for it (a red brick tower with stone trim); the others say '?'. Pins are address points, the Wikipedia point and the conservation area's lot, each
# looked at on the aerial.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
def HP(t,i): return ['Canadian Register of Historic Places: '+t,'https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=%d'%i]

BATCH={'key':'leads_mwcq','label':'Leads settled December 7, 2026','added':'2026-12-07 08:52'}

PLACES=[
N('george-vanderbilt-hotel-asheville','George Vanderbilt Hotel (Vanderbilt Apartments)','Asheville','nc','hotel','standing',35.59697,-82.55513,'exact','view','drive','','1924–present',
  "A downtown hotel that opened on July 24, 1924, raised partly by a stock campaign of the Citizens Hotel Corporation, which sold $100 shares to local people; construction was put at about $1 million. It ran as a hotel for over 40 years and in 1969 was turned into the Vanderbilt Apartments, low-income housing for older people. North Carolina Architects and Builders gives the design to William Lee Stoddart and lists the building as altered.",
  look="The 1924 hotel block on Haywood Street, now apartments. In 2023 the owners planned new interiors for all 123 units, with work on the parking lot, sidewalks and building systems (WLOS). Interior not checked; the original lobby is not described by any source read here.",
  hook='A 1924 hotel the town bought shares in, still lived in a century on.',
  accn='Private apartments for older residents at 75 Haywood Street, downtown Asheville. Look from the street; do not go in. Street and garage parking downtown.',
  links=[L('North Carolina Architects and Builders: George Vanderbilt Hotel','https://ncarchitects.lib.ncsu.edu/buildings/B001653'),
         L('WLOS (2023): Historic Vanderbilt Apartments set for transformation','https://abcnews4.com/news/nation-world/historic-vanderbilt-apartments-set-for-transformation-ahead-of-100th-anniversary'),
         L('Mountain Xpress: the hotel\'s opening','https://mountainx.com/?p=757103')],
  conf='',brick='yes',bcol='red',th=None,thn=None,hours='',
  arch='William Lee Stoddart',archw='North Carolina Architects and Builders, George Vanderbilt Hotel: William Lee Stoddart, architect; the Pack Memorial Library holds his plumbing and electrical plans for it'),
N('capitol-theatre-moose-jaw','Former Capitol Theatre (Mae Wilson Theatre), Moose Jaw','Moose Jaw','sk','civic','standing',50.39209,-105.53438,'exact','open','drive','','1913–1916',
  "Begun as a Monarch Theatre, its building was stopped by the First World War; the Allen Theatre Company took it over, changed the design and opened it in 1916, then the largest theatre in Saskatchewan. It took the name The Capitol in 1922 and showed films and travelling stage shows for the Famous Players chain, with sound pictures from 1929. Famous Players sold it in 1982; it was a three-screen cinema from 1983 to 2001 and reopened in 2003 as part of the Moose Jaw Cultural Centre.",
  look="A two-storey brick-clad concrete front by James C. Teague, faced in T-P Moka brick from the Claybank works laid in patterns of different tones, with a cornice, pilasters, a dated parapet sign, a replica steel canopy and vertical sign. Inside, the register describes plaster reliefs of cherubs, masks and Allen Theatre crests in the auditorium and a vaulted, painted plaster ceiling in the foyer. It is the Mae Wilson Theatre of the Cultural Centre.",
  hook='Saskatchewan\'s biggest theatre of 1916, plaster cherubs and all, still putting on shows.',
  accn='The Moose Jaw Cultural Centre, 217 Main Street North, home of the Mae Wilson Theatre; the way in is a ticket to a show (its own page lists events and sells tickets). No opening hours were given on its page. Street parking on Main Street.',
  links=[HP('Former Capitol 3 Theatre, Moose Jaw',6462),L('Moose Jaw Cultural Centre (events and tickets)','https://www.moosejawculture.ca/'),
         L('Government of Saskatchewan (2004): Moose Jaw Cultural Centre opening','https://www.saskatchewan.ca/government/news-and-media/2004/june/19/moose-jaw-cultural-centre-opening')],
  conf='',brick='?',th=None,thn=None,hours='?',
  arch='James C. Teague',archw='Canadian Register of Historic Places: architect James C. Teague designed the building'),
N('moose-jaw-fire-hall','Moose Jaw Fire Hall','Moose Jaw','sk','civic','standing',50.39265,-105.53826,'exact','view','drive','','1909–1979',
  "One of Moose Jaw's first fire halls. The city commissioned it from the Brandon architect W. A. Elliott in 1908; it was begun and finished in 1909 at a cost of $35,000, and housed the engines and the newly hired full-time firemen. It stayed a fire hall until 1979 and was designated a municipal heritage property in 1982; the register gives its present use as a multiple dwelling.",
  look="A two-and-a-half-storey Georgian Revival brick hall with a hip roof and dormers, symmetrical engine doors and windows, and a tall hose-drying tower with quoins, a pyramidal roof and a flagpole. Interior not checked.",
  hook='A 1909 fire hall with its hose tower, now homes.',
  accn='136 Fairford Street West, Moose Jaw. Private: the register lists it as dwellings. Look from the street.',
  links=[HP('Moose Jaw Fire Hall',2673)],
  conf='',brick='?',th=None,thn=None,hours='',
  arch='W. A. Elliott',archw='Canadian Register of Historic Places: the City commissioned W.A. Elliot (Elliott, W.A. in the register\'s architect field), a Brandon architect, in 1908'),
N('moose-jaw-cnr-station','Canadian National Railway Station, Moose Jaw','Moose Jaw','sk','rail','standing',50.39440,-105.52617,'exact','view','drive','','1919',
  "Built in 1919 to a design by the Winnipeg architect John Schofield, who later became the Canadian National's chief architect. It challenged the Canadian Pacific's monopoly in the town and was among the first stations the new Canadian National built after it took over the Grand Trunk Pacific and the Canadian Northern. The city designated it a municipal heritage property in 2002; the register gives its present use as offices.",
  look="A symmetrical Beaux-Arts station of Claybank brick and Tyndall stone: a two-storey central block between matching one-storey wings, with evenly spaced windows and freight doors and little ornament. The register names a central staircase and the original door and window detailing inside. Interior not checked.",
  hook='The other railway\'s station, a few blocks from the CPR\'s.',
  accn='341 Stadacona Street East, Moose Jaw, beside the CN line. Offices: look from the street, and keep off the railway.',
  links=[HP('Canadian National Railway Station, Moose Jaw',1526),W('List of historic places in Moose Jaw')],
  conf='',brick='?',th=None,thn=None,hours='',
  arch='John Schofield',archw='Canadian Register of Historic Places: built and designed in 1919 by Winnipeg architect John Schoefield (so spelled there), who became CN\'s Chief Architect in 1942'),
N('riverhead-old-post-office','Old Riverhead Post Office','Riverhead','nyc','civic','standing',40.91833,-72.66389,'site','view','drive','','1935',
  "A Depression-era public works post office in a simplified Colonial Revival style, designed under Louis A. Simon, Supervising Architect of the Treasury. The town historian gives the land as bought in 1932 and the building as put up in 1935 and dedicated that November. It was listed on the National Register in 1989; the post office has since moved to West Main Street, and the old building holds professional offices.",
  look="The 1935 post office building at 23 West Second Street, now offices. Interior not checked.",
  hook='',
  accn='Private offices at 23 West Second Street, Riverhead. Look from the street. Downtown street parking.',
  links=[W('United States Post Office (Riverhead, New York)'),L('National Register record 88002424','https://npgallery.nps.gov/AssetDetail/NRIS/88002424')],
  conf='',brick='?',th=None,thn=None,hours='',
  arch='Louis A. Simon',archw='Wikipedia and the National Register record: designed by Louis A. Simon, Supervising Architect of the Treasury Department'),
N('inglis-falls-mill-ruins','Inglis Falls mill ruins','Owen Sound (Georgian Bluffs)','on','industry','ruins',44.52639,-80.93417,'site','public','walk','','1845–1945',
  "Peter Inglis, a Scottish millwright, bought the land at the falls in 1845 and built a flour mill at the brink, run by a wooden dam, flume and water wheel; in 1862 it was replaced by a four-storey mill. The family also ran a woollen mill (burned 1885 and 1901) and sawmills. The city of Owen Sound took the property in 1932, and the mill ran under Emil Henkel until a fire badly damaged it in 1945. Since 1960 the land has been a conservation area.",
  look="Wikipedia says the area still holds a ruined mill below the falls, millstones and a stone family home; the conservation authority's plan describes the dam, a historic mill storage building, and the ruins of the Rockford water filtration plant built 1910 to 1912 just south of the falls. The two-storey Inglis house on Inglis Falls Road is a private home.",
  hook='A Scottish millwright\'s flour mill at the lip of an 18 m waterfall.',
  accn='Inglis Falls Conservation Area, owned by Grey Sauble Conservation, off Inglis Falls Road south of Owen Sound. The main lot at the falls is small (about 27 spaces) and has a parking fee; do not park on Inglis Falls Road or Grey Road 18 or in neighbours\' driveways. Swimming is not allowed. Hours not checked.',
  links=[W('Inglis Falls'),L('Grey Sauble Conservation: Inglis Falls Conservation Area management plan (2023)','https://www.greysauble.on.ca/wp-content/uploads/2023/12/IFCA_MP_2023_FINAL.pdf'),
         L('Grey Sauble Conservation: Inglis Falls','https://greysauble.on.ca/inglis-falls/')],
  conf='',brick='?',th=[44.52592,-80.93442],thn='Inglis Falls Conservation Area lot, Falls Road',hours=''),
]

PIN_NOTES={
 'george-vanderbilt-hotel-asheville':'Address point for 75 Haywood Street.',
 'capitol-theatre-moose-jaw':'Address point for 217 Main Street North.',
 'moose-jaw-fire-hall':'Address point for 136 Fairford Street West.',
 'moose-jaw-cnr-station':'Address point for 341 Stadacona Street East.',
 'riverhead-old-post-office':'Wikipedia point for 23 West Second Street.',
 'inglis-falls-mill-ruins':'Wikipedia point for the falls; the mill stood at the brink. The parking point is the lot OpenStreetMap maps on Falls Road.',
}
