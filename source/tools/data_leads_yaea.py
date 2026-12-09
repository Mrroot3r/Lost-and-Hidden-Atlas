# December 9, 2026: a leads session (tools/leadq.py next 16), four places from leads that stood up, in New Orleans,
# Philadelphia, Sioux Falls and Southbridge, Massachusetts. Each began as a name in one of the Old World Exploration videos;
# the video is a tip and nothing here rests on it. Facts come from sources opened in this session: Wikipedia read as raw text,
# SAH Archipedia, the museum's own visitor page, the University of Pennsylvania's facilities page, the National Park
# Service's Register record, HMdb and the Massachusetts Civil War Monuments Project. Red brick from the sources' words or a Commons picture of the place (Hayden Hall, the Southbridge monument);
# none left unsettled.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'leads_yaea','label':'Leads finished: New Orleans, Philadelphia, Sioux Falls and Southbridge','added':'2026-12-09 15:51'}
PLACES=[
N('delgado-museum-new-orleans','Isaac Delgado Museum of Art (New Orleans Museum of Art)','New Orleans','la','civic','standing',29.98643,-90.09343,'exact','open','walk','','1911',
  'The city\'s oldest fine arts museum, paid for by the sugar broker Isaac Delgado, who gave $150,000 and his collection and asked City Park for a site; the park gave him the circle at the end of what became Lelong Avenue. Samuel A. Marx of Chicago (Lebenbaum and Marx) won the design competition in 1910, and the museum opened on December 11, 1911. Delgado was too ill to attend and died on January 4, 1912. It took its present name, the New Orleans Museum of Art, later; wings were added in 1971 and 1993.',
  'A Beaux-Arts front of cream Bedford, Indiana, limestone: a recessed portico of six Ionic columns between two pavilion wings with pyramid roofs of green tile, a low parapet of carved anthemia, and panels high on the wings copied from the Parthenon frieze. Inside, galleries surround a two-storey skylit sculpture hall with a balcony on Ionic columns; the 1993 addition at the back lets the old outer walls be seen from inside (SAH Archipedia). The museum is open to visitors for a fee; the Besthoff Sculpture Garden beside it is free.',
  'A sugar broker\'s gift: a Greek temple for art at the end of an avenue of oaks.',
  accn='Run by the New Orleans Museum of Art, One Collins Diboll Circle, in City Park. Admission is charged (Louisiana residents get Wednesdays free, and youth 19 and under are free, the museum\'s page says). The museum\'s page says parking is always free on Lelong Drive and the streets round the museum inside City Park. Closed New Year\'s Day, Martin Luther King Day, Endymion Saturday, Lundi Gras, Mardi Gras, Thanksgiving and Christmas. Hours from the museum\'s visitor page.',
  hours='Tuesday to Sunday 10 a.m. to 5 p.m., Wednesday 12 to 7 p.m.; closed Monday',
  links=[W('New Orleans Museum of Art'),L('SAH Archipedia: New Orleans Museum of Art (Isaac Delgado Museum of Art)','https://sah-archipedia.org/buildings/LA-02-OR75'),L('New Orleans Museum of Art: Hours and Admission','https://noma.org/visit/visitor-information/')],
  brick='no',arch='Samuel A. Marx; Lebenbaum and Marx',archw='SAH Archipedia: "1911, Samuel A. Marx for Lebenbaum and Marx"; "Samuel Marx of Chicago won the design competition in 1910". Wikipedia says the building was partly designed by Benjamin Morgan Harrod, former chief engineer of New Orleans.'),
N('hayden-hall-penn-dental-hall','Hayden Hall (old Dental Hall), University of Pennsylvania','Philadelphia','pae','inst','standing',39.95123,-75.1913,'exact','view','walk','','1894–1895',
  'Penn\'s first building made for its dental school, designed by Edgar V. Seeler: SAH Archipedia dates it 1894, the university\'s facilities page says built in 1895. Its second-floor hall was lined with dental chairs facing the north light of the big windows. When the dental school moved to a larger building at 40th and Spruce in the early twentieth century, the old Dental Hall became the studio of Penn\'s architecture school, where Louis Kahn studied and, in the 1950s, Robert Venturi and Ian McHarg taught. It is now the home of the Department of Earth and Environmental Science.',
  'A building that SAH Archipedia compares with H. H. Richardson\'s Sever Hall at Harvard, with paired bays across the front and large windows; its materials are given as limestone and brick, and the university calls it a handsome red design. Interior not checked.',
  'The dental school where Louis Kahn later learned architecture.',
  accn='University of Pennsylvania building at 3320 Smith Walk (240 South 33rd Street), on the campus walk west of 33rd Street; seen from the walk. It is a working department building, so going in was not checked. Parking on campus not checked.',
  links=[L('University of Pennsylvania Facilities: Hayden Hall','https://facilities.upenn.edu/maps/locations/hayden-hall'),L('SAH Archipedia: Hayden Hall (Dental School)','https://sah-archipedia.org/node/18548')],
  conf='mixed',brick='yes',bcol='red',arch='Edgar V. Seeler',archw='SAH Archipedia: "1894, Edgar V. Seeler".'),
N('presentation-childrens-home-sioux-falls','Presentation Children\'s Home','Sioux Falls','sd','inst','standing',43.53966,-96.75189,'exact','view','drive','','1938–1940',
  'A Catholic orphanage and school built for about 70 children left homeless when the Little Flower orphanage at Turton burned in March 1932. Works Progress Administration workers built it to a design by the Sioux Falls firm Hugill and Blatherwick, the WPA and the city paying half the cost; it went up from November 10, 1938 to July 26, 1940 and opened on September 15, 1940. The Presentation Sisters closed it on September 2, 1966; the school board then used it for classrooms, and later the Southeastern Vocational Technical Institute. It was listed on the National Register in 1993.',
  'A three-storey building with touches of Collegiate Gothic: a ground storey faced in concrete block and two upper storeys of red brick up to a concrete-capped parapet, with a brick chimney on the west side. It stands on a hill, so the back door on the west is in the basement (Wikipedia). What it is used for now was not found; interior not checked.',
  'A WPA-built orphanage raised after another one burned.',
  accn='At 701 South Western Avenue. Seen from the street only; who owns it now and what it is used for were not found. Street parking not checked.',
  links=[W('Presentation Children\'s Home'),L('National Register record 92001852','https://npgallery.nps.gov/AssetDetail/NRIS/92001852')],
  brick='yes',bcol='red',arch='Hugill & Blatherwick',builder='Works Progress Administration',archw='Wikipedia: "Local architectural firm Hugill & Blatherwick designed the building, and WPA workers provided the labor"; the Register record names Hugill & Blatherwick and the Works Progress Administration.'),
N('southbridge-soldiers-sailors-monument','Southbridge Soldiers and Sailors Monument','Southbridge','worc','curio','standing',42.07358,-72.0345,'exact','public','walk','','1914',
  'The town\'s Civil War memorial, dedicated on July 4, 1914 and carrying 292 names of men who served. Edward H. Kavanagh designed it, and Kavanagh Brothers of Quincy, stone cutters born in Southbridge, built it. The statue of a young recruit marching forward is an original design found nowhere else in Massachusetts, unusual at a time when monument statues were cast again and again for many towns.',
  'A statue of a marching soldier in fatigue uniform with a blanket roll, on a monument inscribed "To the men of Southbridge who served their country in the war for the preservation of the Union 1861 – 1865 Erected by The Town of Southbridge A.D. 1914" (as HMdb gives it), with name plaques.',
  'A one-of-a-kind Civil War soldier designed by a Southbridge-born stone cutter.',
  accn='In front of Southbridge Town Hall, 41 Elm Street, on the front lawn of the town\'s own building (the Massachusetts Civil War Monuments Project gives the place as in front of Town Hall, and HMdb says the town erected it); seen at any time from the Elm Street sidewalk. Downtown street parking (not checked).',
  links=[L('Massachusetts Civil War Monuments Project: Kavanagh Bros (Southbridge monument)','https://macivilwarmonuments.com/tag/kavanagh-bros/'),L('HMdb: Southbridge Civil War Memorial','https://www.hmdb.org/m.asp?m=122587')],
  brick='no',bcol='none',arch='Edward H. Kavanagh',builder='Kavanagh Bros.',archw='Massachusetts Civil War Monuments Project: "Edward H. Kavanagh, design; Kavanagh Bros. of Quincy, contractor".',
  stone='To the men of Southbridge who served their country in the war for the preservation of the Union 1861 – 1865 Erected by The Town of Southbridge A.D. 1914',stonew='HMdb marker page 122587, which quotes the inscription (capitals as HMdb gives them)',
  apart='southbridge-town-hall: the monument stands in front of the town hall; the hall is the building, this is the Civil War memorial on its lawn'),
]
PIN_NOTES={
 'delgado-museum-new-orleans':'OpenStreetMap point for the museum, One Collins Diboll Circle; looked at on the aerial.',
 'hayden-hall-penn-dental-hall':'OpenStreetMap building at 240 South 33rd Street (Department of Earth and Environmental Science); looked at on the aerial.',
 'presentation-childrens-home-sioux-falls':'OpenStreetMap building named Presentation Children\'s Home, 701 South Western Avenue; looked at on the aerial.',
 'southbridge-soldiers-sailors-monument':'Coordinates given by the Massachusetts Civil War Monuments Project (42°04\'24.9"N 72°02\'04.2"W), in front of the town hall; looked at on the aerial.',
}
