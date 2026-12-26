# December 26, 2026: two houses on Thurlow Terrace, at the north edge of Washington Park in Albany, that the owner of the
# Atlas photographed on December 25, 2026 and sent with "Add your photo" from two pins of his own. Which houses they are
# was settled from the number on one door, OpenStreetMap's buildings beside the pins, and the descriptions of 8 and 10
# Thurlow Terrace in the National Register form for the Washington Park Historic District, which match the photographs.
# Present owners are left out on purpose. Not checked: either house inside, what 10 Thurlow Terrace is used for now, and
# whether 8 Thurlow Terrace's door is open outside the lounge hours on the hotel's own page.
from data_b import N
def L(t,u): return [t,u]
BATCH={'key':'alb_thurlow_vqhm','label':'Albany: two houses on Thurlow Terrace','added':'2026-12-26 17:27'}
NRHP=L('National Register of Historic Places form: Washington Park Historic District','https://npgallery.nps.gov/GetAsset/c2f12fe1-6091-4847-9d9c-99f8f1269b7d')
WPHD=L('Wikipedia: Washington Park Historic District (Albany, New York)','https://en.wikipedia.org/wiki/Washington_Park_Historic_District_(Albany,_New_York)')
AOA=L('All Over Albany: 10 Thurlow Terrace (2013)','http://alloveralbany.com/archive/2013/07/18/10-thurlow-terrace')
BRICK=L('BrickStory: 10 Thurlow Terrace','https://brickstory.com/details/timeline/332')
WGNA=L('WGNA radio: Haunted Castle for Sale in Albany\'s Washington Park (2013)','https://wgna.com/haunted-castle-for-sale-in-albanys-washington-park')
WRIGHT=L('Times Union: Not Wright, a famed architect\'s brush with Albany (2013)','https://www.timesunion.com/living/article/Not-Wright-4279510.php')
ARGUS19=L('Times Union: Albany boutique hotel will be blast from past (2019)','https://www.timesunion.com/business/article/Upcoming-Albany-boutique-hotel-will-be-blast-from-14844180.php')
LOUNGE=L('The Argus Hotel: Cocktail Lounge (hours)','https://www.theargushotel.com/lounge')
PLACES=[
N('charles-ladow-house-albany','Charles LaDow House (The Castle), 10 Thurlow Terrace','Albany','alb','mansion','standing',42.65935,-73.77403,'exact','view','walk','','about 1891',
  'A grey stone house with a round tower, at the north edge of Washington Park, often called The Castle. It was built for Charles LaDow, an inventor of farm machinery, and designed by Ernest Hoffman, who also designed the firehouse where Western and Washington avenues meet. The National Register form dates it about 1891 and All Over Albany says 1891; BrickStory gives 1892 and a radio station\'s story of 2013 gives 1895. Thurlow Terrace and Englewood Place were where the most imposing mansions, with carriage houses behind them, went up along the western end of the park. By 1972 the State University of New York owned this house and three of its neighbours. It was offered for sale off and on from 2009.',
  'From Thurlow Terrace: walls of rough-faced grey stone, a tall round tower with a flat top and a low turret with a cone-shaped roof beside it, a bowed window on a pierced stone balcony over the arched double door, a green copper finial like a fleur-de-lis on the peak of the slate roof, and a stone carriage porch over the drive with a brick carriage house behind.',
  'A stone "castle" with a round tower and a copper finial on Washington Park.',
  'Private property: look from the street and do not walk up the drive. Park on the streets nearby where the signs allow.',
  [NRHP,AOA,BRICK,WGNA,WPHD],conf='mixed',brick='no',tip='2026-12-25',arch='Ernest Hoffman',archw='All Over Albany (2013): "It was designed by Ernest Hoffman, who also designed the nearby firehouse at Western and Washington."',stars=4,starsw='A stone house like a small castle, with a tower and a copper finial'),
N('8-thurlow-terrace-albany','8 Thurlow Terrace (the old bishops\' house)','Albany','alb','mansion','standing',42.65960,-73.77382,'exact','open','walk','','about 1920',
  'A brick house on Washington Park that was nearly a Frank Lloyd Wright. In 1913 Wright drew a low Prairie style house of brick and stucco for this lot for Jerome Mendelson, a manufacturer of household cleaners, among them Bab-O. It was never built; the Times Union reports the story that Mrs. Mendelson did not like it. Mendelson hired Lewis Colt Albro, formerly of McKim, Mead & White, instead, who gave the family a much more traditional house with a slate roof and dormers. The National Register form dates it 1920 and calls it French Revival. It was the residence of Albany\'s Catholic bishops until 1957, then served the State University of New York, later held law offices, and is now The Argus Hotel, named after the old Albany Argus newspaper.',
  'From Thurlow Terrace: dark red brick under a tall slate roof of several colours with three dormers, clustered brick chimneys at both ends, lower wings under long sloping roofs, and a doorway of veined white stone with two columns, a carved band and a half-round top holding a blank shield, with the number 8 over the door.',
  'Frank Lloyd Wright drew a house for this lot. This one was built instead.',
  'A small hotel with a cocktail lounge that is open to the public in the afternoons and evenings; see the hours. At other times see it from the street. The hotel\'s parking is for its guests; park on the streets nearby where the signs allow.',
  [NRHP,WRIGHT,WPHD,ARGUS19,LOUNGE],brick='yes',bcol='red',tip='2026-12-25',arch='Lewis Colt Albro',archw='Times Union (2013): "Mendelson instead hired Lewis Colt Albro, formerly of McKim, Mead and White in New York"',stars=3,hours='Cocktail lounge: Mon 3–6 pm, Tue–Thu 3–8 pm, Fri and Sat 3–9 pm; closed Sun'),
]
PIN_NOTES={
 'charles-ladow-house-albany':'OpenStreetMap\'s building named the Charles LaDow House on Thurlow Terrace.',
 '8-thurlow-terrace-albany':'OpenStreetMap\'s building for 8 Thurlow Terrace.',
}
