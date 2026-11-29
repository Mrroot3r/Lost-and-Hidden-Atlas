# November 29, 2026: Concord, New Hampshire (Merrimack County). Buildings named in an Old World Exploration video about
# the city, researched as leads. The video is a tip only; every fact below comes from the sources linked on each place:
# Wikipedia articles, the National Register records and forms (NPGallery), above all the 2000 Downtown Concord Historic
# District nomination and the 1983 Concord Civic District nomination, St. Paul's School's own chapel page, and the pages
# of the New Hampshire Historical Society, St. Paul's Church and the City of Concord. Interiors were not visited by any
# source opened unless the entry says so.
from data_b import N
from data_ma import W

BATCH={'key':'concord_nh_qonf','label':'Concord, New Hampshire: from a video walk-through','added':'2026-11-29 02:47'}

def NR(ref): return ['National Register record '+ref,'https://npgallery.nps.gov/AssetDetail/NRIS/'+ref]
DOWNTOWN_F=['Downtown Concord Historic District nomination (2000)','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/00000652_text']
CIVIC_F=['Concord Civic District nomination (1983)','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/83004203_text']
PARK='Downtown Concord: metered street parking and public lots nearby (OpenStreetMap maps a lot off School Street, west of North State Street); rates not checked.'
SPS='St. Paul\'s School is a private boarding school on a 2,000-acre campus off Dunbarton Road, west of downtown. OpenStreetMap marks a guest parking lot on Dunbarton Road. Keep to the chapels and the paths, and respect the school\'s rules; no source opened gives visiting hours for the grounds.'

PLACES=[
N('eagle-hotel-concord-nh','Eagle Hotel','Concord','nhs','hotel','standing',43.20694,-71.53625,'exact','view','drive','hotels','1851–1852',
  'The Eagle Coffee House of 1827, opposite the State House, burned in August 1851 and was rebuilt that year as the four-and-a-half-storey brick Eagle Hotel, the meeting place of the state\'s politicians for a century. In 1890 its gable roof came off for a flat-roofed fifth floor and a decorative cornice, to designs by the Worcester architect Amos P. Cutting. Winston Churchill\'s 1906 novel Coniston put it in as the "Pelican Hotel". Competition from highway motels closed it in February 1961, in bankruptcy (Register form).',
  'Five storeys of brick, twelve bays wide, with stone sills and lintels, a stone band under the doubled fifth-floor windows, and the 1890 cornice and parapet. Four round brick arches in the middle of the ground floor were the hotel entrance (added in the 20th century, says the 2000 district form); the storefronts either side keep many of their cast-iron supports. Present use of the upper floors and any interior not checked.',
  'Where New Hampshire\'s politicians drank for a hundred years, across from the State House.',
  'Privately owned, 110 North Main Street. Seen from the sidewalk; the shops on the ground floor keep their own hours. '+PARK,
  [W('Eagle Hotel (Concord, New Hampshire)'),NR('78000216'),['Eagle Hotel: National Register form (1978)','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/78000216_text'],DOWNTOWN_F],
  brick='yes',bcol='red',arch='Amos P. Cutting',archw='Wikipedia: the 1890 alterations "were designed by Worcester architect Amos P. Cutting"'),

N('old-post-office-concord-nh','Old Post Office (Legislative Office Building)','Concord','nhs','civic','standing',43.20660,-71.53940,'exact','view','drive','','1884–1889',
  'Built from 1884 to 1889 for the federal government to a design by James Riggs Hill, Supervising Architect of the Treasury, it held the post office, other federal offices and the federal district court. It was extended in 1913 and 1938. The federal government left in 1967; the state bought it and made it the offices of the legislature, remodelling it in 1974 with a west wing and a parking garage. It is one of the largest buildings in the state of locally quarried granite.',
  'Two storeys of rough-faced granite over a smooth raised basement, Richardsonian Romanesque with a Chateauesque hip roof and iron cresting; the east front, facing the State House, is an arcade of three squat arches on smooth round pillars (Wikipedia). Interior not checked.',
  'Five years in the building, and still in public hands.',
  'State of New Hampshire, 33 North State Street, the whole block across from the State House. Seen from the street; the inside is the legislature\'s office building and its public hours were not checked. '+PARK,
  [W('Old Post Office (Concord, New Hampshire)'),NR('73000269'),CIVIC_F],
  brick='no',bcol='none',arch='James Riggs Hill',archw='National Register record (spelled "Hill, James Riss"); Wikipedia: "to a design by James Riggs Hill"'),

N('merrimack-county-courthouse-concord-nh','Merrimack County Courthouse (old)','Concord','nhs','civic','standing',43.20998,-71.53860,'exact','view','drive','','1857; 1905–1907',
  'The site has held Concord\'s civic building since a townhouse of 1790. The present building was finished in 1857 to a design by Joshua L. Foster as town hall and county courthouse together, mostly granite outside, with a 33-foot dome and an arcaded front porch. When the city sold its share in 1904 and built a new city hall, the county remodelled it in 1905 to 1907 to plans by George S. Forrest: the dome and arcade came off, a Renaissance entry pavilion went on and the outside was refaced in brick. A new courthouse was built behind it by 2018, and county offices were to move into the old one (Wikipedia).',
  'Two storeys of brick and granite with the 1907 entry pavilion on North Main Street; the 1857 dome and arcade are gone. Whether the county offices have moved in, and the interior, not checked.',
  'The courthouse that lost its dome in 1907.',
  'Merrimack County, 163 North Main Street; seen from the street. The present Merrimack County Superior Court stands directly behind it. '+PARK,
  [W('Merrimack County Courthouse'),NR('79000202')],
  brick='?',arch='Joshua L. Foster; George S. Forrest',archw='National Register record names both; Wikipedia: completed 1857 "to a design by New Hampshire native Joshua L. Foster", remodelled 1905 to 1907 "to plans by local architect George S. Forrest"'),

N('pleasant-view-home-concord-nh','Pleasant View Home','Concord','nhs','inst','standing',43.19529,-71.55849,'site','view','drive','','1925–1927',
  'Mary Baker Eddy, founder of Christian Science, lived here from 1892 to 1908 in a house called Pleasant View. Her church\'s directors pulled the house down in 1917 and in 1925 to 1927 built this Georgian Revival rest home on the site, to plans by the Boston architect Arthur H. Bowditch. The state bought it in 1975 and used it to house patients of the state hospital; from 1984 it was a private retirement home, and in 2021 its owner, Genesis HealthCare, said it would sell (Wikipedia). Present use not checked.',
  'A long two-and-a-half-storey building of red brick trimmed with limestone, with a slate roof, gabled dormers, broad chimneys with arched niches and hip-roofed wings, on 48 acres, with a matching five-car garage (Register form, 1984). Some of the old house\'s gazebos and front gate were saved in 1917 (Wikipedia); where they are now not checked.',
  'Mary Baker Eddy\'s home, replaced by her church with a rest home.',
  'Private property, 227 Pleasant Street. Seen from Pleasant Street only; do not go up the drive. No public parking was found.',
  [W('Pleasant View Home'),NR('84003222'),['Pleasant View Home: National Register form (1984)','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/84003222_text']],
  brick='yes',bcol='red',arch='Arthur H. Bowditch',archw='Register form: "constructed in 1925-27 to plans prepared by Boston architect Arthur H. Bowditch"'),

N('old-north-cemetery-concord-nh','Old North Cemetery','Concord','nhs','burial','standing',43.21466,-71.54459,'site','public','walk','cemeteries','1730–',
  'Concord\'s oldest cemetery, laid out in 1730, a few years after the town was chartered; the oldest dated burial is of 1736. It was enlarged in 1842, again with the Minot Enclosure of 1860, and joined to a neighbouring Quaker burying ground in the early 20th century. President Franklin Pierce is buried here with his wife Jane and two of their sons, and so are Governors David L. Morril and Matthew Harvey and Lewis Downing, maker of the Concord coach. It still takes burials.',
  'About six acres, L-shaped, between North State Street and Bradley Street, with iron fencing along both streets and a pedestrian gate between stone piers on North State Street; a lane runs west from the drive at the north end to a gate on Bradley Street (Wikipedia). OpenStreetMap marks Franklin Pierce\'s tomb near the west side.',
  'A president\'s grave in the city\'s first burying ground.',
  'City of Concord cemetery, 137 North State Street. Walk in by the gate on North State Street; hours not checked, so go in daylight. Street parking on North State Street (rules not checked).',
  [W('Old North Cemetery (Concord, New Hampshire)'),NR('08001031'),['City of Concord: Old North','https://www.concordnh.gov/Facilities/Facility/Details/45']],
  brick='?'),

N('new-hampshire-state-library-concord','New Hampshire State Library','Concord','nhs','civic','standing',43.20762,-71.53872,'exact','open','drive','','1891–1894',
  'The state library traces itself to 1717 and has been in Concord since 1808. This building, by the architect Amos Cutting, was built in 1891 to 1894 and opened in 1895, holding the library in its east half and the state Supreme Court in its west half; the library has had it alone since 1970. Its square corner tower was taken down in 1966, and the open balcony over the entrance was closed in for offices in 1937.',
  'Rock-faced red granite from Conway with smooth grey Concord granite trim, two storeys and a basement, mixing Renaissance detail with Richardsonian stonework: giant pilasters, a battlemented cornice, ribbon windows, polished green granite columns at the door and the state seal carved in the pediment. Inside, the 1937 and 1972 renovations kept the marble floor mosaics and wainscoting, and a Tiffany bronze tablet hangs above the entrance-hall mantel (Civic District form).',
  'The state library that lost its tower in 1966.',
  'State of New Hampshire, 20 Park Street, opposite the State House; open to the public. The library\'s own page could not be opened when this was written; the hours are as a web search result quoted that page ("or by appointment", 603-271-2144), with metered street parking and accessible parking by the side entrance. '+PARK,
  [W('New Hampshire State Library'),CIVIC_F,['New Hampshire State Library: about us','https://www.nhsl.dncr.nh.gov/about-us']],
  brick='no',bcol='none',hours='Monday to Friday 8 a.m. to 4:30 p.m., or by appointment',
  arch='Amos P. Cutting',archw='Civic District form: "1891-1894, Amos Cutting, architect, Giles Wheeler, supervising architect"'),

N('new-hampshire-historical-society-concord','New Hampshire Historical Society building','Concord','nhs','civic','standing',43.20728,-71.53951,'exact','open','drive','','1909–1911',
  'The Historical Society, founded in 1823, had this granite building put up in 1909 to 1911 with money given by Edward Tuck. Its architect, Guy Lowell, had just designed Boston\'s Museum of Fine Arts; Tuck wanted the building to be a lesson in ancient architecture for people who could not see the originals, and Lowell mixed Greek, mostly Doric, detail with Roman and Egyptian forms. Over the door is "Ancient and Modern History", a sculpture by Daniel Chester French. It is still the Society\'s library and museum.',
  'Concord granite, two storeys with no second-floor windows on the front, two projecting pavilions and sliding bronze door grilles between Ionic columns. A Doric entablature with triglyphs, guttae and mutules runs round the whole building, under a parapet of Egyptian winged discs. Inside (Civic District form): a rotunda of grey Siena marble under a skylight, a floor and great staircase of French marble, a lecture room of pink Knoxville marble and bronze railings and lamps; the form says the building had been little altered.',
  'Greek, Roman and Egyptian in one granite box, built as a lesson.',
  'New Hampshire Historical Society, a nonprofit, 30 Park Street; the exhibitions and the research library are open to the public (hours from the Society\'s page, read November 29, 2026; the library is shut on federal holidays and asks researchers to make an appointment). '+PARK,
  [W('New Hampshire Historical Society'),CIVIC_F,['New Hampshire Historical Society: hours and directions','https://nhhistory.org/Visit/Hours-Directions']],
  brick='no',bcol='none',hours='Tuesday to Saturday 9:30 a.m. to 5 p.m.',
  arch='Guy Lowell',archw='Civic District form: "1909-1911, Guy Lowell, architect"',
  lego='yes',trig='yes',legow='Civic District form (1983): "A simple entablature with triglyphs, guttae and mutules encircles the building"'),

N('soldiers-sailors-memorial-arch-concord','Soldiers and Sailors Memorial Arch','Concord','nhs','curio','standing',43.20718,-71.53692,'exact','public','walk','','1892',
  'The granite arch at the east entrance to the State House grounds, on Main Street, designed by Peabody & Stearns and dedicated in July 1892 to the state\'s soldiers and sailors.',
  'Rusticated granite, 33 feet 6 inches high with an 11-foot span, flanked by side walls ending in posts, 53 feet wide in all; classical mouldings, wreaths, shields and bronze lanterns, with a Gatling gun on top (Civic District form). The State House and its statues are behind it.',
  'The State House\'s front gate, with a Civil War gun on its roof.',
  'State of New Hampshire, the State House grounds on North Main Street, open ground. '+PARK,
  [CIVIC_F,W('Concord Civic District')],
  brick='no',bcol='none',arch='Peabody & Stearns',archw='Civic District form: "dedicated July 1892; Peabody & Stearns, architects"',
  apart='new-hampshire-state-house: the arch is the gateway to the State House grounds on Main Street, a separate memorial from the building'),

N('concord-city-hall-nh','Concord City Hall','Concord','nhs','civic','standing',43.20616,-71.54014,'exact','view','drive','','1902–1903',
  'Concord built a new city hall in 1902 to 1903 after selling its share of the old town hall and courthouse to the county. The Boston firm of Warren, Smith & Biscoe won the competition; H. Langford Warren founded Harvard\'s school of architecture. Citizens who wanted it cheaper sued to stop the granite design and its auditorium; they lost in the state Supreme Court but got a brick building (Civic District form). The city auditorium was built on its western side in 1904 (City of Concord).',
  'Two and a half storeys of brick with granite trim, a free Georgian Colonial design, the brick laid in alternating courses of stretchers and Flemish bond. A Doric porch with a carved medallion, arched second-floor windows between granite panels marking Concord\'s history from the Penacook settlement of 1725 to the city of 1853, a parapet with a panel giving the building date, and a spire on an octagonal drum (Civic District form). The auditorium seats over a thousand. Interior not checked.',
  'The brick city hall that citizens took to court.',
  'City of Concord, 41 Green Street; seen from the street. The city offices inside keep their own hours (not checked). '+PARK,
  [CIVIC_F,['City of Concord: City Hall','https://www.concordnh.gov/Facilities/Facility/Details/City-Hall-79']],
  brick='yes',bcol='red',arch='Warren, Smith & Biscoe',archw='Civic District form: "1902-1903, Warren, Smith & Biscoe, architects"'),

N('concord-state-armory-nh','Concord State Armory (Green Street Community Center)','Concord','nhs','civic','standing',43.20588,-71.54044,'area','view','drive','','1908',
  'Built in 1908 as a state armory, to plans by William M. Butterfield, for Companies C and E of the First Infantry and the Hospital Corps. The state gave it to the city in 1960 and it became the city\'s community center (Civic District form). A Concord Insider article gives the community center\'s date as 1920, which does not agree with the form.',
  'Two storeys of brick in Flemish bond behind City Hall, L-shaped with a drill hall behind a stepped front gable topped by a wooden console and flagpole; a round-arched door under four arched windows, other windows in threes (Civic District form). Newer city buildings on Green Street partly hide it. Interior not checked.',
  'The armory behind City Hall that became a gym.',
  'City of Concord, 39 Green Street, behind City Hall; seen from the street. '+PARK,
  [CIVIC_F,['Concord Insider: weigh in on Concord\'s community centers','https://theconcordinsider.com/?p=24194']],
  conf='mixed',brick='?',arch='William M. Butterfield',archw='Civic District form: "1908, William M. Butterfield, architect"'),

N('central-fire-station-concord-nh','Central Fire Station (old)','Concord','nhs','civic','standing',43.20472,-71.53847,'exact','view','drive','','1875; tower 1880',
  'In 1875 the city council voted $30,000 for a central fire station on Warren Street, built that year to plans by the Boston architect Charles E. Parker and first used on November 25, 1875. The 90-foot hose tower followed in 1880, with a bell dedicated to Concord\'s firefighters. Bryant Tolles called it the most imposing building of its kind in the state before motor fire engines. The fire department left in 1980; the city sold it in 1983 and it was made into offices, and the YMCA bought it in 1997 (2000 district form). Its later use was not checked.',
  'A two-storey brick station with granite trim and a hip roof on paired trusses; the four old engine bays are filled with windows, between piers of alternating brick and granite under heavy granite lintels. Behind it rises the Romanesque Revival hose tower, its slate roof in diamond and plain shingles, with three arches on each face and a gilded weathervane copying an 1880s horse-drawn steamer (the original is in the fire department museum on Broadway). The old stable to the east keeps its decorated door with sunburst panels (2000 district form).',
  'A fire station grand enough that it outlived the horses.',
  'Privately owned, 38 Warren Street; seen from the street. '+PARK,
  [DOWNTOWN_F,NR('00000652')],
  brick='yes',bcol='red',arch='Charles E. Parker',archw='2000 district form: "constructed in 1875 according to plans by Boston architect Charles E. Parker"'),

N('first-church-christ-scientist-concord-nh','First Church of Christ, Scientist','Concord','nhs','worship','standing',43.20550,-71.53865,'exact','view','drive','','1903–1904',
  'Mary Baker Eddy, who lived in Concord from 1889 to 1908, gave most of the money for this granite church: about $120,000 of its $200,000 cost. Allen and Collins of Boston designed it, ground was broken on June 1, 1903, the cornerstone was laid on her birthday, July 16, 1903, and it was dedicated on July 17, 1904. It seats 1,000. The form says it had seen few changes beyond sandblasting in 1951.',
  'Ashlar Concord granite with whiter, finely tooled granite quoins, on a broad granite platform six steps up. The corner tower rises 165 feet, which the 2000 form says made it the tallest building in Concord, to an octagonal stone drum and a slate steeple with a copper ball. Three Gothic doors face east; the middle one, between Corinthian columns, carries an inscription recording the church as Mrs. Eddy\'s gift. A round window of teardrop glass fills the gable, and large pointed stained-glass windows the transepts (2000 district form). Interior not checked.',
  'The church Mary Baker Eddy paid for, a year in the building.',
  'An active Christian Science church at School Street and North State Street (the 2000 form gives 39 School Street; directories give 33). Seen from the street; service times were not found on a page of its own. '+PARK,
  [DOWNTOWN_F,['Longyear Museum: First Church of Christ, Scientist, Concord','https://www.longyear.org/learn/research-archive/first-church-of-christ-scientist-concord-new-hampshire/']],
  brick='no',bcol='none',arch='Allen and Collins',builder='E. Noyes Whitcomb',archw='2000 district form: "designed by architects Allen and Collins of Boston"; "The builder was E. Noyes Whitcomb of Boston"'),

N('st-pauls-episcopal-church-concord-nh','St. Paul\'s Episcopal Church','Concord','nhs','worship','standing',43.20803,-71.53812,'exact','open','drive','','1859–1860',
  'Concord\'s Episcopal parish first met in 1817 and finished its first church in 1839, just east of here. This brick Gothic Revival church replaced it: the cornerstone was laid on May 25, 1859, and it was finished in 1860 to designs by the Concord architect Edward Dow, built by the master builder Henry M. Moore. An arson fire destroyed the sanctuary (the 2000 district form gives both April 11, 1984 and 1985); the front and tower came through, and the church was rebuilt on its old foundation inside the old walls, finished in 1987.',
  'Brick in a bond of eight stretcher courses to one header course, cruciform with an aisled nave and a brick bell tower at the southwest corner under a new copper steeple. A tall pointed window with bronze mullions and a round window fill the front gable. The stained glass is new since the fire, by Susan Pratt-Smith of Sea Glass Studio, Portsmouth, installed on Good Friday 1987. A cast-iron fence of about 1860 with quatrefoil posts lines the sidewalk (2000 district form).',
  'An 1860 church gutted by fire and rebuilt inside its own walls.',
  'An active Episcopal parish, 21 Centre Street at Park Street; anyone may come to its services (times from the parish\'s own page, read November 29, 2026). '+PARK,
  [DOWNTOWN_F,['St. Paul\'s Church, Concord','https://www.stpaulsconcord.org/']],
  conf='mixed',brick='yes',bcol='red',hours='Holy Eucharist Saturday 4:30 p.m.; Sunday 8 and 10 a.m.',
  arch='Edward Dow',builder='Henry M. Moore',archw='2000 district form: "completed in 1860 according to designs by Concord architect Edward Dow and was constructed by Henry M. Moore, master builder"'),

N('chapel-st-peter-st-paul-concord-nh','Chapel of St. Peter and St. Paul, St. Paul\'s School','Concord','nhs','worship','standing',43.19501,-71.57661,'exact','open','walk','','1886–1888; tower 1894',
  'The "New Chapel" of St. Paul\'s School, the Episcopal boarding school founded in 1856. Henry Vaughan, a pupil of the English church architect G. F. Bodley, designed it; it was built from 1886 and consecrated on June 5, 1888, and its tower, to his first design, was added in 1894 in memory of Mary Bowman Coit, the first rector\'s wife. In 1928 Ralph Adams Cram enlarged it by cutting the building in two and moving the sanctuary east (the school\'s chapel page).',
  'A Gothic chapel with a tall tower, seating about 780. Inside (the school\'s page): a recumbent effigy of the first rector, Dr. Henry Augustus Coit, added in 1898; Cram\'s north porch, chantry and war memorial with Daniel Chester French\'s sculpture "Death and Youth"; an organ of 1930 enlarged by Aeolian-Skinner in 1953; and a window of 1988 by Hans-Gottfried von Stockhausen.',
  'A boarding school\'s chapel by Vaughan, cut in two and lengthened by Cram.',
  'St. Paul\'s School; the school says the chapel is open to everyone each day for prayer, meditation, reflection and enjoyment (no times given). '+SPS,
  [W('St. Paul\'s School (New Hampshire)'),['St. Paul\'s School: the Chapel of St. Peter and St. Paul','https://sps.edu/living/chapel-program/chapel-history']],
  th=[43.19589,-71.57379],thn='Guest parking, Dunbarton Road',brick='?',hours='Open every day (the school gives no times)',
  arch='Henry Vaughan; Ralph Adams Cram',archw='St. Paul\'s School chapel page: "The original design and building was by Henry Vaughn"; enlarged in 1928 by "the noted architect Ralph Adams Cram"'),

N('old-chapel-st-pauls-school-concord-nh','Chapel of St. Paul (Old Chapel), St. Paul\'s School','Concord','nhs','worship','standing',43.19423,-71.57705,'exact','view','walk','','1858; enlarged 1868',
  'The first building put up at St. Paul\'s School, two years after Dr. George Cheyne Shattuck opened the school at his summer home in 1856. George Snell of Boston designed the English Gothic chapel; in 1868 it was cut where the choir meets the nave, the nave was moved 30 feet toward Lower School Pond and transepts were added. After the New Chapel opened in 1888 it served as the parish church of Millville; in the mid-1980s its decoration was restored to its 19th-century style with the Society for the Preservation of New England Antiquities (the school\'s chapel page).',
  'A small English Gothic chapel near Lower School Pond, still used for the school\'s first-night and last-night services and voluntary Sunday worship. Interior restored in the 1980s (the school\'s page); not otherwise checked.',
  'The school\'s first building, moved 30 feet in two pieces.',
  'St. Paul\'s School; seen from outside. No source opened says when visitors may go in. '+SPS,
  [['St. Paul\'s School: chapel history','https://sps.edu/living/chapel-program/chapel-history'],W('St. Paul\'s School (New Hampshire)')],
  th=[43.19589,-71.57379],thn='Guest parking, Dunbarton Road',brick='?',
  arch='George Snell',archw='St. Paul\'s School chapel page: "the original structure was designed by George Snell of Boston"',
  apart='chapel-st-peter-st-paul-concord-nh: the Old Chapel of 1858 and the New Chapel of 1888 are separate buildings about 90 m apart'),

N('state-block-concord-nh','State Block','Concord','nhs','civic','standing',43.20594,-71.53642,'exact','view','drive','','1862',
  'A three-storey brick business block of 1862 on the curved corner of North Main Street and School Street, in the downtown that grew up along Main Street after the railroad came. Its cast-iron arcade was rehabilitated in the mid-1980s, when missing columns were copied (2000 district form).',
  'A slate mansard roof with pedimented dormers over three storeys of brick, rounded at the northeast corner. The ground floor is a continuous arcade on panelled cast-iron posts, many original, with bullseyes, chamfered corners and leafy capitals, alternating round and segmental arches with rope mouldings, keystones and carved grape vines between. Round-arched second-floor windows with rock-faced granite sills, a two-storey central window, and a brick cornice with dentils (2000 district form).',
  'A whole Civil War-era corner of Main Street, iron arcade and all.',
  'Privately owned shops and offices, 71 to 81 North Main Street; seen from the sidewalk. '+PARK,
  [DOWNTOWN_F,W('Downtown Concord Historic District')],
  brick='yes',bcol='red'),
]

PIN_NOTES={
 'eagle-hotel-concord-nh':'OpenStreetMap marks the building at 43.20716, -71.53611; the pin is on its North Main Street front, opposite the State House.',
 'old-post-office-concord-nh':'OpenStreetMap\'s point for the Legislative Office Building, 33 North State Street; the block west of the State House.',
 'merrimack-county-courthouse-concord-nh':'Address lookup of 163 North Main Street, on the old courthouse.',
 'pleasant-view-home-concord-nh':'Address lookup of 227 Pleasant Street; the building stands back from the road, so the pin marks the site.',
 'old-north-cemetery-concord-nh':'OpenStreetMap\'s cemetery area, North State Street; the pin marks the grounds.',
 'new-hampshire-state-library-concord':'Address lookup of 20 Park Street, on the library building.',
 'new-hampshire-historical-society-concord':'Address lookup of 30 Park Street, on the Society\'s building.',
 'soldiers-sailors-memorial-arch-concord':'OpenStreetMap\'s point for the Soldiers and Sailors Memorial Arch at the Main Street entrance to the State House grounds.',
 'concord-city-hall-nh':'Address lookup of 41 Green Street, on City Hall.',
 'concord-state-armory-nh':'Address lookup of 39 Green Street fell in the street. Moved onto the block behind City Hall; the aerial does not show which of the buildings there is the armory, so the pin marks the area.',
 'central-fire-station-concord-nh':'Address lookup of 38 Warren Street, on the old fire station.',
 'first-church-christ-scientist-concord-nh':'Address lookup of 33 School Street, at the church on the corner of North State Street.',
 'st-pauls-episcopal-church-concord-nh':'Address lookup of 21 Centre Street, on the church.',
 'chapel-st-peter-st-paul-concord-nh':'OpenStreetMap marks the chapel building on the St. Paul\'s School campus.',
 'old-chapel-st-pauls-school-concord-nh':'OpenStreetMap marks the Chapel of St. Paul building, near Lower School Pond.',
 'state-block-concord-nh':'Address lookup of 71 North Main Street, at the corner of School Street.',
}
