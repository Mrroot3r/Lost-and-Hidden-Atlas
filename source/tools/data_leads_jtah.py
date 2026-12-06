# December 6, 2026: four places from the leads queue (a scheduled leads session). Each began as a lead: a name heard
# in a video, or a row in an earlier session's note; the lead and the video are tips only. Every fact below comes from
# the sources linked on each place: the Buffalo Architecture and History pages for 320 Porter Avenue (Holy Angels
# Academy, now D'Youville's Koessler Administration Building); the church's own centennial bulletin of October 11, 2026
# (First United Methodist, Manhattan, Kansas); the National Park Service's Great Basin pages and Wikipedia (Johnson
# Lake Mine); the Canadian Register of Historic Places, Wikipedia and the Yvette Moore Gallery's own page (Moose Jaw
# Land Titles Building). Red brick for Holy Angels is from the Commons photograph of the Koessler Administration
# Building (red brick walls under a mansard roof); the Johnson Lake Mine is 'no' (log, by its sources); the others are '?'.
# Pins are address points and the Wikipedia point, each looked at on the aerial.
from data_b import N
from data_ma import W
BATCH={'key':'leads_jtah','label':'Leads settled December 6, 2026','added':'2026-12-06 13:49'}
BAH='https://buffaloah.com/a/porter/320/320.html'
FUMC='https://irp.cdn-website.com/98a6de1d/files/uploaded/October+11+-+100th+anniversary.pdf'
PLACES=[
N('holy-angels-academy-koessler-buffalo','Holy Angels Academy (Koessler Administration Building, D\'Youville)','Buffalo','wny','civic','standing',42.90257,-78.89081,'exact','view','walk','',
  '1874–1908',
  'Holy Angels Academy, a boarding and day school for girls founded in 1861 by the Grey Nuns, opened this building in January 1874. Five years to the day after the opening, a fire gutted the floors above the second, and the building could not be used for ten months. A west wing followed in 1881 and an east wing in 1900. In 1908 a college department was added, chartered that April, and D\'Youville became the first college for women in Western New York; a new wing along Prospect Avenue held it. The academy moved to North Buffalo in 1930, and the building is now D\'Youville University\'s Koessler Administration Building.',
  look='A Second Empire building with mansard roofs and dormers, a cornice on modillions with dentils, keystones, corbels, corner quoins and Medina sandstone steps. Only the near-square middle of the Porter Avenue front, about four windows either side of the entrance, is the 1874 building; the wings are later. The Prospect Avenue wing holds the Victorian auditorium now used as the Kavinoky Theatre. Interior not checked.',
  hook='The 1874 girls\' academy that grew into the first women\'s college in Western New York.',
  accn='D\'Youville University owns it; a working university building at 320 Porter Avenue. Look from Porter and Prospect Avenues; whether the public may go in was not checked. Street parking; rules not checked.',
  links=[['Buffalo Architecture and History: Holy Angels Academy / Koessler Administration Building',BAH],
         W('Holy Angels Academy (Buffalo, New York)')],
  brick='yes',bcol='red'),
N('first-united-methodist-manhattan-ks','First United Methodist Church, Manhattan','Manhattan','ks','worship','standing',39.17973,-96.56570,'exact','open','walk','',
  '1925–1926',
  'The Methodists of Manhattan, whose founders in 1855 and 1856 included men who pushed for the college that became Kansas State University, built a stone church at Juliette and Pierre streets, used from 1858, and a second church at Sixth and Poyntz, dedicated in 1880. The present sanctuary, designed by the architect Clarence Johnson, was begun with a bequest of $16,000 in 1925 and dedicated in October 1926. The cornerstone of the 1880 church is kept by the Poyntz Avenue doors; its time capsule was opened in June 2025.',
  look='The 1880 cornerstone near the Poyntz Avenue doors by the office. Inside, 40 stained-glass window panels of saints\' and prophets\' emblems; two were found in the coal room and put back. Some of what was in the time capsule is shown in a case near the sanctuary elevators.',
  accn='An active United Methodist church at Sixth Street and Poyntz Avenue. Service times are from the church\'s own bulletin of October 11, 2026. Street parking downtown; rules not checked.',
  links=[['First United Methodist Church: 100 years in the sanctuary (bulletin, October 11, 2026)',FUMC],
         ['First United Methodist Church Manhattan: mission and history','https://firstunitedmethodistchurchmanhattan.snappages.site/mission-and-vision']],
  brick='?',hours='Sunday 8:45 a.m. (contemporary) and 11 a.m. (traditional)',
  arch='Clarence Johnson',archw='The church\'s centennial bulletin, October 11, 2026: "Architect, Clarence Johnson, designed our third church"'),
N('johnson-lake-mine-great-basin','Johnson Lake Mine','Great Basin National Park','nv','industry','ruins',38.94262,-114.29466,'area','public','hike','',
  '1912–1935',
  'A tungsten mine high on the east side of the southern Snake Range. Alfred Johnson filed a claim in 1909 and opened the mine in 1912; ore was carried by an aerial tram to a terminal, carried by mule about a kilometre to a log mill, and hauled out by way of Garrison, Utah, to the railroad. Tungsten went into alloy steel during the First World War. A snowslide destroyed the tram terminal in the 1930s and the mine closed.',
  look='Ruined log cabins, a log ore mill, a stable, the remains of the aerial tramway, mining equipment and dumps round Johnson Lake, almost 11,000 feet up. The Park Service asks visitors not to go into or disturb the historic structures.',
  hook='A tungsten mine of the First World War at nearly 11,000 feet.',
  accn='Great Basin National Park (National Park Service). No road reaches it: the Park Service gives the hike from Snake Creek Trailhead as 8.0 miles and 2,520 feet of climb on one page and 7.4 miles round trip and over 2,700 feet on another. The trailhead is at the end of Snake Creek Road, about 12 miles of graded gravel with little room for trailers; the road closes each fall at the park boundary and reopens in spring or summer as the snow clears, so check the park\'s road status first. Parking at the trailhead is limited.',
  links=[W('Johnson Lake Mine Historic District'),
         ['National Park Service: Johnson Lake Historic Mining District','https://www.nps.gov/grba/learn/historyculture/johnson-lake-historic-mining-district.htm'],
         ['National Park Service: hike to Johnson Lake from Snake Creek','https://www.nps.gov/thingstodo/hike-johnson-lake-snake-creek.htm'],
         ['National Park Service: Snake Creek Road','https://www.nps.gov/places/snake-creek-road.htm']],
  conf='mixed',th=[38.92632,-114.25170],thn='Snake Creek Trailhead',brick='no'),
N('land-titles-building-moose-jaw','Land Titles Building, Moose Jaw (Yvette Moore Gallery)','Moose Jaw','sk','civic','standing',50.39276,-105.53693,'exact','open','walk','',
  '1910',
  'The province built this land registry in 1910, when settlers were pouring into the region and the town\'s population was doubling. The Regina firm of Storey and Van Egmond designed it and the Navin Brothers of Moose Jaw built it, on a contract of $35,920 let in July 1910; it was in use by the end of that year and was enlarged in 1922. Until 1998 it was the only one of eleven surviving land titles buildings in Saskatchewan still doing its first job. Restoration began in January 1999, and it is now the Yvette Moore Gallery.',
  look='A one-storey building of brick and Tyndall stone, with fan-shaped windows, Doric columns and a heavy cornice. Inside, copper doors and window frames uncovered by paint stripper during the restoration, and some of the original steel cabinets.',
  hook='A fireproof 1910 land registry, now an art gallery.',
  accn='The Yvette Moore Gallery, a private gallery and café at 76 Fairford Street West, downtown. Hours are from the gallery\'s own page, which gives no days. Street parking; rules not checked.',
  links=[W('Land Titles Building (Moose Jaw)'),
         ['Canadian Register of Historic Places: Moose Jaw Land Titles Building','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=2189'],
         ['Yvette Moore Gallery: our building','https://www.yvettemoore.com/our-building/']],
  brick='?',hours='Gallery 11 a.m. to 4 p.m., café 11 a.m. to 3 p.m. (days not given)',
  arch='Storey and Van Egmond',builder='Navin Brothers',archw='Canadian Register of Historic Places: "designed by prominent Regina architects Storey and Van Egmond and built by the Navin Brothers"'),
]
PIN_NOTES={
 'holy-angels-academy-koessler-buffalo':'The address point for 320 Porter Avenue, on the building; OpenStreetMap maps the Koessler Administration Building 10 m away.',
 'first-united-methodist-manhattan-ks':'The address point for 612 Poyntz Avenue, which OpenStreetMap gives for the church.',
 'johnson-lake-mine-great-basin':'The point of an earlier note, 80 m from Wikipedia\'s point for the historic district; the mine works spread over about 100 acres, so the pin marks the district round the lake. The aerial shows only snow and conifers there; neither the lake nor the cabins could be picked out, so the pin is an area pin. The trailhead tile shows the Snake Creek lot at the road end.',
 'land-titles-building-moose-jaw':'The address point for 76 Fairford Street West.',
}
