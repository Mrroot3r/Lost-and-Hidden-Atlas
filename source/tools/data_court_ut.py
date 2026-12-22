# Utah county courthouses the Atlas did not have: Brigham City, Junction, Manti and Coalville. Read from the National Register forms and records,
# Wikipedia, Courthouses.co, the Sanpete Messenger and the pages named at each place.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def NF(u): return ['National Register form', 'https://npgallery.nps.gov/GetAsset/' + u]

BATCH={'key':'court_ut','label':'County courthouses, Utah','added':'2026-12-22 18:16'}

PLACES=[
N('box-elder-county-courthouse-brigham-city','Box Elder County Courthouse','Brigham City','ut','gov','standing',41.51032,-112.01494,'exact','view','drive','','1857 and 1910–1911',
  'Two courthouses in one. The back is the adobe courthouse finished in 1857, after a windstorm knocked down part of its unfinished walls. Settlers paid for it in labor, one man giving ten thousand adobes, and it was also the town\'s church, school, dance hall and theater. The columned front was added in 1910 and 1911 by the local architects Andrew Funk and Carson Wells.',
  look='From Main Street, a brick front with four tall fluted columns, a wide granite stair and a domed clock tower. Walk round to the back for the older part: two stories of stucco over adobe under a hipped roof, with five even windows on each side. By the National Register form most of the 1910 woodwork survives inside and the older rooms are much changed.',
  hook='Behind the columns of 1911 is an adobe courthouse from 1857.',
  accn='The county courthouse, on Main Street in the center of town; the grounds are public. Visiting hours were not checked.',
  links=[W('Box Elder County Courthouse'), NF('61f00999-a6e9-4eda-8f4a-05dadcb99bb2'), NR('88000399','Box Elder County Courthouse')],
  conf='', brick='?', arch='Andrew Funk; Carson Wells', builder='S. A. Sackett', archw='National Register form'),

N('piute-county-courthouse-junction','Piute County Courthouse','Junction','ut','gov','standing',38.23732,-112.22051,'exact','ask','drive','','1903',
  'A county of one or two thousand people voted a courthouse down in 1892 and tried again ten years later, when John Morrill gave the lot. R. C. Watkins of Provo drew the plans for $225, and Young, Allen and Morrill built it for $7,670, making the bricks on the spot. A fire in 1943 damaged the inside. The county moved out near the end of the century and it is now a house rented to family reunions.',
  look='Two stories of red brick on granite slabs, with arched windows and doors, small false towers on three corners and one real tower off to the side. The courtroom is a game room now and still has the judge\'s bench and the jury box.',
  hook='You can rent the whole courthouse, jury box and all.',
  accn='Privately owned and rented by the night, at 21 North Main Street, on U.S. 89 at Center Street; seen from the street, and the inside is for guests.',
  links=[W('Piute County Courthouse'), NF('0aa63b26-fc37-4c38-ba7e-a7f3a0a61cc9'), ['Utah Byway: Piute Heritage Courthouse','https://utahbyway.com/2024/05/post/piute-heritage-courthouse-has-120-years-of-stories-to-tell/'], NR('71000844','Piute County Courthouse')],
  conf='', brick='yes', bcol='red', arch='Richard C. Watkins', builder='Young, Allen and Morrill', archw='National Register form'),

N('sanpete-county-courthouse-manti','Sanpete County Courthouse','Manti','ut','gov','standing',39.26790,-111.63642,'exact','view','drive','','1935–1937',
  'A New Deal courthouse in local stone. Digging began in March 1935, the cornerstone was laid on October 18 and the county moved in the week of December 13, 1937; it cost about $90,000. Who designed it is a small puzzle: the town paper named a Salt Lake firm that the National Register form says never existed, and Courthouses.co names Lorenzo S. Young. The state courts moved to a new building down the street in 2025 and the county offices stayed.',
  look='Smooth cream-colored oolite limestone from local quarries, in three crisp blocks, two stories high. The middle has tall narrow windows with flowers carved round the tops; the sides have wide ones. Big lanterns hang from iron rods at the door. Interior not checked.',
  hook='Nobody is quite sure who designed it.',
  accn='County offices at 160 North Main Street; the grounds are public. Visiting hours were not checked.',
  links=[W('Sanpete County Courthouse'), ['National Register form','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/85000811_text'], ['Courthouses.co','https://courthouses.co/?p=10138'], ['Sanpete Messenger, 2025: the new courthouse','https://sanpetemessenger.com/new-6th-district-courthouse-is-open-to-the-public/'], NR('85000811','Sanpete County Courthouse')],
  conf='mixed', brick='no', bcol='none', arch='Lorenzo S. Young', archw='Courthouses.co names him; the National Register form calls the architect unknown'),

N('summit-county-courthouse-coalville','Summit County Courthouse','Coalville','ut','gov','standing',40.91809,-111.39907,'exact','view','drive','','1903–1904',
  'In 1902 the silver town of Park City tried to take the county seat from Coalville and lost the vote. Within months the county decided to build, and a Park City paper that had fought it ended up saying the plan was just what the county needed. F. C. Woods & Co. of Ogden designed it; a contractor from each town shared the $19,887 job, and the Coalville one owned the quarry.',
  look='A fortress of rough-faced stone with a hipped roof, a stepped gable over a wide arched porch, and a square tower on the south side with four gabled dormers. The addition behind it stands where the 1905 stone jail was. Interior not checked.',
  hook='Coalville won the vote, then built it in stone.',
  accn='The county courthouse, at 60 North Main Street; the grounds are public. Visiting hours were not checked.',
  links=[W('Summit County Courthouse (Utah)'), NF('8144460a-ec6f-4997-91ad-24c96878b5d2'), NR('78002694','Summit County Courthouse')],
  conf='', brick='no', bcol='none', arch='F. C. Woods & Co.', builder='E. J. Beggs and J. H. Salmon', archw='National Register form'),
]

PIN_NOTES={
 'box-elder-county-courthouse-brigham-city':'OpenStreetMap courthouse building, checked on the aerial; the clock tower stands over the front part.',
 'piute-county-courthouse-junction':'The coordinate from Wikipedia, checked on the aerial against the building at Main and Center streets.',
 'sanpete-county-courthouse-manti':'The front building facing Main Street, seen on the aerial; the wings behind it are additions.',
 'summit-county-courthouse-coalville':'The older part of the courthouse, under the green hipped roof nearest Main Street; the light roofs behind it on the aerial are the additions.',
}
