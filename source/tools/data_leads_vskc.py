# December 31, 2026: two places from the leads queue (six leads drawn). Each fact comes from a page, survey record or picture opened in this session.
# Sources: the historical marker's page (HMdb), the Porter County GenWeb picture page, the maker's own pages, the Illinois survey (HARGIS) and
# an 1885 county history and church manual. Pins checked on dated aerials. Not checked: the Register form for the Valparaiso works (not online),
# and when the columned front and steeple of the Geneseo church were built.
from data_b import N
def L(t,u): return [t,u]
BATCH={'key':'leads_vskc','label':'Leads settled: a Valparaiso factory with a water tower and a white-steepled church in Geneseo','added':'2026-12-31 18:08'}
PLACES=[
N('chicago-mica-anco-factory-valparaiso','The American Factory (Chicago Mica and ANCO works)','Valparaiso','in',
  'industry','standing',41.46450,-87.06630,'exact',
  'open','walk',
  '','1906–1950s',
  'Factories have stood here since a woolen mill was put up in 1866. The Chicago Mica Company took over the site in the 1890s (the county history page says it bought the buildings in 1899, the marker says about 1894), and the works passed to Continental Diamond Fibre and then to the Anderson Company, maker of ANCO windshield wipers. The National Register form, as quoted on the marker page, dates the development of the present factory from about 1906 to the 1950s. It stood mostly empty from the mid-1980s until Journeyman Distillery restored it, and it was listed on the National Register in December 2023.',
  'Red brick factory walls with steel-framed windows, and a tall rusty water tower that now carries the distillery\'s name. The distillery, brewery and restaurant are open to the public; the maker says it offers tours and tastings.',
  'An old wiper-blade works, water tower and all, that you can walk into.',
  'Run by Journeyman Distillery, 258 South Campbell Street. A business: go in during opening hours. The company says it is open 362 days a year; its restaurant, Union Hall, serves brunch Saturday and Sunday from 10 to 2 (Central time). Check the company\'s site before going.',
  [L('Journeyman: its Valparaiso campus','https://www.journeyman.com/valparaiso/'),
   L('Journeyman: groundbreaking at the old ANCO factory','https://www.journeyman.com/press/journeyman-breaks-ground-in-valparaiso/'),
   L('Historical Marker Database: The American Factory Building','https://www.hmdb.org/m.asp?m=308610'),
   L('Porter County GenWeb: the Chicago Mica Company','https://inportercounty.org/PhotoPages/Valparaiso/Businesses/Valparaiso-Businesses012.html')],
  stars=3,
  brick='yes', bcol='red',
  hours='362 days a year; brunch Sat and Sun 10 to 2'),
N('first-congregational-church-geneseo','First Congregational Church','Geneseo','il',
  'worship','standing',41.44945,-90.15604,'exact',
  'open','drive',
  '','1855–1856',
  'The Congregationalists were Geneseo\'s first church, organized in September 1836 by colonists before they left New York. They worshipped in cabins, a schoolhouse and an academy building until this house was built in the pastorate of Rev. S. H. Waldo, which began in January 1855; it was dedicated on May 28, 1856. A county history of 1885 says it was then thought the finest church building west of Chicago.',
  'A brick church with a porch of tall white columns under a gable and a high white steeple, as the state survey photographed it in the early 1970s. The steeple still showed on a 2022 aerial picture. The survey calls the style Greek Revival; a photograph of about 1910 shows both. Whether they date from the 1850s was not checked. Interior not checked.',
  'Columns and a tall white spire on a downtown corner.',
  '101 West Pearl Street, a working church of the United Church of Christ. The church\'s own page gives Sunday worship at 9 a.m. and a lift entrance on the southwest side. Outside that, look from the street.',
  [L('First Congregational Church: worship','https://www.fccgeneseo.org/worship-with-us'),
   L('Henry County GenWeb: history of Geneseo\'s churches (1885)','https://henry.illinoisgenweb.org/history-of-geneseo-churches.html'),
   L('Henry County GenWeb: manual of the First Congregational Church','https://henry.illinoisgenweb.org/manual-of-the-first-congregational-church.html'),
   L('Illinois historic sites survey (HARGIS)','https://dnrhistoric.illinois.gov/preserve/hargis.html')],
  stars=3,
  brick='?',
  hours='Worship Sundays 9 a.m.'),
]
PIN_NOTES={
 'chicago-mica-anco-factory-valparaiso':'The pin is on the long factory wing by the water tower, beside South Campbell Street, on an aerial picture of March 2026.',
 'first-congregational-church-geneseo':'The state survey\'s point for 101 West Pearl Street; a 2022 aerial picture shows the steeple there.',
}
