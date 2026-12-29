# December 29, 2026: Lawrence County, Indiana (Bedford, Mitchell, Oolitic, Williams, Tunnelton). National Register listings the Atlas
# did not have (Park Service forms, npgallery) and the state county survey (IHSSI, shaard.dnr.in.gov), with a few Indiana Landmarks,
# news, city and county pages. Pins are address points, OpenStreetMap points or survey points, each looked at on the February 2025
# state aerial. Not checked: interiors, and who owns most of the private buildings.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
def NR(t,g): return L('National Register of Historic Places: '+t,'https://npgallery.nps.gov/GetAsset/'+g)
def SV(n): return L('Indiana Historic Sites and Structures Inventory: the site report','https://shaard.dnr.in.gov/printcountysurvey?snum=093-'+n)
SQ=NR('Bedford Courthouse Square Historic District form','203abad1-39e7-44ca-a3f1-1a00ac3205e4')
MD=NR('Mitchell Downtown Historic District form','6731cecf-ebc7-4bbf-bd5e-cb34acb7c1e5')
ZN=NR('Zahn Historic District form','9c3b7a21-73e5-4e40-b992-45542e502864')
BATCH={'key':'in_amjh','label':'Indiana: Lawrence County','added':'2026-12-29 18:31'}
PLACES=[
N('lawrence-county-courthouse-bedford','Lawrence County Courthouse','Bedford','in','gov','standing',38.86153,-86.48322,'exact','public','walk','','1872–1930',
  'The county courthouse of 1872 is still inside this one. The Lafayette architect Walter Scholer built a limestone courthouse around it, finished in 1930, and encased the old walls; the round-arched Italianate entrance of 1872 was left showing. The National Register district form calls it the grandest Neo-Classical building in the town.',
  'An H-shaped limestone building alone in its square, with a balustrade and urns over the middle block, Palladian windows in the projecting ends and tall round-arched windows over the entrances. The form says the old courthouse now serves mostly as the lobby, with marble and terrazzo floors. Interior not checked.',
  'An 1872 courthouse wearing a 1930 limestone coat.',
  'A public county building: the courthouse, on its square in the middle of Bedford, between I, J, 15th and 16th Streets. The lawn and outside can be seen any time; office hours and courtroom access not checked. Street parking round the square.',
  [SQ,SV('038-22026')],stars=3,brick='no',arch='Walter Scholer',archw='National Register district form'),

N('dunn-memorial-temple-bedford','Dunn Memorial Temple','Bedford','in','lodge','standing',38.86234,-86.48332,'exact','view','walk','','1918',
  'Moses Fell Dunn, who had his law offices in a building on this spot, died in 1915 and left the property and a sizeable endowment to the Bedford Masonic lodge. The Masons built this six-storey temple in 1918, and the district form says it set Neo-Classical as the style for stone buildings on the square.',
  'A limestone front with four giant Ionic columns standing back from the wall, the words DUNN MEMORIAL TEMPLE carved on the frieze, pedimented windows and a top floor of nine sets of small-paned windows. The sides and back are bare brick. Shops are on the ground floor. Interior not checked; the form describes lodge rooms two storeys high and a ballroom on the sixth floor.',
  'Six storeys of Masonic temple on the courthouse square.',
  'A private building at 917 15th Street, facing the courthouse; see it from the square. Street parking.',
  [SQ,SV('038-22012')],stars=3,brick='some',bcol='red',stone='DUNN MEMORIAL TEMPLE',stonew='National Register district form, which quotes the frieze'),

N('stone-city-bank-building-bedford','Stone City Bank building (the old one, on I Street)','Bedford','in','bank','standing',38.86138,-86.48231,'exact','view','walk','','c. 1895',
  'A limestone bank front from about 1895, built to show what Bedford carvers could do. The Stone City Bank moved to a larger building on the same street in 1922, and by 1995 this one had housed a paint and wallpaper shop since at least 1941.',
  'The district form of 1995 describes a carved chequerboard frieze, clustered piers and a small column with diamond patterning and fanciful capitals, a band of interlacing circles, a wide egg-and-dart arch over the two middle bays and floral carving up the sides; the gable that once finished the top is gone. The state aerial of February 2025 shows the building standing; the carving itself was not checked from a recent picture.',
  'A small front crowded with carving.',
  'A private building at 1536 I Street, on the east side of the courthouse square; see it from the sidewalk. Street parking.',
  [SQ],stars=3,brick='no'),

N('lawrence-county-jail-bedford',"Old Lawrence County Jail and Sheriff's Residence",'Bedford','in','jail','standing',38.85954,-86.48439,'exact','view','walk','','1859–1904',
  "A limestone castle built in 1904 as the sheriff's house, wrapped round a brick and stone jail of 1859. The sheriff lived in front and could watch the prisoners, and the family helped look after them. Women were held on the top floor, men on the main floor and young offenders at the bottom, according to Indiana Landmarks.",
  'Rock-faced limestone with a round battlemented tower, a stepped gable and a columned porch. Indiana Landmarks wrote in 2017 that the jail behind was largely unchanged. Interior not checked.',
  'A stone castle where the sheriff lived with the jail.',
  'A private home at 1002 17th Street: see it from the street. A county tourism page has listed rooms in it as a bed and breakfast; whether that still runs was not checked. Street parking.',
  [L('Indiana Landmarks: Opposites Attract at Bedford Landmark Look (2017)','https://www.indianalandmarks.org/2017/05/opposites-attract-bedford-landmark-look/'),L('Limestone Country: Lawrence County Jail','https://limestonecountry.com/?p=9267'),SV('038-27227')],stars=4,brick='?'),

N('monon-station-bedford','Monon Station ruin','Bedford','in','rail','ruins',38.86581,-86.48446,'exact','view','walk','','1926',
  "The Monon Railroad's passenger station of 1926, built of local limestone on J Street, where college students once boarded. Passenger trains stopped in 1967. Indiana Landmarks listed the empty station among its ten most endangered places in 2020, and in September 2023 an early-morning fire gutted it. The cause was not determined when Landmarks wrote a year later.",
  'The stone walls of a long, low station with no roof, beside the tracks. They were still standing on the state aerial of February 2025; anything since was not checked. The photograph here is from 2011, before the fire, when it had a red tile roof.',
  'A limestone station burned to its walls, still standing by the line.',
  'Beside active railroad tracks: stay off them and out of the shell, and look from J Street. Who owns it now was not checked.',
  [L('Clinton County Daily News: Historic Bedford Monon station destroyed in fire','https://clintoncountydailynews.com/historic-bedfordindiana-train-station-depot-destroyed-in-fire/'),L('Indiana Landmarks: Fire damages Bedford building slated for rehab (2024)','https://www.indianalandmarks.org/2024/10/fire-damages-bedford-building-slated-for-rehab/'),SV('038-27083')],stars=3,brick='no'),

N('bedford-downtown-depot','Downtown Depot (the Southern Indiana Railroad station)','Bedford','in','rail','standing',38.86303,-86.48446,'exact','view','walk','','1899',
  'A limestone passenger depot of 1899, known to the state survey as the Milwaukee Road depot and to the National Register as the Bedford Southern Indiana Railroad station. It stood empty until the city moved it downtown and restored it for about 2.7 million dollars, opening it in October 2019.',
  'A long, low stone station with a red tile roof and pointed gables, now on J Street a couple of blocks from the courthouse, not where the trains ran. It is used as an events venue. The photograph here shows it in 2011, before the move. Interior not checked.',
  'A stone depot picked up and moved downtown.',
  "The city's building at 1401 J Street; the outside can be seen any time. Opening hours for the inside were not found.",
  [L('Indiana Public Media: Bedford unveils renovated downtown depot (2019)','https://www.ipm.org/2019-10-30/bedford-unveils-rennovated-downtown-depot-120166'),L('Indiana Landmarks: a plan to move the depot (2017)','https://www.indianalandmarks.org/2017/07/bedford-depot-move-stellar-communities/'),SV('038-27082')],stars=3,brick='no'),

N('green-hill-cemetery-bedford',"Green Hill Cemetery: the stone carvers' monuments",'Bedford','in','burial','standing',38.858,-86.4875,'area','public','walk','','1892–1940',
  'The graveyard of a town that carved stone for half the country, and its own carvers show it. The best known monument is for Frank Louis Baker (1894 to 1917), a stonecutter killed by lightning: the men he worked with ordered a headstone in the shape of his workbench, with his tools and unfinished work lying on it. A life-size soldier stands over Michael F. Wallner, a private in the First Division in the First World War, carved by Friedrich Adler from a model by Frank Arena.',
  'Carved limestone over some twenty acres on rolling ground: the workbench, the Wallner soldier in two-toned grey and buff stone, the Bedford Stone Cutters Association monument of 1894, the Voris mausoleum of 1892 and the Lemon mausoleum of 1903. The pin marks the cemetery, not one grave.',
  "A stonecutter's workbench carved in stone, tools and all.",
  'An active cemetery run by its cemetery association, between US 50, 18th Street, K Street and the old Monon line. Visit in daylight and treat it as a graveyard in use; gate hours were not checked.',
  [L('Indiana DNR: Green Hill Cemetery National Register nomination','https://secure.in.gov/dnr/historic-preservation/files/hp-Green-HIll-Cemetery.pdf'),L('Indiana University Archives: Stonecutter\'s Bench','https://collections.libraries.indiana.edu/iubarchives/items/show/972'),L('A Grave Interest: Green Hill Cemetery','https://agraveinterest.blogspot.com/2012/04/cemeteries-worth-visit-green-hill.html')],stars=4,brick='no'),

N('norton-mansion-bedford','C. S. Norton Mansion','Bedford','in','mansion','standing',38.86248,-86.49087,'exact','view','walk','','1897',
  'Clint Norton owned the Royal Blue limestone quarry at the end of what is now Norton Lane, and in 1897 he and Kate Norton finished a house of that stone to show it off. Large blocks were cut at the site. The Register form of 1976 names Norton as builder; researchers later told the state they had found that Milton C. Pritchett was the architect.',
  'A square limestone house with a hipped roof and dormers, a round tower two storeys and more on the right front corner, Ionic pilasters at the corners and a curved columned porch. Interior not checked.',
  "A quarry owner's house built of his own blue stone.",
  'A private house at 1415 15th Street: see it from the street.',
  [NR('C. S. Norton Mansion form','cc81ed89-6a00-466d-8b3e-4a1f435f57d8'),SV('038-23035')],stars=3,brick='no',arch='Milton C. Pritchett',builder='Clint Norton',archw='National Register form and the state file on it'),

N('ragsdale-house-bedford','William A. Ragsdale House (Pine Hall)','Bedford','in','mansion','standing',38.85906,-86.46009,'exact','view','walk','','1865',
  "In 1865 William A. Ragsdale hired Matthew Pearson to build a ten-room house, with bricks made on the spot. The Irish artist Jimmy Cochran spent three months painting wood grain on the woodwork and marble on the fireplaces. The house later became the city's, as the clubhouse and community building of Otis Park.",
  'Red brick in Italianate and Second Empire dress on a limestone base, with an entrance tower three and a half storeys high under a mansard cap, bracketed eaves, stone window hoods and a rosette window in the front gable. Many windows are replacements. Interior not checked.',
  'A brick house with a tall tower over a golf course.',
  'Owned by the City of Bedford inside Otis Park, 607 Tunnelton Road; see the outside from the park. Opening times for the building were not checked. Park at the golf course.',
  [NR('William A. Ragsdale House form','185dc6d1-c521-40de-b68b-3684c9491733'),SV('038-25005')],stars=3,th=[38.8593,-86.4591],thn='Lot at the Otis Park golf course',brick='yes',bcol='red',builder='Matthew Pearson',archw='National Register form'),

N('otis-park-band-shell-bedford','Otis Park band shell and golf-ball gateposts','Bedford','in','park','standing',38.85976,-86.46197,'exact','public','walk','','1938–1939',
  'The Works Progress Administration built this limestone band shell in Otis Park, to plans by the Indiana WPA engineers; the Register form calls it the only band shell of its kind the WPA built. The form dates it 1939, the state survey 1938. The land was given to the city by Fred Otis in 1935.',
  'A tall limestone arch between two Doric columns hand-carved by the WPA workers, with a dentil cornice and triglyphs above. At the park entrance, two square stone piers each carry a golf ball carved from limestone, and long walls of creek boulders, begun by two Irish immigrants and carried on by the WPA, run through the park.',
  'A carved stone band shell, and two golf balls in limestone.',
  'A city park and golf course on Tunnelton Road at Leatherwood Road; the band shell stands by Tunnelton Road. Watch for golfers. Park hours were not checked.',
  [NR('Otis Park and Golf Course form','faa3198a-65e5-4430-975b-8c2818a22a29'),SV('038-25003')],stars=3,th=[38.8593,-86.4591],thn='Lot at the Otis Park golf course',brick='no',trig='yes',legow='National Register form names the triglyphs'),

N('madden-school-bedford','Madden School','Bedford','in','school','standing',38.8725,-86.48138,'exact','view','walk','','1923–1925',
  'A limestone grade school for a part of Bedford that had grown up around the stone mills. The school board agreed to it in 1917; it was built in 1923 and given a matching addition in 1925. It closed in 1975, was auctioned in 1998 and was then restored as offices.',
  'A two-storey Classical Revival school of cut limestone, with a doorway under a fluted frieze and shield. Interior not checked.',
  '',
  'A private building at 620 H Street: see it from the street.',
  [NR('Madden School form','e72265a4-2bb7-4845-848f-5e8566a1354f'),L('Historic Structures: Madden School','https://www.historic-structures.com/in/bedford/madden-school/'),SV('038-27007')],stars=2,brick='no'),

N('stalker-school-bedford','Stalker School','Bedford','in','school','standing',38.87124,-86.49075,'exact','view','walk','','1899',
  'A Richardsonian Romanesque school of rock-faced limestone, built in 1899. It was left empty and fell into bad repair before being restored as 18 apartments; the architects rebuilt the missing bay window and stone pediment over the front entrance from old photographs.',
  'Steep gables, a pointed tower roof, a great round-arched entrance and bands of rough-cut stone. It is now housing.',
  'A stone school with gables and arches like a small castle.',
  'Private apartments on 8th Street: see it from the street and respect the people who live there.',
  [L('TowerPinkster: Stalker School Apartments','https://www.towerpinkster.com/design/stalker-school-apartments/'),SV('038-27055')],stars=3,brick='no'),

N('indiana-limestone-company-building-bedford','Indiana Limestone Company Building','Bedford','in','civic','standing',38.87525,-86.48318,'exact','view','walk','','1926–1927',
  'The head office of the Indiana Limestone Company, built almost wholly of its own product to a design by Granger and Bollenbacher of Chicago (the Register form gives 1927, the state survey 1926). It later served a college centre and then the city, which sold it at auction; new owners who bought it in 2021 began restoring it for events and offices.',
  'A long Neo-Classical limestone block with wings. News coverage of the restoration mentions limestone floors and stone panels inside that recall the industry. Interior not checked.',
  "The limestone company's own showpiece.",
  'Privately owned, 405 I Street: see it from the street. Whether it is open for visits was not checked.',
  [NR('Indiana Limestone Company Building form','3a9d6dde-42e5-4aa9-801e-5cc76cc14c84'),L('Yahoo News: restoring the historic limestone building','https://news.yahoo.com/passion-project-business-partners-historic-121226566.html'),SV('032-27001')],stars=3,brick='no',arch='Granger and Bollenbacher',archw='National Register form'),

N('st-vincent-de-paul-church-bedford','St. Vincent de Paul Catholic Church','Bedford','in','worship','standing',38.85884,-86.48303,'exact','view','walk','','1893',
  "Designed by its own pastor, the Reverend M. H. Bogemann, and built in 1893 as the first limestone church in Bedford. Lightning set a fire in 1939 that destroyed the 150-foot steeple; it was rebuilt at 107 feet. The nave windows were bought in 1893 at the World's Columbian Exposition in Chicago and are said to have been made in Belgium.",
  'Late Gothic in rock-faced limestone: a central tower and spire between two polygonal turrets, a crucifix in a niche over the door and buttressed side walls. The Register form describes a smooth-cut limestone interior finished in the late 1920s, with carved stone altars backed in gold mosaic. Interior not checked.',
  '',
  'A working Catholic church at 1711 I Street; Mass times were not checked. See the outside from the street.',
  [ZN,SV('038-24015')],stars=3,brick='no',arch='Rev. M. H. Bogemann',archw='National Register district form'),

N('gaussin-house-bedford','Gaussin House','Bedford','in','house','standing',38.85904,-86.48251,'exact','view','walk','','1875',
  'A tall brick house of 1875 in the Second Empire style, two and a half storeys, with walls four bricks thick. It has since been divided into five apartments.',
  'Red brick under a slate mansard roof with a horseshoe-shaped central gable that repeats its curve, arched dormers under carved limestone hoods, bracketed eaves and a full front porch on limestone columns.',
  'A mansard with a horseshoe gable.',
  'A private apartment house at 1722 I Street: see it from the street.',
  [ZN,SV('038-24018')],stars=3,brick='yes',bcol='red'),

N('mitchell-opera-house','Mitchell Opera House','Mitchell','in','theatre','standing',38.7344,-86.4744,'exact','view','walk','','1905–1906',
  'The county agreed in 1904 to a public hall for the south end of Lawrence County; Van Hoy and Sons of Loogootee built it under an architect the form names as Pritchard, and it was finished early in 1906. It later served as a youth centre and then, from 1952, as city offices and a fire-truck garage, before being returned to use as an auditorium.',
  'A two-storey red brick hall with brick pilasters, carved cartouches at the cornice, arched side windows and a gambrel gable at the back for the stage. The seats and balcony inside are a reinstatement. Interior not checked.',
  '',
  'At 7th and Brooks Streets; see the outside any time. Show times were not checked.',
  [NR('Mitchell Opera House form','492b9904-621c-4a5d-8bcd-6fe50f6f546f'),MD,SV('416-42035')],stars=2,brick='yes',bcol='red',builder='Van Hoy and Sons',archw='National Register form'),

N('bank-of-mitchell-building','Bank of Mitchell Building','Mitchell','in','bank','standing',38.7329,-86.47245,'exact','view','walk','','1897',
  'A corner bank of 1897, the only Richardsonian Romanesque building in downtown Mitchell according to the district form.',
  "Brick with a limestone entrance bay: a turret over a doorway with classical columns and a pediment, the bank's name cut in stone above the doors and round arches over the ground-floor windows.",
  '',
  'A private building at 602 West Main Street: see it from the sidewalk.',
  [MD,SV('416-41019')],stars=2,brick='?'),

N('jacob-finger-methodist-church-mitchell','Jacob Finger Memorial Methodist Church','Mitchell','in','worship','standing',38.73325,-86.47519,'exact','view','walk','','1874–1925',
  'A brick church built in 1874 and added to in 1925.',
  'A steeple tower built into the north-east corner, a round-arched doorway at its foot, a wheel window over a group of three stained-glass windows, bracketed eaves and a patterned metal shingle roof.',
  '',
  'A church at 135 North Eighth Street; services and who uses it now were not checked. See it from the street.',
  [MD,SV('416-42047')],stars=2,brick='?'),

N('county-bridge-198-lawrence-county','County Bridge No. 198 (old State Road 450)','Williams','in','bridge','standing',38.83883,-86.54901,'exact','view','drive','','1913',
  'A steel through truss of 1913 that carried the old State Road 450 over the East Fork of White River. The state survey rates it Outstanding.',
  'A long riveted and braced iron span above the river among the trees, standing on the state aerial of February 2025. Its deck and whether it can be crossed were not checked.',
  'An old iron highway bridge left by the new road.',
  'On the old road off State Road 450. It is not in the federal bridge inventory, so do not count on it being open: look from the end of the public road and go no farther than any barrier or sign. Parking not checked.',
  [SV('039-15029')],stars=3,brick='no'),

N('county-bridge-139-saddle-barn-road','Saddle Barn Road bridge (County Bridge No. 139)','Bedford','in','bridge','standing',38.85994,-86.46304,'exact','public','walk','','c. 1905–1910',
  'A small iron truss over Leatherwood Creek by Otis Park, on the old road beside the newer bridge. The federal bridge inventory dates it 1905 and the state survey about 1910.',
  'A single through truss over the creek, standing on the state aerial of February 2025. The inventory lists it with a posted load limit.',
  '',
  'On Saddle Barn Road off Tunnelton Road, next to Otis Park. It is a county road bridge on a narrow public road with a weight limit: park in the park and walk.',
  [SV('038-27177'),L('US Department of Transportation: National Bridge Inventory','https://services.arcgis.com/xOi1kZaI0eWDREZv/ArcGIS/rest/services/NTAD_National_Bridge_Inventory/FeatureServer/0')],stars=2,brick='no'),

N('john-guthrie-memorial-church-tunnelton','John Guthrie Memorial Church','Tunnelton','in','worship','standing',38.76777,-86.34356,'exact','view','walk','','1891',
  'A brick village church of 1891 in Tunnelton, a place named for the railroad tunnels dug near it. The state survey rates it Outstanding.',
  'Brick with pale stone blocks up the corners, a corner tower, a large round window and tall groups of arched windows (the survey photograph of the 1990s). Interior not checked.',
  '',
  'A church in Tunnelton village; whether services are held was not checked. See it from the road.',
  [SV('633-33006'),W('Tunnelton, Indiana')],stars=2,brick='?'),

N('bedford-elks-lodge','Bedford Elks Lodge','Bedford','in','lodge','standing',38.86195,-86.48596,'exact','view','walk','','1916',
  "The Elks lodge of 1916, built with a great deal of carved stone. The lodge closed in 2015 and the building went on Indiana Landmarks' list of ten most endangered places. A fire damaged it on September 20, 2024, while a new use was being planned.",
  'Brick and limestone with a columned stone portico up a wide stair, round-arched windows under carved panels, stone brackets and a red tile roof. The state aerial of February 2025 shows it standing, with damage toward the back; what has happened since was not checked.',
  'A grand lodge house waiting for its next life after a fire.',
  'At 1102 15th Street, closed and damaged: see it from the sidewalk and stay out.',
  [SQ,L('Indiana Landmarks: Fire damages Bedford building slated for rehab (2024)','https://www.indianalandmarks.org/2024/10/fire-damages-bedford-building-slated-for-rehab/'),SV('038-27145')],stars=2,brick='?'),

]
PIN_NOTES={
'lawrence-county-courthouse-bedford':'OpenStreetMap courthouse point, on the roof on the February 2025 state aerial.',
'dunn-memorial-temple-bedford':'State survey point, on the roof.',
'stone-city-bank-building-bedford':'Address point for 1536 I Street, on a building on the state aerial.',
'lawrence-county-jail-bedford':'State survey point, on the house and its round tower.',
'monon-station-bedford':'State survey point, on the roofless walls.',
'bedford-downtown-depot':'OpenStreetMap building named Downtown Depot.',
'green-hill-cemetery-bedford':'A point inside the cemetery; the single monuments were not located.',
'norton-mansion-bedford':'State survey point, on the roof.',
'ragsdale-house-bedford':'State survey point, on the house.',
'otis-park-band-shell-bedford':'State survey point, on the band shell.',
'madden-school-bedford':'Address point for 620 H Street, on the building.',
'stalker-school-bedford':'State survey point, on the roof.',
'indiana-limestone-company-building-bedford':'Address point for 405 I Street, on the building.',
'st-vincent-de-paul-church-bedford':'State survey point, on the church roof.',
'gaussin-house-bedford':'State survey point, on the house.',
'mitchell-opera-house':'State survey point, on the roof.',
'bank-of-mitchell-building':'Address point for 602 West Main Street, on the corner building.',
'jacob-finger-methodist-church-mitchell':'State survey point, on the church.',
'county-bridge-198-lawrence-county':'State survey point, on the truss.',
'county-bridge-139-saddle-barn-road':'Federal bridge inventory point, on the truss.',
'john-guthrie-memorial-church-tunnelton':'State survey point, on the church.',
'bedford-elks-lodge':'State survey point, on the lodge.',
}
