# Iron furnaces, forges and ironworks sites in New York's Taconic iron district, the Hudson valley and western New York:
# a standing furnace stack in Beekman, the Maltby furnace ground at Rudd Pond, the iron hamlet of Dover Furnace, the
# Revolutionary steel works at Wassaic, the plow furnaces of the Roeliff Jansen country, the Spencertown furnace, the forges
# of Orange County that made the Great Chain and that the Crown shut down, and Wayne County's Furnaceville. Most of these are
# marked sites: the marker is what a visitor finds. Read from the Historical Marker Database, the William G. Pomeroy
# Foundation, the towns of Amenia and Beekman, New York State Parks, Ed Kirby's Lost History pages, and Wikipedia.
from data_b import N
from data_ma import W

def HM(n, t): return ['Historical Marker Database: ' + t, 'https://www.hmdb.org/m.asp?m=%d' % n]

BATCH={'key':'furn_nyt_xopt','label':'Iron furnaces, Hudson valley, Taconic district and western New York','added':'2026-12-11 12:00'}

PLACES=[
N('beekman-furnace-ny','Beekman Furnace','Clove Valley, Beekman','midh','industry','ruins',41.63425,-73.69222,'area','view','drive','','1873',
  'Iron ore was mined and smelted in the Town of Beekman from the middle of the 1800s, when Sylvan Lake, Beekmanville and Clove Valley were busy mining communities served by a railroad. The Town of Beekman\'s marker says this 48-foot furnace stack was built in 1873 by the Clove Spring Iron Works; a Waymarking entry adds that it burned anthracite and took about 700 tons of ore a year from the Union Vale mines. The iron industry died out at the end of the 1800s.',
  look='What is left of the furnace stands beside Furnace Road, just off Clove Valley Road, with the town\'s "Site of Beekman Furnace" sign. Wikipedia calls the furnace still intact; the town\'s own history speaks only of remnants that can be seen from Furnace Road. A rise of ground nearby is the bed of the railroad that ran from Hopewell to the Clove (town history).',
  hook='A 48-foot iron furnace stack still standing beside a back road in southern Dutchess.',
  accn='Seen from Furnace Road, a town road. No source read says who owns the ground round the stack or that visitors may walk to it, so look from the road. Nothing has hours.',
  links=[HM(168689,'Site of Beekman Furnace'), ['Town of Beekman: History of Beekman (PDF)','https://townofbeekman.gov/wp-content/uploads/2024/05/History-of-Beekman.pdf'], W('Beekman, New York'), ['Waymarking: Beekman Furnace','https://coord.info/WM1K8Y']],
  conf='mixed', th=None, thn=None, brick='?', hours='',
  builder='Clove Spring Iron Works', archw='Town of Beekman marker: the 48 foot furnace stack was built in 1873 by the Clove Spring Iron Works'),

N('iron-mine-pond-rudd-pond-millerton','Iron Mine Pond and the Maltby furnace site, Rudd Pond','Millerton, North East','hud','industry','ruins',41.97853,-73.50366,'area','public','walk','','1847–1893',
  'Iron ore was dug in this corner of the Taconic hills from the late 1700s; Wikipedia says ore from the bed, then called the Dakin ore bed, was cast into cannon in the Revolution. The park\'s marker says the first iron furnace with a steam-powered bellows was built here in 1847, that Caleb Maltby bought the mine in 1861 and his Maltby Iron Company made iron for railroad car wheels, and that the mine closed in 1884, the Thomas Iron Company working it until 1893. Groundwater then filled the ore bed, making Iron Mine Pond.',
  look='A marker at the end of Rudd Drive, just before the camping area, tells the story. The marker\'s photo caption says the company\'s buildings fell into disrepair and collapsed, and that all that remains is a pile of rubble. The person who listed the marker could not find Iron Mine Pond itself: it cannot be seen from the marker and is not named on maps.',
  hook='The first steam-blown iron furnace, the marker says, now rubble beside a state park pond.',
  accn='Taconic State Park, Rudd Pond Area, 59 Rudd Drive, Millerton (New York State Parks). The park page says it is open all year from sunrise to sunset; a vehicle fee of $7 is taken on weekends from Memorial Day to Labor Day. Where exactly the rubble lies was not found; stay on park ground.',
  links=[HM(314769,'Iron Mine Pond'), ['New York State Parks: Taconic State Park, Rudd Pond Area','https://parks.ny.gov/visit/state-parks/taconic-state-park-rudd-pond-area'], W('North East, New York')],
  conf='mixed', th=None, thn=None, brick='?', hours='Every day, sunrise to sunset (state park)',
  builder='Maltby Iron Company', archw='Park marker: Caleb Maltby bought the mine in 1861 and the Maltby Iron Company made iron for railroad wheels'),

N('dover-furnace-hamlet-ny','Dover Furnace','Dover Furnace, Dover','hud','town','traces',41.68445,-73.58735,'area','view','drive','','1835',
  'Dover Furnace grew up round an iron works set up in 1835; Ed Kirby\'s history of the hamlet says it had four blast furnaces. The Harlem Railroad reached the valley in 1849, and Dover Furnace had its own station on the line, closed between 1959 and 1968 (Wikipedia). In 1941 the dam by the hamlet was changed to drive an electric generating plant. Old limonite ore beds, the Dover mine and Foss\'s ore bed, lie just west and southwest of the hamlet.',
  look='Ed Kirby writes that at the stream crossing on County Route 26 in the hamlet you can see the dam, the remains of a water wheel and other structures, and that the 1835 furnace stood south of the road. The station site is on the south side of the one-lane bridge that carries Route 26 over the railroad; nothing of the station is left.',
  hook='An iron hamlet with four furnaces, now a dam and a wheel on a country road.',
  accn='Seen from County Route 26 (Dover Furnace Road), a public road. The ground round the dam and the furnace site was not checked and is likely private; look from the road. Metro-North trains pass but no longer stop here.',
  links=[['Ed Kirby, Lost History: Dover Furnace','https://losthistory.net/nynjctbotany/lgtofc/doverfurnace.html'], W('Dover Furnace station')],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('steel-works-site-wassaic','Steel Works site (James Reed\'s Revolutionary steel mill)','South Amenia, Wassaic','hud','industry','marker',41.79642,-73.54599,'area','view','drive','','about 1770–1797',
  'About a mile south of Wassaic, a place long called the Steel Works had a forge by 1770 and a furnace and foundry in the Revolution making steel for the army (Wikipedia, Amenia). The Pomeroy Foundation\'s marker names the mill\'s owner as James Reed, about 1775; its research says Reed and Benjamin Ellis made steel here from iron of Livingston\'s furnace at Ancram, that Reed bought the place in 1778, and that the works was idle and in ruins by 1797. The Town of Amenia says Cornelius Atherton made firearms here until 1777.',
  look='A William G. Pomeroy Foundation marker of 2014 on Old Route 22 at Wassaic. Nothing of the works is said to survive. The Steel Works Burying Ground, a small neglected enclosure on the hillside above, on Benson Road, holds the grave of Richard Sackett, Amenia\'s first settler (died 1746), whose stone is lost.',
  hook='Steel for Washington\'s muskets, made from Livingston iron in a Dutchess hollow.',
  accn='The marker stands by Old Route 22, a public road; the mill ground and the burying ground were not checked for ownership, so look from the road. The marker\'s exact position was not found: the pin is at Benson Road, near the burying ground.',
  links=[['William G. Pomeroy Foundation: Steelworks marker','https://www.wgpfoundation.org/historic-markers/steelworks/'], ['Town of Amenia: Hamlets of Amenia','https://ameniany.gov/hamlets-of-amenia'], W('Amenia (town), New York'), ['Interment.net: Steel Works Burying Ground','https://interment.net/data/us/ny/dutchess/steel-works-burying-ground.htm']],
  conf='mixed', th=None, thn=None, brick='no', bcol='none', hours='',
  builder='James Reed', archw='Pomeroy Foundation marker: site of mill owned by James Reed about 1775'),

N('plow-furnace-east-taghkanic','Plow Furnace site, Chrysler Pond outlet','East Taghkanic, Taghkanic','hud','industry','marker',42.11172,-73.64617,'area','view','drive','','1830–1905',
  'A state marker of 1935 says John C. Wheeler set up a plow furnace here on the outlet of Chrysler Pond in 1830, that it made six styles of plows, and that it was abandoned in 1905.',
  look='The 1935 state marker beside County Route 27, with the outlet of Chrysler Pond close by. No source read describes any remains of the furnace.',
  hook='',
  accn='County Route 27, about a third of a mile north of New Forge Road; look from the road. The ground round the outlet was not checked and is likely private.',
  links=[HM(165530,'Plow Furnace (East Taghkanic)')],
  conf=None, th=None, thn=None, brick='?', hours='',
  builder='John C. Wheeler', archw='State marker of 1935: Plow Furnace established 1830 by John C. Wheeler'),

N('plow-furnace-spaulding-gallatin','Plow Furnace site, Spaulding Creek','Gallatin','hud','industry','marker',42.0255,-73.69463,'area','view','drive','','1840–1910',
  'A state marker of 1935 says Moses Spaulding established a plow furnace on Spaulding Creek in 1840 and that it was abandoned in 1910.',
  look='The 1935 state marker on County Route 7 with Spaulding Creek behind it. No source read describes any remains of the furnace.',
  hook='',
  accn='County Route 7, just south of County Route 11, near Pine Plains; look from the road. The creek bank was not checked and is likely private.',
  links=[HM(165655,'Plow Furnace (Spaulding Creek)')],
  conf=None, th=None, thn=None, brick='?', hours='',
  builder='Moses Spaulding', archw='State marker of 1935: Plow Furnace established 1840 by Moses Spaulding'),

N('spencertown-furnace','Spencertown Furnace site','Spencertown, Austerlitz','hud','industry','marker',42.31181,-73.54343,'area','view','drive','','1826–1856',
  'A marker put up in 2022 says Benedict and Cady ran an iron foundry here from 1826 to 1843, making plows and stoves, and that Milo Bemiss then ran it until he drowned in the Green River in 1856.',
  look='The marker on South Street (County Route 7), south of Cross Road, a short way south of the village. No source read describes any remains.',
  hook='',
  accn='South Street, a public road; look from the road. The ground was not checked for ownership.',
  links=[HM(246624,'Spencertown Furnace')],
  conf=None, th=None, thn=None, brick='?', hours='',
  builder='Benedict and Cady', archw='Marker erected 2022 by the Tassinari family: Benedict and Cady operated iron foundry here 1826-43'),

N('furnaceville-iron-furnace-ontario','Furnaceville iron furnace site and the Ontario ore bed','Ontario','wny','industry','marker',43.2514,-77.27479,'area','view','drive','','1811–1880s',
  'In 1811 a Mr. Knickerbocker found iron ore while digging a well beside Bear Creek, and the ore was first dug by hand and shipped out from Bear Creek harbor (Town of Ontario marker). Wikipedia says a thriving smelting trade grew from the find and lasted until past the end of the century. The town\'s second marker says the Furnaceville Iron Company built a blast furnace here in 1880 to make pig iron from ore dug from the local beds. Furnace Road keeps the name.',
  look='Two Town of Ontario markers on Furnace Road: the "Iron Furnace" marker at Bailey Road, and about a mile south, beside Bear Creek at 6584 Furnace Road, the "Iron Ore Bed" marker. No source read says anything of the furnace survives. The town\'s timeline panels at Heritage Square Museum on Ontario Center Road also tell of the iron ore days.',
  hook='Iron ore found while digging a well, and a furnace town named for it.',
  accn='Both markers stand by Furnace Road, a public road; the ground round them was not checked and is likely private, so look from the road.',
  links=[HM(172358,'Iron Furnace'), HM(172360,'Iron Ore Bed'), HM(172822,'Town of Ontario Timeline'), W('Ontario, New York')],
  conf=None, th=None, thn=None, brick='?', hours='',
  builder='Furnaceville Iron Company', archw='Town of Ontario marker: Furnaceville Iron Company built a blast furnace here in 1880'),

N('brewster-forge-site-vails-gate','Brewster Forge site (where the Great Chain was made)','Vails Gate, New Windsor','midh','industry','marker',41.45695,-74.03801,'area','view','drive','','1776–1779',
  'Brewster\'s forge on this road made parts of the chains that the Continental Army stretched across the Hudson from 1776 to 1779 to stop British ships, says the marker the Quassaick Chapter of the Daughters of the American Revolution put up in 1901; a later state marker beside it says the same and names the road for the forge. HMdb adds that the chain across the river at West Point was also made at Brewster\'s forge.',
  look='Two markers side by side on Forge Hill Road (County Route 74): the DAR\'s marker of 1901, "The Forge", and the state\'s "Brewster Forge Site", which is also a memorial to Louis San Giacomo. No remains of the forge are described. Links of the Great Chain can be seen at Fort Montgomery State Historic Site, and thirteen links of the West Point chain at Trophy Point.',
  hook='The forge that made the chain across the Hudson.',
  accn='Forge Hill Road, a county road; look from the road. The ground round the markers was not checked for ownership.',
  links=[HM(8211,'Brewster Forge Site'), HM(8232,'The Forge')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('iron-forge-site-bellvale','Site of Iron Forge, Bellvale','Bellvale, Warwick','midh','industry','marker',41.25296,-74.30789,'area','view','drive','','1745–about 1750',
  'A state marker of 1932 says an iron forge was built here in 1745 and closed about 1750 by Crown order forbidding the manufacture of iron implements in the colonies. Iron Forge Road keeps its name.',
  look='The 1932 state marker at Iron Forge Road and Lower Wisner Road. No source read describes any remains of the forge.',
  hook='A colonial forge the Crown ordered shut.',
  accn='Iron Forge Road at Lower Wisner Road, public roads; look from the road. The ground was not checked for ownership.',
  links=[HM(301891,'Site of Iron Forge')],
  conf=None, th=None, thn=None, brick='?', hours=''),
]

PIN_NOTES={
 'beekman-furnace-ny':'Waymarking coordinate for the furnace remains, about 70 m south of the town marker\'s HMdb position, moved 12 m off a lawn onto Furnace Road; the stack does not show on the aerial (trees, leaves on), so area precision.',
 'iron-mine-pond-rudd-pond-millerton':'HMdb position of the park marker at the end of Rudd Drive; where the rubble and the pond lie was not found, so area precision.',
 'dover-furnace-hamlet-ny':'ArcGIS position for the hamlet of Dover Furnace, moved 21 m off a house lot onto County Route 26; the dam and wheel remains could not be picked out on the aerial.',
 'steel-works-site-wassaic':'ArcGIS position for Benson Road at Old Route 22, near the Steel Works Burying Ground; the marker\'s own position was not found.',
 'plow-furnace-east-taghkanic':'HMdb position of the 1935 state marker on County Route 27.',
 'plow-furnace-spaulding-gallatin':'HMdb position of the 1935 state marker on County Route 7.',
 'spencertown-furnace':'HMdb position of the 2022 marker on South Street.',
 'furnaceville-iron-furnace-ontario':'HMdb position of the Iron Furnace marker at Furnace Road and Bailey Road.',
 'brewster-forge-site-vails-gate':'HMdb position of the state marker on Forge Hill Road, a few metres from the DAR marker.',
 'iron-forge-site-bellvale':'HMdb position of the 1932 state marker, moved 17 m off a house roof onto the road junction of Iron Forge Road and Lower Wisner Road.',
}
