# December 3, 2026: a fourth scatter of places across British Columbia, claimed with tools/choose.py --thinnest (bc had
# 112 places). Ten places spread over the province, none near the cities already covered: the Gitwangak fort site on the
# Skeena, Kiix?in on Barkley Sound, the Powell River company town, the railway museum in
# Cranbrook, the Cape Mudge lighthouse on Quadra Island, Ashcroft Manor on the Thompson, SGang Gwaay on Haida Gwaii, the
# Phoenix ghost town in the Boundary country, St. Ann's Academy in Victoria and the Hedley Mascot Mine.
# Sources read in this session: Wikipedia (tools/wiki_raw.py), the Canadian Register of Historic Places (historicplaces.ca,
# for the three national historic sites and the Powell River and St. Ann's listings) and BC Parks' Coquihalla Canyon page.
# Operators' own pages mostly would not open, so hours are not given. Nothing was checked on the ground.
from data_b import N
from data_ma import W
BATCH={'key':'bc_wdnh','label':'British Columbia: a fourth scatter','added':'2026-12-03 12:32'}

PLACES=[
N('gitwangak-battle-hill','Gitwangak Battle Hill (Kitwanga Fort)','Kitwanga','bc','fort','ruins',55.12045,-128.01705,'site','view','drive','forts','18th century–1835',
  'The remains of a hilltop fort of the Gitwangak people on the Kitwanga River. According to legend the warrior Nekt built it. The Register says it was occupied from at least the 18th century and held five longhouses on the summit inside a palisade. The Gitwangak used it while raiding settlements along the Skeena River and the coast, and it was burnt and abandoned about 1835. It became a national historic site in 1971.',
  'A large steep-sided mound beside the Kitwanga River, with the pits where the longhouses stood and the line of the defences on top. The Register lists the remains of the longhouses and palisade, the water pits made by diverting the river, and the surviving Gitwangak totem poles among the features that matter. Wikipedia says the village below has poles raised between 1840 and 1942 that tell the fort\'s story.',
  'A fort on a hill with the longhouse pits still in the ground, and totem poles in the village below.',
  'The site is Gitwangak land and a national historic site. The Register says remains of the fort can be seen from the road. OpenStreetMap maps a small parking area beside Kitwanga North Road at the foot of the site (used here as the parking point). Whether there are set visiting hours, a guide or rules on the hill was not checked: ask at the Gitwangak band office before going up, and keep to what is signed.',
  [W('Kitwanga'),['Canadian Register of Historic Places: Gitwangak Battle Hill','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=7633']],
  th=[55.12041,-128.01503],thn='Parking area by Kitwanga North Road (mapped in OpenStreetMap)',
  brick='no', hours='?'),

N('kiixin-village-fortress','Kiix?in Village and Fortress','Bamfield','bc','town','ruins',48.81291,-125.17299,'area','ask','hike','','1800–1890',
  'The old capital village of the Huu-ay-aht, a Nuu-chah-nulth First Nation, on the shore of Barkley Sound. The Register says it is the only known First Nations village on the southern British Columbia coast, out of more than a hundred, that still has significant standing traditional architecture, and that people lived here for almost 3,000 years. By the 1880s the Nuu-chah-nulth had moved away from the village, but the site is still used for food gathering and for ceremony. It became a national historic site in 1999.',
  'The Register describes ten house sites in the main village, eight of them with the post-and-beam frames of big houses, some carved, standing or fallen, and the outlines of five houses on three platforms at the fortress on the headland, with two sandy beaches below that were used to land canoes. The site is sacred to the Huu-ay-aht today.',
  'The only village on the south coast with its big-house frames still standing.',
  'The site is Huu-ay-aht land and is sacred to them. OpenStreetMap maps it on the East West Connector Trail near Bamfield. How visitors are allowed to come, any guide, fee or hours were not checked (the Huu-ay-aht First Nations page the Register links to could not be opened): ask the Huu-ay-aht First Nations before going, and do not walk in on your own. No parking point is given.',
  [['Canadian Register of Historic Places: Kiix?in Village and Fortress','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=16368']],
  conf='mixed',brick='no', hours='?'),

N('powell-river-townsite','Powell River Townsite Historic District','Powell River','bc','town','standing',49.8733,-124.55121,'area','view','drive','','1911–1955',
  'A company town laid out by the Powell River Company in 1911 beside its pulp and paper mill. The Register says the plan was put into effect by George F. Hardy, a New York engineer, and later enlarged by the architect John McIntyre, and that the 1910–1911 plan is intact. More than 97 percent of the buildings there date from before 1940, and about 400 of the original houses still stand together. It became a national historic site in 1995.',
  'A grid of streets climbing the hill behind the mill, with standard-plan wooden houses grouped by the class of worker they were built for, sports fields, a golf course, and the company\'s hotel (the Rodmay), boarding house, hospital, churches, bank, store and community centre (Dwight Hall). Earlier houses are in a plain Arts and Crafts style and houses of the 1920s in a Tudor Revival style, with a few later buildings in a modern style. The pin is at Dwight Hall, which is only one building in the district; the mill itself is not part of the site.',
  'A whole planned mill town still standing in its original grid.',
  'The streets are public and the houses are private homes, owned by their residents: look from the street. Dwight Hall is mapped in OpenStreetMap as a community centre on Walnut Street. Hours of the hall and of any visitor centre were not checked. Parking on the street; no parking point is given.',
  [['Canadian Register of Historic Places: Powell River Townsite Historic District','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=10728']],
  conf='mixed',brick='no', hours='?'),

N('st-anns-academy-victoria','St. Ann\'s Academy','Victoria','bc','inst','standing',48.41904,-123.36375,'exact','view','walk','','1871–1973',
  'A convent school built by the Sisters of St. Ann, who came to Victoria from Quebec in 1858. The first part of the present building went up in 1871, with additions in 1886 and 1910. It was the largest building in British Columbia in 1871 and stayed the tallest masonry building in Victoria for most of its history. It closed as a school in 1973. It became a national historic site in 1989.',
  'The long brick-clad building with its formal driveway, rows of trees, hedges and the perimeter wall. Inside, the chapel is the original timber Roman Catholic cathedral of Victoria, built in 1858 by Brother Charles Michaud and moved here in 1886; the Register values its well-preserved interior. The grounds hold a formal allée, a novitiate garden and about 100 original fruit trees.',
  'A Quebec convent school on the Pacific coast, with Victoria\'s first cathedral inside it.',
  'The building stands in the middle of the city on Humboldt Street. A photograph on Wikimedia Commons (2010) of the entrance sign reads "Grounds open dawn to dusk" and "Historic Chapel and interiors open 1-4 pm Thursday to Sunday"; that is a photo of a sign, not the operator\'s own page, so check before going. Ownership today not checked. Street and public parking nearby; no parking point is given. Brick colour not stated by the Register (it says "brick-clad").',
  [['Canadian Register of Historic Places: St. Ann\'s Academy','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=9351']],
  conf='mixed',brick='?', hours='?'),

N('hedley-mascot-mine','Hedley Mascot Mine','Hedley','bc','industry','ruins',49.37089,-120.04755,'site','ask','hike','','1936–1949',
  'A gold mine and its mill, clinging to a cliff above Hedley in the Similkameen valley. Hedley Mascot Gold Mines built a concentrator by the creek and an aerial tramway that carried three-ton buckets of ore down a mile of cable from the mine half a kilometre above, with the loaded descending buckets powering the cable. Production began in 1936; the company abandoned the mine in 1949 and a later operator left in 1955. In the 1990s the province bought the site, stabilized the structures, and opened it for tours in 2004; the tours stopped in 2017.',
  'Wikipedia describes the standing mill and tramway structures on the cliff and a narrow-gauge track once used by battery locomotives to haul ore to the hoppers. What is left now, and what can be seen from the ground, were not checked.',
  'A gold mine and mill stacked up a cliff, joined by a cable tram.',
  'Wikipedia says the province bought and stabilized the site, that tours ran from 2004 to 2017, and that a 2021 provincial grant to the band was meant to bring a reopening in 2023. Whether it has reopened, who runs it now, and its hours were not checked: ask the Snaza\'ist Discovery Centre in Hedley before going, and do not go up alone. The pin is the site mapped in OpenStreetMap on the Donkey Trail.',
  [W('Hedley Mascot Mine'),W('Hedley, British Columbia')],
  conf='mixed',brick='?', hours='?'),

N('cranbrook-history-centre','Cranbrook History Centre (Canadian Museum of Rail Travel)','Cranbrook','bc','rail','standing',49.51078,-115.77405,'site','open','drive','stations','1898–',
  'A museum of old luxury railway passenger cars in Cranbrook, the Canadian Pacific Railway\'s divisional centre on the Crowsnest route after 1898. It began in 1976 as a group that bought an out-of-service rail car to turn into a gallery and found it was a dining car of the short-lived Trans-Canada Limited (1929–1931). The museum opened in 1977. It now keeps 28 railway cars, 13 of them open to the public, and shows regional history in the original 1898 Cranbrook freight shed.',
  'Restored passenger cars from different eras (1886, 1907, 1929 and 1936) showing how long-distance travel looked, in the 1898 freight shed beside the CPR yards, with a siding behind the museum where excursion trains pull up. Wikipedia says the cars are in continued restoration and need a permanent roof.',
  'Deluxe hotels on wheels, kept beside the railway that ran them.',
  'A museum, so open at set times, but its days and times and the admission fee were not read: the museum\'s own site would not show them to the tool. Check with the museum before going. It stands downtown by the railway yards on Highway 3/95. Street parking and a lot on 2nd Street South are mapped nearby; the museum\'s own lot not checked.',
  [W('Cranbrook History Centre')],
  conf='mixed',brick='?', hours='?'),

N('cape-mudge-lighthouse','Cape Mudge Lighthouse','Quadra Island','bc','light','standing',49.99856,-125.19553,'exact','view','drive','','1916',
  'A concrete lighthouse tower on the southern tip of Quadra Island, marking the passage off Campbell River. The first light here was a wooden two-storey building with a lantern on its roof, built in 1898; it later housed the assistant keeper and was pulled down after 1949. The present lighthouse opened in 1916. From 1936 to 1985 the station took the daily water temperature and salinity readings for the Department of Fisheries and Oceans, an unbroken 49-year record.',
  'The tower itself; the light is still working. Nothing is said in the sources read about the keepers\' houses or the buildings around it, or about whether visitors can go inside.',
  'A 1916 concrete lighthouse whose keepers logged the sea\'s temperature every day for 49 years.',
  'A working Canadian Coast Guard light station on Quadra Island, reached by ferry from Campbell River. Whether the public can enter the grounds or the tower was not checked; treat it as look-from-outside. The pin is the Wikipedia coordinate for the lighthouse and was not compared with a map of the road. No parking point given.',
  [W('Cape Mudge Lighthouse')],
  conf='mixed',brick='no', hours='?'),

N('ashcroft-manor-ranch','Ashcroft Manor','Cache Creek','bc','landmark','standing',50.71872,-121.32813,'site','view','drive','','',
  'A ranch beside the Trans-Canada Highway, 11 km south of Cache Creek, founded by Clement Francis Cornwall (later Lieutenant-Governor of British Columbia) and his brother Henry Pennant Cornwall. Wikipedia says that in the Cornwalls\' day it was one of the centres of British-style country life in the Interior, famous for fox-hunting parties, a pack of hounds and race horses, and for drawing the province\'s high society. The nearby village of Ashcroft and the Cornwall Hills take their names from the ranch.',
  'The main house and the old ranch buildings, which Wikipedia calls an historic site, beside the highway and west of the Canadian Pacific main line. Which buildings stand now, the dates they were built and whether anything is open to visitors were not checked.',
  'A fox-hunting country house in the dry hills of the British Columbia interior.',
  'Ownership and visiting arrangements were not checked, so treat it as view-only from the road and do not go onto the property. The ranch\'s own web site could not be reached. The coordinate is the one in the Wikipedia article, not checked against a building.',
  [W('Ashcroft Manor Ranch')],
  conf='lead',brick='?', hours='?'),

N('sgang-gwaay-ninstints','SG̱ang Gwaay (Ninstints)','Haida Gwaii','bc','town','ruins',52.09889,-131.2175,'area','permit','boat','','',
  'The site of a Haida village on a small island at the south end of Haida Gwaii. Wikipedia says that trade with European ships began in 1787, that the 1862 smallpox epidemic greatly reduced the people, that by 1875 the site was used mainly as a camp, and that by 1878 everyone who remained had moved to Skidegate. It is a UNESCO World Heritage Site and a national historic site, and Wikipedia says it has the largest collection of Haida totem poles still standing where they were raised.',
  'Mortuary and house poles in their original places along the beach, left by the Haida to weather and fall in the rain forest. Haida Watchmen are stationed at village sites like this one to see that visitors behave properly.',
  'Totem poles left standing where they were raised, slowly returning to the forest.',
  'Inside Gwaii Haanas National Park Reserve and Haida Heritage Site, on Haida land. It can be reached only by boat or aircraft. The rules, permits and fees that apply were not checked: plan the trip through Parks Canada and the Haida Nation before going. Do not land without the Watchmen\'s permission. No parking point.',
  [W('Ninstints')],
  conf='mixed',brick='no', hours='?'),

N('phoenix-ghost-town','Phoenix Ghost Town','Greenwood','bc','town','traces',49.1,-118.58333,'area','ask','drive','','1891–1919',
  'A copper-mining town in the Boundary country, 11 km east of Greenwood, once called the highest city in Canada at 1,412 m. Copper was found here in 1891; the town took its name in 1898 when its first post office opened, and it had electricity, a hospital, an opera house and a newspaper by the early 1900s. The Granby company\'s Phoenix Mine closed on June 14, 1919. In 1920 wrecking crews hauled away the churches, halls, stores, rink and hospital to be rebuilt in other towns. An open pit mine worked here in the 1950s until 1978 and buried or bulldozed what was left.',
  'Very little of the town is left. Wikipedia names one relic, the First World War cenotaph, and says locals have restored the pioneer cemetery. What the open-pit mine left and whether the sites of the town can be walked were not checked.',
  'The biggest ghost town Canada had ever seen, then mined away.',
  'The pin is the Wikipedia coordinate for the town and is a general area, not a building. Who owns the land and whether the cenotaph and cemetery are open to visitors were not checked. A road from Greenwood leads up to it; road condition not checked. No parking point given.',
  [W('Phoenix, British Columbia')],
  conf='mixed',brick='?', hours='?'),
]

PIN_NOTES={
 'gitwangak-battle-hill':'The point is the site\'s record in OpenStreetMap, on the hill beside Kitwanga North Road; the Wikipedia point for Kitwanga is the village, not the fort.',
 'kiixin-village-fortress':'The point is the archaeological site mapped in OpenStreetMap on the East West Connector Trail near Bamfield; the aerial shows only forest there, so it marks the general area.',
 'powell-river-townsite':'The point is Dwight Hall, mapped in OpenStreetMap, at the middle of the old townsite; the district is wider than the pin.',
 'st-anns-academy-victoria':'The point is the building mapped in OpenStreetMap at 835 Humboldt Street, the address the Register gives.',
 'hedley-mascot-mine':'The point is the mine site mapped in OpenStreetMap on the Donkey Trail above Hedley.',
 'cranbrook-history-centre':'The point is the coordinate in Wikipedia\'s article, not checked against the building.',
 'cape-mudge-lighthouse':'The point is the coordinate in Wikipedia\'s article for the lighthouse.',
 'ashcroft-manor-ranch':'The point is the coordinate in Wikipedia\'s article for the ranch, not checked against a building.',
 'sgang-gwaay-ninstints':'The point is the coordinate in Wikipedia\'s article for the village site; the aerial shows only forest, so it marks the general area.',
 'phoenix-ghost-town':'The point is the coordinate in Wikipedia\'s article for the town; it marks the general area only.',
}
