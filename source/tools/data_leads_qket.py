# December 22, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Three places added: the 1909 Stadium Arena of the National Western Stock Show, Denver; Butler Chapel
# A.M.E. Zion Church, Tuskegee, Alabama; the Rawlings Conservatory in Druid Hill Park, Baltimore.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]

BATCH={'key':'leads_qket','label':'Leads settled: a Denver stock show arena, a Tuskegee church and a Baltimore glasshouse','added':'2026-12-22 20:01'}

PLACES=[
N('stadium-arena-national-western-denver','Stadium Arena (National Amphitheater), National Western Stock Show','Denver','co','amuse','standing',39.78066,-104.97199,'exact','view','drive','','1908–1909',
  "The National Amphitheater and Livestock Pavilion was built in eight months for the Denver Union Stock Yard Company and opened for the stock show on January 18, 1909, at a cost of $200,000, paid for by the packers who worked the Denver stockyards, Historic Denver says. Before it the show was held in a huge tent. A steel-framed hall with a show ring of 90 by 250 feet and seats for about 6,000, it was renamed Stadium Arena in 1984 (The Fence Post). In 2016 it became the first National Western building made a Denver landmark, and the 2025 stock show was the last held in it; the National Western Center plan is to keep it and find it a new use.",
  look="A Neoclassical hall with pedimented entrances framed by twin towers; its original brick oval walls are largely intact, Historic Denver says, and are to be uncovered under the National Western Center plan. Inside, steel columns and long girders span the open arena. What the building is used for now, and whether it can be entered, was not checked.",
  hook='The 1909 arena where the West showed its cattle for 116 years.',
  accn="Owned by the National Western Stock Show (Historic Denver), on the National Western Center grounds north of downtown, off Interstate 70 near Brighton Boulevard and 46th Avenue. No source opened says it is open to visitors: look from the public streets and the center's open grounds, and keep out of anything fenced for construction.",
  links=[L('Historic Denver: National Western Stock Show site','https://historicdenver.org/national-western-stock-show-site/'),L('The Fence Post: 2025 the last year in Stadium Arena','https://thefencepost.com/news/2025-the-last-year-in-stadium-arena-at-national-western-stock-show')],
  brick='?'),

N('butler-chapel-ame-zion-tuskegee','Butler Chapel A.M.E. Zion Church','Tuskegee','al','worship','standing',32.41861,-85.69944,'exact','open','drive','','1957',
  "A congregation founded in 1865 by the Rev. John M. Butler on Zion Hill, west of the courthouse square; its first church went up in 1867 and another about 1887, and Tuskegee Normal School, now Tuskegee University, first met in a school building on the church grounds in 1881 (National Register form; Wikipedia). On June 25, 1957 a few thousand people met here at the Tuskegee Civic Association's first 'Crusade for Citizenship' meeting, against the state's redrawing of Tuskegee's lines to shut Black voters out of city elections; it launched a boycott of the town's white merchants. Wikipedia gives 1957 as the year the present church was built; the Register form names that year only as the year of the meeting. It was listed on the National Register in 1995.",
  look="A brick church in the Late Gothic Revival style, the Register says, on a brick foundation. The form gives no description of the building beyond that, and the interior was not checked.",
  hook='The church where Tuskegee began its 1957 boycott.',
  accn="An active church at 1002 North Church Street; the U.S. Civil Rights Trail lists it and says visitors may come to the still-active church (telephone 334-727-3601). No service times or visiting hours were found on a page of the church's own. Street parking was not checked.",
  links=[W('Butler Chapel A.M.E. Zion Church (Tuskegee, Alabama)'),L('National Register form (1995)','https://npgallery.nps.gov/GetAsset/3a3ec788-6d12-45d6-a9b7-b81120b0c529'),L('U.S. Civil Rights Trail: Butler Chapel AME Zion Church','https://civilrightstrail.com/attraction/butler-chapel-ame-zion-church/')],
  brick='?',hours='?'),

N('rawlings-conservatory-druid-hill-baltimore','Howard Peters Rawlings Conservatory (Druid Hill Park conservatory)','Baltimore','md','inst','standing',39.31849,-76.64598,'exact','open','drive','','1888',
  "A glass-and-iron conservatory in Druid Hill Park, designed by George A. Frederick, the architect of Baltimore City Hall, and opened to the public on August 26, 1888 (Wikipedia). It is the second oldest surviving public glass conservatory in the United States, after San Francisco's Conservatory of Flowers, Wikipedia says; the conservatory's own site calls it the oldest still in use and open to the public. A renovation in the early 2000s added two side wings, and it now has five houses, among them the 1888 Palm House, with about 35 flower beds round it. It is on the National Register and is a Baltimore City Landmark.",
  look="The 1888 Palm House, a tall glass and iron house, with the Orchid Room and three newer houses (Mediterranean, Tropical, Desert) and the gardens outside (Wikipedia). A docent-led tour is offered to groups (the conservatory's site).",
  hook="Baltimore's 1888 glass palm house, still full of palms.",
  accn="Run by the City of Baltimore's Department of Recreation and Parks with the conservatory's friends group; 3100 Swann Drive in Druid Hill Park, near McCulloh Street and Gwynns Falls Parkway, off I-83 exit 7. Free parking in the park near the conservatory; entry by donation or ticket (its own site). Hours are from the conservatory's own page; the city's page gave Wednesday from 10 a.m.",
  links=[W('Howard Peters Rawlings Conservatory and Botanic Gardens of Baltimore'),L('Rawlings Conservatory: plan a visit','https://rawlingsconservatory.org/?p=15446'),L('Baltimore City Recreation and Parks: Rawlings Conservatory','https://www.baltimorecity.gov/bcrp/about/facilities/outdoor/rawlings-conservatory')],
  brick='?',arch='George A. Frederick',archw='Wikipedia: "It was designed by George A. Frederick (1842–1924), who was the architect of the Baltimore City Hall"',
  hours='Wednesday to Friday 11 a.m. to 3 p.m.; Saturday and Sunday 10 a.m. to 4 p.m.; closed Thanksgiving, December 24 and 25'),
]

PIN_NOTES={
'stadium-arena-national-western-denver':"OpenStreetMap's point for the National Western Complex Stadium Arena, moved onto the middle of the oval arena roof seen on the aerial.",
'butler-chapel-ame-zion-tuskegee':"Wikipedia's position for the church at 1002 North Church Street; the aerial shows a long building with a gable roof on Church Street there.",
'rawlings-conservatory-druid-hill-baltimore':"The position the conservatory's own site gives (N39° 19.084', W76° 38.778') fell on the garden circle in front; moved onto the glass houses seen on the aerial.",
}
