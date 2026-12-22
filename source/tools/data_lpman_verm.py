# Historic mansions, Vermont: the four rows of Wikipedia's list of historic mansions in the United States that the Atlas lacked:
# Wilson Castle in Proctor, Mari-Castle in Randolph, Shelburne Farms and Juniper Hill Farm in Windsor. Read from Wikipedia, the
# National Register records, the Mari-Castle nomination, SAH Archipedia, and the pages of Wilson Castle, Shelburne Farms and the Valley News.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

BATCH={'key':'lpman_verm','label':'Historic mansions, Vermont','added':'2026-12-22 15:38'}

PLACES=[
N('wilson-castle-proctor','Wilson Castle (Johnson\'s Folly)','Proctor','vt','mansion','standing',43.6133,-73.02952,'exact','open','drive','','1880s',
  'Dr. John Johnson, who had practiced in New York and London, spent nearly eight years and about $1,300,000 on this country house in the Green Mountains, and the money ran out: the place was called Johnson\'s Folly and was repossessed. Herbert Lee Wilson, an early AM radio man, bought it in the late 1930s and ran station WHWB from the stable. It has been shown to visitors since 1962. Its own website puts the building in the middle of the 1800s; Wikipedia says 1885, and the architectural guide has the spending stop in 1889.',
  look='Brick trimmed with blue marble and terracotta, with round towers under steep slate cones, big round arches at the carriage porch and in the gables, and an art gallery running off to the north behind four more. Wikipedia counts 32 rooms on three floors, 19 proscenium arches, 84 stained glass windows and 13 fireplaces finished in imported tile and bronze. Giuseppe Chiapini of Bologna painted frescoes on the walls and ceilings.',
  hook='A doctor\'s castle of brick and blue marble, 84 stained glass windows and no money left.',
  accn='Privately run as a house museum at 2970 West Proctor Road. Closed for the winter; its page says it reopens in May 2027 for historical tours and paranormal investigations. It gives no clock hours or prices, so call before you go. Out of season it is private property.',
  links=[W('Wilson Castle'),['Wilson Castle','https://www.wilsoncastle.com/'],['SAH Archipedia: Wilson Castle','https://sah-archipedia.org/buildings/VT-01-RU41']],
  conf='mixed', brick='?', hours='Reopens May 2027; in season closed Tuesdays and Wednesdays; clock hours not given',
  arch='William Pitt Wentworth', archw='Wikipedia\'s list of historic mansions: William Pitt Wentworth; SAH Archipedia: the Boston architect Wentworth'),

N('mari-castle-randolph','Mari-Castle','Randolph','vtc','mansion','standing',43.91815,-72.66675,'exact','view','drive','','1886; enlarged 1894–1895',
  'Albert Brown Chandler was a telegraph operator in the War Department during the Civil War and rose to be president of the Postal Telegraph Company. In 1886 he built this summer place in his home town and named it for his wife, Marilla. Harding and Gooch of New York gave it the castle tower in 1894 and 1895, work the local paper put at $8,000. It was a Catholic seminary from 1939, a retreat house for clergy, a school, and offices after a restoration in 1986 and 1987, and is a home again.',
  look='A round tower with a conical slate cap at the northeast corner, facing the street, and a veranda with turned posts round three sides ending in a covered carriage porch. The brick walls are painted, with a belt of bricks set on the diagonal like saw teeth between the floors. South of the house a stone-arch bridge of about 1895 carries the drive over a little ravine that was mostly dug to make a place for it.',
  hook='The ravine under its stone bridge was dug so there could be a bridge.',
  accn='A private home at 41 South Main Street, not open; the carriage house and chapel behind it have been in business use. The tower front faces the street. Look from the sidewalk.',
  links=[W('Mari-Castle'),['National Register form','https://npgallery.nps.gov/GetAsset/5c4a70f5-af2c-4fb0-a7ec-6d2d311cb14c'],NR('90000796','Mari-Castle')],
  brick='no', bcol='painted',
  arch='Harding and Gooch', archw='National Register form: Harding and Gooch drew the enlargement of 1894 to 1895; it names no architect for the house of 1886'),

N('shelburne-farms-shelburne','Shelburne Farms','Shelburne','vtn','mansion','standing',44.39604,-73.2774,'exact','open','walk','','1886–1903',
  'Dr. William Seward Webb and Lila Vanderbilt Webb began this model farm on Lake Champlain in 1886 and put together 3,800 acres, with grounds by Frederick Law Olmsted and buildings by Robert Henderson Robertson. Webb\'s plan to breed a better horse for Vermont farmers had largely failed by 1904. Descendants turned the place into a nonprofit in 1972; it still works 1,400 acres and teaches farming and conservation. It is a National Historic Landmark.',
  look='The pin is on Shelburne House, now the inn: a shingled cottage grown between 1895 and 1899 into a Y-shaped mansion, then cased in brick in 1903 with stucco and half-timbering in the gables, with a formal garden above the lake. Along the farm roads are the Farm Barn, its main part five stories high round a courtyard of nearly two acres, and the Breeding Barn, whose exercise ring is 375 feet long and which the farm calls the largest open-span wooden structure in America until 1939.',
  hook='A Vanderbilt farm with a five-story barn round a two-acre courtyard, and you can walk in.',
  accn='Run by the nonprofit Shelburne Farms. Park and start at the Welcome Center, 1611 Harbor Road: more than 10 miles of walking trails and the Farm Barn, free or by donation, no dogs. The inn runs from May 7 to October 18 in 2027; a house and garden tour ($15, book ahead) goes on Sunday, Tuesday, Wednesday and Thursday afternoons in season. The Breeding Barn is under repair and opens for events only.',
  links=[W('Shelburne Farms'),['Shelburne Farms: day visit','https://shelburnefarms.org/visit-and-learn/day-visit-mid-may-mid-october'],['Shelburne Farms: Farm Barn','https://shelburnefarms.org/visit-and-learn/our-farm-campus/major-historic-buildings/farm-barn'],['Shelburne Farms: Breeding Barn','https://shelburnefarms.org/visit-and-learn/our-farm-campus/major-historic-buildings/breeding-barn'],['SAH Archipedia: Shelburne House','https://sah-archipedia.org/buildings/VT-01-CH59.2'],NR('80000330','Shelburne Farms')],
  brick='?', hours='Welcome Center daily 9:30 a.m. to 5:30 p.m. April to October, from 10 a.m. November to March',
  th=(44.39618,-73.24734), thn='Welcome Center parking, 1611 Harbor Road',
  arch='Robert Henderson Robertson', archw='SAH Archipedia, the National Register record and the farm\'s own pages: Robert H. Robertson; grounds by Frederick Law Olmsted'),

N('juniper-hill-farm-windsor','Juniper Hill Farm (Maxwell Evarts House, Windsor Mansion Inn)','Windsor','vt','mansion','standing',43.49225,-72.39475,'exact','ask','drive','','1902',
  'The New York lawyer Maxwell Evarts built this summer house on a hilltop above Windsor in 1902 and had two presidents to stay. The family kept it into the 1930s or 1940s; Wikipedia\'s article, its list and a rental page give three different years. Since then it has been a nursing home, a restaurant and an inn, was on the television show Hotel Hell in 2012, reopened as the Windsor Mansion Inn in 2016, and was for sale with 18 rooms and 14 acres in 2019.',
  look='A big U-shaped Colonial Revival house of wood, two and a half stories, on the crest of the hill. Fluted Doric columns are left from an open colonnade.',
  hook='A hilltop house that hosted two presidents, then a reality show.',
  accn='Private, at the top of Juniper Hill Road in woods, and not seen from a public road on the aerial. It has been listed lately as a whole-house rental for groups, so booking it may be the way in; whether it still runs as an inn was not confirmed. Do not go up the drive without asking.',
  links=[W('Juniper Hill Farm-Maxwell Evarts House'),['Valley News, March 2019: the inn on the market','https://vnews.com/2019/03/23/windsor-mansion-inn-has-ties-to-new-york-yankees-executive-24255813/'],['Rental listing with a short history','https://www.vrbo.com/1720263'],NR('88001044','Juniper Hill Farm, Maxwell Evarts House')],
  conf='mixed', brick='no', bcol='none',
  arch='Maxwell Evarts; Harvey Ayers', archw='National Register record names both under architects; Evarts was also the owner'),
]

PIN_NOTES={
'wilson-castle-proctor':'On OpenStreetMap\'s building; the state aerial shows the long towered house there.',
'mari-castle-randolph':'On the house with the round tower and front walk, close to the street; Wikipedia\'s coordinate is in woods behind it.',
'shelburne-farms-shelburne':'On Shelburne House, the inn, from OpenStreetMap; the Y shape shows on the state aerial. The parking point is the lot beside the Welcome Center on the same aerial.',
'juniper-hill-farm-windsor':'Wikipedia\'s coordinate, which is on the U-shaped hilltop house on the state aerial.',
}
