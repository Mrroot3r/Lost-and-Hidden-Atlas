# December 7, 2026: three places from the leads queue (tools/leadq.py), each read from its own sources:
# Wikipedia as raw text, the Los Angeles Daily Mirror, Water and Power Associates, The Henry Ford's own pages and the
# National Park Service's pages for Fort Union Trading Post.
from data_b import N
from data_ma import W

def L(t, u): return [t, u]

BATCH = {'key': 'leads_jsac', 'label': 'Leads settled, December 7 (jsac)', 'added': '2026-12-07 20:57'}

PLACES = [
N('first-national-bank-hollywood','First National Bank Building (Hollywood)','Los Angeles','ca','civic','standing',34.10171,-118.33843,'site','view','walk','','1927–1928',
  'A thirteen-story bank and office tower at the northeast corner of Hollywood Boulevard and Highland Avenue, designed by Meyer & Holler, the firm behind the nearby Chinese and Egyptian theatres. Work began in the autumn of 1927 on the site of an older two-story First National Bank; the offices opened to tenants on July 1, 1928 and the bank branch on November 17, 1928. When finished it was the second tallest building in Los Angeles. It is a contributing building in the Hollywood Boulevard Commercial and Entertainment District, listed on the National Register in 1985, and has stood empty for years (Wikipedia says since 2008).',
  'The stepped tower over the corner and a facade mixing Art Deco and Gothic: medieval figures including gargoyles, floral patterns, medallions, and relief panels of Copernicus and Columbus. The Daily Mirror describes a terra cotta and brick facade. The building is closed; the interior was not checked.',
  'The bank tower that has stood empty on Hollywood and Highland for years.',
  'Privately owned and closed. Seen from the public sidewalks of Hollywood Boulevard and Highland Avenue. Who owns it now was not checked.',
  [W('First National Bank Building (Hollywood, California)'),
   L('Los Angeles Daily Mirror: First National Building banks on Hollywood\'s future (2014)','https://ladailymirror.com/2014/07/28/mary-mallory-hollywood-heights-first-national-building-banks-on-hollywoods-future/'),
   L('Water and Power Associates: Early views of Hollywood','https://waterandpower.org/museum/Early_Views_of_Hollywood_(1920_+)_5_of_12.html')],
  brick='?', hours='', arch='Meyer & Holler',
  archw='Wikipedia and the Los Angeles Daily Mirror (2014) both name Meyer and Holler as the architects; the Mirror calls them architects/contractors'),
N('detroit-central-market-greenfield-village','Detroit Central Market vegetable shed','Dearborn','mi','civic','standing',42.30651,-83.22919,'site','open','walk','','1860–1894; Belle Isle 1894–2003',
  'Detroit built this open-air vegetable shed in 1860 for the market behind its city hall on what is now Cadillac Square; the architect, John Schaffer, had trained in Munich. Farmers, gardeners and florists sold there from 1861 to 1892. When the city pulled down the other market buildings in 1894 the shed was moved to Belle Isle, where it served as a shelter, a stable and a storage building; turning it into a riding stable meant raising the roof and bricking in the walls. Slated for demolition, it was bought by The Henry Ford in 2003, taken down with every timber numbered and put up again in Greenfield Village.',
  'The rebuilt shed holds 7 of its 11 original bays, about half of the original columns and about 80 percent of the wooden framing, according to The Henry Ford. It stands inside Greenfield Village, a ticketed outdoor museum.',
  'A Detroit market shed that spent 110 years as a stable on Belle Isle.',
  'Owned by The Henry Ford and inside Greenfield Village in Dearborn: paid admission (members free), parking at the village. The village is open by season, generally April to November, with days that vary; hours from the Greenfield Village page.',
  [L('The Henry Ford: Built to Serve, Detroit Central Market','https://www.thehenryford.org/collections/explore/articles/built-to-serve-detroit-central-market'),
   L('The Henry Ford: Detroit Central Market in Greenfield Village','https://thehenryford.org/visit/greenfield-village/detroit-central-market'),
   L('The Henry Ford: Greenfield Village hours','https://www.thehenryford.org/visit/greenfield-village/')],
  brick='?', hours='Generally April to November, 9:30 a.m. to 5 p.m.; days vary through the season', arch='John Schaffer',
  archw='The Henry Ford, "Built to Serve: Detroit Central Market": "The architect, John Schaffer, had trained in Munich, Bavaria."'),
N('fort-union-trading-post-nd','Fort Union Trading Post','Williston','nd','fort','standing',47.99934,-104.04065,'site','open','walk','','1828–1867; rebuilt from 1986',
  'The busiest fur trading post on the upper Missouri, built in 1828 or 1829 near the mouth of the Yellowstone for John Jacob Astor\'s American Fur Company and run until 1867. It was named a National Historic Landmark in 1961. The National Park Service began rebuilding parts of it on the remnants of the old fort in the winter of 1986, from archaeological digs and drawings made at the post in 1851; the rebuilt manager\'s house opened in the summer of 1987.',
  'What stands is a partial reconstruction on the original site, not the old fort: the red-roofed Bourgeois House (the visitor centre and museum), and the trade house, trade room and clerk\'s office, open by season. Admission and parking are free.',
  'The fur trade\'s great post on the upper Missouri, rebuilt on its own foundations.',
  'A National Park Service site on State Highway 1804, about 25 miles from Williston, right at the Montana line. Admission and parking free. The hours given are the winter schedule from the park\'s October 2023 notice; summer hours were not checked. The park\'s hours page could not be read when this was written.',
  [W('Fort Union Trading Post National Historic Site'),
   L('National Park Service: Fort Union Trading Post','https://www.nps.gov/places/fort-union-trading-post-national-historic-site.htm'),
   L('National Park Service: winter schedule from October 9, 2023','https://www.nps.gov/fous/learn/news/fort-union-announces-winter-schedule-beginning-october-9-2023.htm'),
   L('National Park Service: Plan your visit','https://www.nps.gov/fous/planyourvisit/index.htm')],
  th=[48.00036,-104.04517], thn='Fort Union visitor parking (Montana side of the line)',
  brick='?', hours='Winter (from October): Wednesday to Sunday 9 a.m. to 5 p.m. Central; summer hours not checked'),
]

PIN_NOTES = {
 'first-national-bank-hollywood': 'Address point for 6777 Hollywood Boulevard from the ArcGIS geocoder, at the corner of Hollywood and Highland. On the aerial it falls on the corner building northeast of the intersection.',
 'detroit-central-market-greenfield-village': 'OpenStreetMap building mapped as Detroit Central Market inside Greenfield Village; on the aerial it sits on a long open-sided shed roof.',
 'fort-union-trading-post-nd': 'OpenStreetMap point for Fort Union Trading Post, matching the Wikipedia coordinate; on the aerial it is on the Bourgeois House inside the rebuilt stockade. Parking is the OpenStreetMap lot about 350 m west, across the state line in Montana.',
}
