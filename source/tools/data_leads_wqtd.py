# December 12, 2026: a "leads" session (PROMPTS.md job 3), places from the lead queue. Sources read: Wikipedia, the
# National Register records and forms (Fall River courthouse 83000638), the Children's Museum of Greater Fall River's own
# visit page, the New Haven Preservation Trust and the New Haven Independent (2022), the Skyscraper Center and PMC
# Property Group's page for Adelphia House, and the Irvington Historical Society's own page. Pins looked at on the aerial.
from data_b import N
from data_ma import W
BATCH={'key':'leads_wqtd','label':'Leads: Armsmear, Fall River courthouse, two New Mexico Tech halls, and more','added':'2026-12-12 17:51'}

def L(t,u): return [t,u]

PLACES=[
N('armsmear-hartford','Armsmear (Samuel Colt Home)','Hartford','cthv','landmark','standing',41.75386,-72.67473,'site','view','drive','','1856',
  'The house Samuel Colt built in 1856 at 80 Wethersfield Avenue for his marriage to Elizabeth Hart Jarvis, on grounds overlooking his armory; the architect is not known for certain. A writer of the day called it "an Italian villa in stone". Colt lived here from 1857 until his death in 1862. After Elizabeth Colt died in 1905 the house became, under her will, a home for Episcopal women (1911), and the Colt Trust still runs it as a residence; she gave 140 acres of the grounds for Colt Park.',
  look='A stone Italianate villa with a low roof on heavy brackets, round-arched doors and windows, iron balconies, a tower, and Turkish domes and pinnacles. It is a National Historic Landmark inside the Coltsville district and Coltsville National Historical Park. Interior not checked.',
  accn='A private residence run by the Colt Trust: look from Wethersfield Avenue. Colt Park, the old grounds, is a city park beside it.',
  links=[W('Armsmear'),W('Coltsville Historic District')],
  brick='?'),
N('bristol-county-superior-courthouse-fall-river','Bristol County Superior Courthouse (Children\'s Museum of Greater Fall River)','Fall River','south','civic','standing',41.70791,-71.15409,'exact','open','drive','','1889, 1930',
  'Fall River\'s superior court sessions began in 1877 in the Borden Block; the courthouse was authorized in 1887 and work began in March 1889 to designs by the New Bedford architect Robert H. Black, with the local firm of Darling Brothers as contractors, at a reported cost of $181,016. The Register form calls it the city\'s finest Richardsonian Romanesque building. A Registry of Deeds building, by the local architect Edward M. Corbett, was joined to it in 1930 in the same style. The Children\'s Museum of Greater Fall River now has 441 North Main Street.',
  look='Maine granite throughout: a light Hurricane Island stone in the basement and darker Long Cove granite above with red trim, walls three feet thick backed with brick, a square corner tower, a round turret with a conical cap over the entrance, arched entrances and a steep slate roof. Inside is the children\'s museum, on two floors; the original interior was not checked.',
  accn='Run as the Children\'s Museum of Greater Fall River, 441 North Main Street: general admission $10, members free, infants under 12 months free. The first floor is reached by a ramp at the main entrance. Hours from the museum\'s own visit page.',
  links=[L('National Register record (83000638)','https://npgallery.nps.gov/AssetDetail/NRIS/83000638'),L('National Register nomination form','https://npgallery.nps.gov/GetAsset/ab6fbdcb-af02-4b06-91e1-dd5009fe0de7'),L('Children\'s Museum of Greater Fall River: plan your visit','https://shallot-octagon-t35z.squarespace.com/visit')],
  brick='no',bcol='none',arch='Robert H. Black; Edward M. Corbett',builder='Darling Brothers',archw='National Register form (Massachusetts inventory, 1981): courthouse under the direction of New Bedford architect Robert H. Black, contractors Darling Brothers; the 1930 Registry building from the designs of local architect Edward M. Corbett',
  hours='July and August Tuesday to Friday 10 a.m. to 5 p.m., Saturday 10 to 4; September to June Wednesday to Friday 10 to 5, Saturday 10 to 4, Sunday noon to 4'),
N('connecticut-savings-bank-new-haven','Connecticut Savings Bank building','New Haven','ctsw','civic','standing',41.30475,-72.92628,'exact','view','walk','','1906',
  'One of downtown New Haven\'s grandest Neoclassical bank buildings, at 45 Church Street, clad in white marble and finished in 1906 to designs by the New York architects Gordon, Tracy and Swartout. The New Haven Preservation Trust toured it in 2017 before a planned renovation; in November 2022 the New Haven Independent wrote that it last housed the Connecticut Savings Bank and that its owner was working on a new use for it.',
  look='A white marble Beaux-Arts bank front on Church Street. Interior not checked; what it is used for now was not confirmed.',
  accn='Privately owned: look from Church Street.',
  links=[L('New Haven Preservation Trust: Former Connecticut Savings Bank Building tour (2017)','https://nhpt.org/events/2017/8/30/ct-savings-bank-building'),L('New Haven Independent: Inside Job Reveals Bank\'s Future Riches (2022)','https://www.newhavenindependent.org/article/inside_job_reveals_banks_future_riches')],
  brick='no',arch='Gordon, Tracy and Swartout',archw='New Haven Preservation Trust: "completed in 1906 to designs by architects Gordon, Tracy, and Swartout of New York"'),
N('hotel-adelphia-philadelphia','Hotel Adelphia (Adelphia House)','Philadelphia','pae','hotel','standing',39.95085,-75.16142,'exact','view','walk','','1914',
  'A 21-storey hotel at 1229 Chestnut Street, finished in 1914 and also known as the Hotel Bingham, designed by Horace Trumbauer. It is now Adelphia House, an apartment building, which keeps the hotel\'s two-storey lobby with its tiled floors and plasterwork.',
  look='A tall early-20th-century hotel block on Chestnut Street, about 76 m high. The lobby survives, by the owner\'s account; it is a private apartment building and the interior was not checked.',
  accn='Apartments run by PMC Property Group: look from Chestnut Street.',
  links=[L('The Skyscraper Center: Adelphia House','https://www.skyscrapercenter.com/building/adelphia-house/12519'),L('PMC Property Group: Adelphia House','https://pmcpropertygroup.com/node/10')],
  brick='?',arch='Horace Trumbauer',archw='PMC Property Group\'s page for Adelphia House: "Designed by prominent American architect Horace Trumbauer"'),
N('fitch-hall-socorro','Fitch Hall, New Mexico Tech','Socorro','nm','civic','standing',34.06528,-106.90417,'site','view','walk','','1937',
  'A Mission Revival dormitory built in 1937 for the New Mexico School of Mines (now New Mexico Tech), designed by Brittelle and Ginner and listed on the National Register in 1989. It was still a dormitory in 1987 and now holds the institute\'s Department of Communication, Liberal Arts and Social Sciences and its Writing and Communication Lab.',
  look='A long stuccoed masonry building with curving gables at the ends, a mission-tile roof and a one-storey flat-roofed entry porch with arched openings. Interior not checked.',
  accn='On the New Mexico Tech campus: look from the campus walks. Visitor parking and building hours were not checked.',
  links=[W('Fitch Hall')],
  brick='no',bcol='maybe',arch='Brittelle and Ginner',archw='Wikipedia: designed by architects Brittelle & Ginner'),
N('brown-hall-socorro','Brown Hall, New Mexico Tech','Socorro','nm','civic','standing',34.06639,-106.90472,'site','view','walk','','1929',
  'A campus building of the New Mexico School of Mines (now New Mexico Tech) built in 1929 to designs by George Williamson, in the Mission Revival style with Spanish Colonial Baroque touches. It was listed on the National Register in 1989.',
  look='An I-shaped building of masonry and stucco. Interior and present use not checked.',
  accn='On the New Mexico Tech campus: look from the campus walks. Visitor parking and building hours were not checked.',
  links=[W('Brown Hall (Socorro, New Mexico)')],
  brick='no',bcol='maybe',arch='George Williamson',archw='Wikipedia: designed by George Williamson'),
N('bona-thompson-memorial-center-indianapolis','Bona Thompson Memorial Library (Butler\'s old Irvington campus)','Indianapolis','in','civic','standing',39.7665,-86.0768,'site','open','drive','','1903',
  'Butler University stood in Irvington, on the east side of Indianapolis, from 1875 until it moved north in 1928. This library of 1903, designed by Henry H. Dupont and Jesse T. Johnson and open to students and the public, is one of the two campus buildings left: the rest are gone except the president\'s house, now Irvington United Methodist Church. It is now the Bona Thompson Memorial Center, home of the Irvington Historical Society.',
  look='The old campus library, now the historical society\'s galleries and displays: Butler\'s Irvington campus, the old business district, International Harvester and the West Baden angels among them. The society has been raising money to repair its heating, exterior brickwork and access.',
  accn='Run by the Irvington Historical Society, which holds exhibits, meetings and events here. Its opening times could not be read on the society\'s own site; Wikipedia gives Saturdays and Sundays 1 to 4 p.m., which was not checked.',
  links=[W('Bona Thompson Memorial Center'),W('Irvington Historic District (Indianapolis)'),L('Irvington Historical Society: Bettering the Bona','https://www.irvingtonhistory.org/?p=2928')],
  brick='?',hours='?',arch='Henry H. Dupont; Jesse T. Johnson',archw='Wikipedia: designed by Henry H. Dupont and Jesse T. Johnson'),
]

PIN_NOTES={
  'armsmear-hartford':'Wikipedia\'s point for 80 Wethersfield Avenue; looked at on the aerial.',
  'bristol-county-superior-courthouse-fall-river':'OpenStreetMap point for 441 North Main Street; looked at on the aerial.',
  'connecticut-savings-bank-new-haven':'Address lookup for 45 Church Street; looked at on the aerial.',
  'hotel-adelphia-philadelphia':'Address lookup for 1229 Chestnut Street; looked at on the aerial.',
  'fitch-hall-socorro':'Wikipedia\'s point; looked at on the aerial.',
  'brown-hall-socorro':'Wikipedia\'s point; looked at on the aerial.',
  'bona-thompson-memorial-center-indianapolis':'Wikipedia\'s point; looked at on the aerial.',
}
