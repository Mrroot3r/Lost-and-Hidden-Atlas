# Leads queue, December 8, 2026: places from the leads list, the notes and video names, each from sources read for it.
from data_b import N
from data_ma import W

BATCH={'key':'leads_rxxg','label':'Leads: a Milwaukee courthouse, a Davenport monument, a Portland hotel, a Boise bank, a Kingston house, Peekskill','added':'2026-12-08 07:02'}

PLACES=[
N('milwaukee-county-courthouse','Milwaukee County Courthouse (1931)','Milwaukee','wi','civic','standing',43.041602,-87.923677,'site','view','walk','','1929–1931',
  'The third courthouse of Milwaukee County, and the first west of the Milwaukee River: the first two stood on what is now Cathedral Square Park. A jury chose the design of the New York architect Albert Randolph Ross over 32 others in a 1927 competition. The Wisconsin Historical Society\'s record says it was designed in 1929, took three years and more than seven million dollars to build, and opened in 1931. Its Register nomination calls it the most monumental of the state\'s Neoclassical courthouses.',
  look='An eleven-storey temple of a building, about 174 feet tall, on the crown of a hill at the west end of the civic centre, facing City Hall half a mile east. A steel frame is clad in more than 36,000 blocks of Bedford (Indiana) limestone, with a giant Corinthian colonnade and carved owls and lion heads. The state\'s record describes a vaulted ground-floor lobby trimmed with travertine and Italian marble, and courtroom murals by the New York artist Francis Scott Bradford; the interior was not checked for visitors.',
  hook='The courthouse Frank Lloyd Wright called a million-dollar rockpile.',
  accn='A working Milwaukee County courthouse at 901 North 9th Street; look from MacArthur Square on its east side and from the streets round it. Clas Park is on its south side. Visitor rules and hours were not checked; anyone going in for court business passes building security.',
  links=[W('Milwaukee County Courthouse'),
         ['Wisconsin Historical Society: property record','https://www.wisconsinhistory.org/Records/Property/HI16298'],
         ['National Register record 82000687','https://npgallery.nps.gov/AssetDetail/NRIS/82000687']],
  brick='no', arch='Albert Randolph Ross',
  archw='Wikipedia, the Wisconsin Historical Society record and the National Register record all name Albert Randolph Ross; Wikipedia adds that the New York firm of McKim, Mead & White worked with him.',
  builder='Andres Stone and Marble Company',
  hours=''),

N('soldiers-monument-davenport-ia',"Soldier's Monument",'Davenport','ia','curio','standing',41.53139,-90.57569,'site','public','walk','','1880–1881',
  'Scott County\'s Civil War monument stands in the middle of Main Street between Trinity Episcopal Cathedral and Central High School. It began as a Lincoln memorial fund in 1865; Nicholas Fejervary offered $1,300 if it honoured the county\'s Civil War dead instead, and the fund grew. R. J. Carver of Vermont designed it, it was built in 1880 and 1881 for $8,000, and it was dedicated on July 4, 1881. It passed to the city in 1906.',
  look='A granite obelisk about 50 feet tall, topped by an 8-foot statue of a Union soldier facing south toward the Mississippi, on a base about 17.5 feet square with buttresses at the corners. Panels carry inscriptions, carved emblems and the names of battles. It is part of the College Square Historic District.',
  hook='A fund raised for Lincoln that became a monument to a county\'s soldiers.',
  accn='Owned by the City of Davenport since 1906 (Wikipedia); it stands in the median of Main Street at about 1100 Main Street; seen from the public sidewalks. Park on the street.',
  links=[W("Soldier's Monument (Davenport, Iowa)"),
         ['Clio: Soldier\'s Monument','https://www.theclio.com/entry/76721'],
         ['HMdb: The Soldier\'s Monument','https://www.hmdb.org/m.asp?m=202186']],
  brick='no', arch='R. J. Carver', archw='Wikipedia: the monument association hired R. J. Carver of Vermont to design it.',
  stone='ERECTED 1881 BY CITIZENS OF SCOTT COUNTY', stonew='HMdb quotes the inscription as "Erected 1881 by Citizens of Scott County".'),

N('lafayette-hotel-portland-me','Lafayette Hotel (Lafayette Apartments)','Portland','mes','hotel','standing',43.65327,-70.26494,'site','view','walk','hotels','1903',
  'A luxury hotel opened in June 1903 at Congress Street and Park Avenue, on the spot where the Marquis de Lafayette stayed during his visit to Portland in 1825. Many of Maine\'s political and business leaders kept year-round rooms there, and it was known for its Mayfair Ballroom and mosaic tile floors. In the 1960s it was turned into apartments. The sources differ on James Cunningham: Wikipedia names him the first proprietor and gives the design to the architects Francis H. Fassett and his son Edward F. Fassett, while a Maine Memory Network caption calls him the architect who built it.',
  look='The old hotel at 638 Congress Street, now apartments, with a lounge on part of the ground floor. Interior not checked.',
  hook='A hotel on the spot where Lafayette slept.',
  accn='Private apartment building; look from the sidewalks of Congress Street and Park Avenue. Street parking.',
  links=[W('Lafayette Hotel (Portland, Maine)'),
         ['Maine Memory Network: The Lafayette Hotel, about 1950','https://mainememory.net/record/78970']],
  conf='mixed', brick='?',
  arch='Francis H. Fassett; Edward F. Fassett', archw='Wikipedia names Francis H. Fassett and his son Edward F. Fassett as the architects; a Maine Memory Network caption instead says James Cunningham built it.'),

N('boise-city-national-bank','Boise City National Bank (Commercial Club building)','Boise','id','civic','standing',43.61639,-116.20222,'site','view','walk','','1891–1892; 1904–1906',
  'A Richardsonian Romanesque bank of 1891 and 1892 at 8th and Idaho streets, designed by James King after a Chicago design that took Marshall Field\'s wholesale store as its model. Work began in April 1891 and the bank moved in on March 26, 1892. From 1904 Tourtellotte & Co. added a fourth floor and lengthened the building along Idaho Street, and the new top floor was fitted out by Wayland & Fennell for the Boise Commercial Club. The bank failed to open on August 1, 1932; the building has since been called the Baird, Simplot and Capital Security building.',
  look='Four storeys faced entirely in sandstone from the Table Rock quarries above Boise: the plan had been brick with stone trim above a sandstone base, but that was changed a month into the work. One stone over the bank entrance was hauled in at 14,000 pounds. The bank entrance was moved from the corner to 8th Street in 1912. Interior not checked.',
  hook='A sandstone bank whose top floor was built for the town\'s businessmen\'s club.',
  accn='Private office building at 8th and Idaho streets, downtown Boise; look from the sidewalks. Street and garage parking downtown.',
  links=[W('Boise City National Bank'),
         ['Intermountain Histories: Commercial Club floor plan','https://intermountainhistories.org/files/show/3506'],
         ['National Register record 78001030','https://npgallery.nps.gov/AssetDetail/NRIS/78001030']],
  brick='no', arch='James King; Tourtellotte & Co.; Wayland & Fennell',
  archw='Wikipedia: James King designed the building, Tourtellotte & Co. built the fourth floor from 1904, and Wayland & Fennell designed the Commercial Club floor; the National Register record names King and Tourtellotte & Co.'),

N('bradford-house-kingston-ma','Bradford House (Major John Bradford Homestead)','Kingston','south','landmark','standing',41.99712,-70.72389,'area','open','drive','','about 1714; about 1750',
  'A saltbox house at 50 Landing Road, above the Jones River marshes. It was long said to date from 1674 or before 1687, but tree-ring dating gives about 1714 for the oldest, western part; it was doubled in width about 1750 into a two-storey centre-chimney house with a rear lean-to. Used as a two-family house about 1900, it was restored to its 18th-century look in 1921 under George Francis Dow, and the Jones River Village Historical Society owns it as a house museum.',
  look='A two-storey shingled saltbox on a low fieldstone foundation with a central brick chimney. The restoration chose windows to mark the building\'s two dates: diamond-paned casements on the older west side, twelve-over-eight sash on the east. The Register form describes the hall-and-parlour frame and, in the later east rooms, raised panelling on the chimney breasts. An English barn was moved to the grounds in 2002.',
  hook='A house first thought to be from the 1670s, dated by its timbers to 1714.',
  accn='Owned and opened as a museum by the Jones River Village Historical Society. The society\'s old web address now carries unrelated content, so its hours could not be read: hours not checked. Parking was not checked on the map; Landing Road is a residential street.',
  links=[W('Bradford House (Kingston, Massachusetts)'),
         ['National Register record 06000128','https://npgallery.nps.gov/AssetDetail/NRIS/06000128']],
  brick='some', bcol='red', hours='?'),

N('peekskill-downtown-historic-district','Peekskill Downtown Historic District','Peekskill','midh','town','standing',41.29167,-73.91972,'area','public','walk','','early 1800s–1950s',
  'Forty acres of downtown Peekskill round the meeting of Main, Division, South and Park streets, where the Albany Post Road crossed the Danbury Turnpike. Two Hudson Valley houses remain from the early crossroads; after 1830 brick buildings replaced wooden ones along the creek, churches went up by the mid-1800s, and doctors built houses on Main Street ("Doctor\'s Row"). In the 1880s a Moorish Revival tower was raised on a building in the middle of town and has been a landmark since. The district was listed on the National Register in 2005 with 150 contributing buildings.',
  look='Walk Main, Division and South streets: brick commercial blocks, the mid-century churches, the houses of Doctor\'s Row and the Moorish tower at the centre of town. Interiors not checked.',
  hook='A crossroads town of brick blocks under a Moorish tower.',
  accn='Public streets of the City of Peekskill; walk round from the municipal lots and street parking downtown.',
  links=[W('Peekskill Downtown Historic District')],
  brick='?'),

N('peekskill-post-office','United States Post Office, Peekskill','Peekskill','midh','civic','standing',41.28944,-73.92278,'site','view','walk','','1930–1931',
  'A one-storey Colonial Revival post office on South Street, authorized in 1928 and again in 1930, begun that year and opened in 1931, early in the Depression. It was drawn in the Office of the Supervising Architect of the Treasury under James A. Wetmore. Its three arch-headed front windows, in the English Neoclassical manner of Robert Adam, are rare on a New York post office of that date. It was listed on the National Register in 1989.',
  look='Brick laid in English bond with limestone and wood trim, a projecting central bay with three tall arched windows with keystones, behind a row of old oaks. Wikipedia describes a lobby with marble wainscoting and a high plaster ceiling with a deep cornice.',
  hook='',
  accn='A working post office at South Street; look from the sidewalk. Lobby hours were not checked.',
  links=[W('United States Post Office (Peekskill, New York)')],
  brick='?',
  arch='James A. Wetmore', archw='Wikipedia: designed by the Office of the Supervising Architect under James A. Wetmore.'),
]

PIN_NOTES={
 'milwaukee-county-courthouse':'Wikipedia\'s point for the courthouse.',
 'soldiers-monument-davenport-ia':'Wikipedia\'s point, between the cathedral grounds and the high school; the monument itself could not be picked out on the aerial, so the pin marks the site.',
 'lafayette-hotel-portland-me':'Wikipedia\'s point for 638 Congress Street.',
 'boise-city-national-bank':'Wikipedia\'s point for the building at 8th and Idaho streets.',
 'bradford-house-kingston-ma':'Address lookup of 50 Landing Road, about 1 km north of Wikipedia\'s point, which fell in woods. The address point lies by the Jones River with the railroad just south, as the Register form describes the setting, but the house itself could not be picked out on the aerial, so the pin marks the area.',
 'peekskill-downtown-historic-district':'Wikipedia\'s point for the district, in the middle of downtown.',
 'peekskill-post-office':'Wikipedia\'s point for the post office on South Street.',
}
