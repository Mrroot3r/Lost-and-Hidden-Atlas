# December 9, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Three places added: Immanuel Baptist Church (now Williston-Immanuel United Church), Portland, Maine;
# Clinton's Drug Store building, Independence, Missouri; the Howell-Hinchman Tannery, Middletown, New York.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]

BATCH={'key':'leads_qyeq','label':'Leads settled: a Portland church, Truman\'s first workplace and a Middletown tannery','added':'2026-12-09 23:52'}

PLACES=[
N('immanuel-baptist-church-portland-me','Immanuel Baptist Church (Williston-Immanuel United Church)','Portland','mes','worship','standing',43.65440,-70.26412,'site','open','walk','','1928',
  "Two Baptist congregations, the First Free Baptist Church and the Free Street Baptist Church, joined in 1922 as Immanuel Baptist Church, bought two lots at the corner of High and Deering Streets and built this church, dedicated in 1928, the church's own history says. Within a year it had an organ built partly from stops of the two old churches' organs, and stained glass windows were put in over the following decades, the last in the 1960s and 70s. In 2011 the Williston-West congregation from the West End merged into it, and the church is now Williston-Immanuel United Church.",
  look="A church of 1928 with a stone tower, restored in 2008, on High Street across from the Eastland Park Hotel. The church's history speaks of its stained glass windows and its pipe organ. Interior not checked beyond that.",
  hook='Two Baptist churches pooled their organs to build one in 1928.',
  accn="An active church of the United Church of Christ and the American Baptist Churches, 156 High Street at Deering Street, downtown. Sunday worship is open to all, as its own site says. Street parking and downtown garages nearby.",
  links=[L('Williston-Immanuel United Church: history','https://www.wiuc.org/history'),L('Williston-Immanuel United Church','https://www.wiuc.org/'),L('Maine Memory Network: Immanuel Baptist Church, about 1930','https://mainememory.net/record/35577'),L('Portland Press Herald: the two churches merge (2011)','https://www.pressherald.com/?p=392628')],
  brick='no',bcol='none',hours='Sundays 10 a.m. worship; communion first Sunday of the month'),

N('clintons-drug-store-independence-mo',"Clinton's Drug Store (Clinton's Soda Fountain)",'Independence','kcmo','civic','standing',39.09300,-94.41590,'site','open','walk','','1906 on',
  "Harry Truman's first paying job, at about 14, was at J. H. Clinton's drugstore on this corner of Maple and Main on Independence Square: he came in before school to sweep, mop and dust, and worked weekend evenings, for three silver dollars a week. The building he worked in burned in 1906, the Truman Library says, and a new one was put up on essentially the same site, where the drugstore carried on. Clio describes it as a two-storey brick commercial building, rebuilt after the fire. The National Park Service lists it with the Harry S Truman Historic District, a National Historic Landmark; it is privately owned.",
  look="A two-storey brick commercial building on the corner. Since 1988 it has been Clinton's Soda Fountain, an ice-cream shop with a marble counter about a hundred years old and wooden back bar brought from other soda fountains, KCUR reports; they are not this building's own fittings.",
  hook="Truman's three silver dollars, earned at this corner.",
  accn="Privately owned (National Park Service); 100 West Maple Avenue, on Independence Square across from the Truman Courthouse. The ground floor is a working ice-cream shop that anyone may walk into during its hours; no page of the shop's own was read for them. Street parking round the square.",
  links=[L('National Park Service: Clinton\'s Drugstore','https://www.nps.gov/places/clinton-s-drugstore.htm'),L('Truman Library: Clinton\'s Drugstore','https://www.trumanlibrary.gov/education/student-resources/places/independence/clintons-drugstore'),L('Clio: Clinton\'s Drug Store','https://theclio.com/entry/37165'),L('KCUR: Clinton\'s Soda Fountain (2024)','https://www.kcur.org/arts-life/2024-06-20/meet-the-ice-cream-lovers-at-clintons-soda-fountain-in-independence')],
  brick='?',hours='?'),

N('howell-hinchman-tannery-middletown','Howell-Hinchman Tannery','Middletown','midh','industry','standing',41.44358,-74.42450,'site','view','drive','','1862–1937',
  "A tannery that began about 1805 on West Main Street moved to Canal Street and then, in 1862, to Fulton Street, filling the block between Wawayanda Avenue and Mulberry Street; the Howell-Hinchman company took it over in 1865 and ran it until about 1937, a history of Middletown says. The Register list calls the firm a leading maker of Russian and patent leather, and the state's review board, approving the nomination in March 2026, heard that it was reportedly once one of the largest tanneries in the country. The tannery was listed on the National Register in 2026.",
  look="A history of Middletown calls it the huge brick factory complex the company used, which remains; the aerial shows a large flat-roofed works on the block, and a 2026 photograph shows long three- and four-storey blocks with rows of windows, the brick painted pale. What survives inside was not checked.",
  hook='Once reportedly one of the biggest tanneries in America, in a small Orange County city.',
  accn="Privately owned; 33 Mulberry Street, at Fulton Street. View from the street only; no source read says the public may go in. Street parking.",
  links=[L('National Register listings in Orange County, New York (Wikipedia)','https://en.wikipedia.org/wiki/National_Register_of_Historic_Places_listings_in_Orange_County,_New_York'),L('Thrall Library, Middletown history: industry and business','https://thrall.org/middletown/textViewer.cgi?p=c7_1'),L('New York State Board for Historic Preservation: minutes, March 12, 2026','https://parks.ny.gov/sites/default/files/2026-06/202nd%20SRB%20Meeting%20Minutes%20-%20March%2012%2C%202026.pdf')],
  brick='no',bcol='painted'),
]

PIN_NOTES={
 'immanuel-baptist-church-portland-me':'Address point for 156 High Street; on the aerial it falls on the church block at the corner of High and Deering Streets, so the pin marks the site.',
 'clintons-drug-store-independence-mo':'Address point for 100 West Maple Avenue, moved a few metres onto the corner building on the aerial.',
 'howell-hinchman-tannery-middletown':'The Register list point fell in a street junction; moved onto the large works on the block between Wawayanda Avenue and Mulberry Street seen on the aerial. Which buildings of it are the tannery was not checked on the ground, so the pin marks the site.',
}
