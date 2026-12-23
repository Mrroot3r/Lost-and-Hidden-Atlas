from data_b import N
from data_ma import W
BATCH={'key':'rock_tac','label':'Carved rocks, falls & caves: Capital District and Taconics','added':'2026-12-23 05:22'}
def HM(n,t): return ['HMdb: '+t,'https://www.hmdb.org/m.asp?m='+n]
def AE(n,t): return ['Altamont Enterprise: '+t,'https://altamontenterprise.com/node/'+n]
PLACES=[
N('indian-ladder-tory-cave-thacher','Indian Ladder and the Tory Cave, Thacher State Park','Voorheesville','albco','rock','standing',42.65547,-74.01687,'site','public','walk','','Tory hideout 1777; road up the cliff 1821; park 1914',
  'The old way up the Helderberg cliff was a ladder made of a notched tree, or so the story goes; some local writers doubt it. A road was cut up through the cliff about 1820 and carried traffic until 1921, and by then a wooden ladder rebuilt for visitors had made the name famous. In a cave in the cliff, says the state marker, a Loyalist named Jacob Salisbury hid during the Revolution while he raided nearby farms, until smoke rising through a natural chimney gave him away. The story is told that he was tried and hanged there; an older marker calls him a spy. Emma Treadwell Thacher gave the first 350 acres, and the park was dedicated in 1914.',
  'A path along the foot of the limestone cliff, past the Tory Cave, with markers that tell the story. One of them shows the drawing of the cave by Verplanck Colvin that Harper\'s printed in October 1869.',
  'A smoking chimney in the cliff gave away the man who hid here.',
  'State park, 830 Thacher Park Road, open sunrise to sunset; $6 a car from May 1 to October 31. The Indian Ladder Trail below the cliff closes for the winter (it was closed on November 17 in 2026) and sometimes for falling rock: check the park\'s page. The rim and its overlooks stay open. The larger Hailes Cave farther along the cliff, whose mouth is covered with old visitors\' names, is closed to the public.',
  [HM('12728','Tory Cave'),HM('77125','Indian Ladder'),W('Tory Cave (Albany, New York)'),AE('3979','the Indian Ladder'),AE('25715','Climbing back in time on the Indian Ladder trail'),['NYS Parks: Thacher State Park','https://parks.ny.gov/visit/state-parks/thacher-state-park']],
  conf='mixed',th=[42.65492,-74.01795],thn='Indian Ladder parking area',brick='no',hours='Park sunrise to sunset, all year; Indian Ladder Trail closed in winter'),
N('clarksville-cave','Clarksville Cave','Clarksville','albco','rock','standing',42.57839,-73.96649,'exact','public','walk','','names from 1811 on',
  'Nearly a mile of stream cave under a hamlet, with three entrances. People have been signing it for more than two centuries: Wikipedia gives 1811 as the oldest date found on its walls, and a letter of 1818 describes a visit. The Altamont Enterprise names an E. Brinley of 1839 cut above a pool and "D.C. Gould August 12, 1864" on a prominent wall. The owner led lantern tours in the 1800s. What were called Gregory\'s and Ward\'s caves were found to be one cave in the dry summer of 1962.',
  'A short wooded preserve with trails and the rocky cave mouths; in wet weather one of them turns into a spring. The old names are inside, for equipped cavers only.',
  'Visitors signed the walls in 1811, 1839 and 1864.',
  'The Clarksville Cave Preserve of the Northeastern Cave Conservancy, with parking on Route 443 behind the hamlet. The grounds are open 7 AM to 11 PM. The cave itself is closed from October 1 to April 30 for hibernating bats. In season it needs no permit for ordinary groups of 3 to 15, but each person needs a helmet with a chin strap and three lights, and clothing must be decontaminated against white-nose syndrome. The passages can fill suddenly with water: a wild cave, not a tour. New carving is strongly discouraged.',
  [['Northeastern Cave Conservancy: Clarksville Cave Preserve','https://necaveconservancy.org/preserves/clarksville/'],W('Clarksville Cave'),AE('51378','Clarksville Cave')],
  th=[42.57669,-73.96532],thn='Ward-Gregory Caves parking',brick='no',hours='Preserve 7 AM to 11 PM; cave closed October 1 to April 30'),
N('secret-caverns-howes-cave','Secret Caverns','Howes Cave','scho','rock','standing',42.70934,-74.39189,'site','open','drive','','found 1928; open since 1929',
  'Two cows wandered toward cool air in the summer of 1928 and fell into a hole, and that is how this cave was found. Roger Mallery, the engineer who had fitted out Howe Caverns, bought it and opened it in 1929; the first visitors went down on ropes. It was a fallout shelter from 1961 to 1971. Two men who came over from Howe Caverns after being fired there, Kurt Piller and Todd DelMarter, painted the wild billboards that made it known. The log lodge burned in a 1995 arson, never solved in the accounts read, and was rebuilt.',
  'Hand-painted billboards on the roads for miles around. Below the lodge, 103 steps lead to a narrow stream passage and, at the end, a 100-foot waterfall underground.',
  'Found by two unlucky cows; ends at a 100-foot waterfall underground.',
  'Private show cave at 671 Caverns Road, seen by guided tour, about half a mile of walking there and back with tight and low spots; no wheelchairs or strollers. The cave\'s page gives no closing date for the season, and Roadside America says April to December, so call before a winter trip: 518-296-8558.',
  [['Secret Caverns','https://secretcaverns.com/'],W('Secret Caverns'),['Roadside America: Secret Caverns','https://www.roadsideamerica.com/cave/']],
  brick='no',hours='Tours hourly: Mon to Fri 11 to 3, Sat and Sun 10 to 4 (2026); call in winter'),
N('coopers-cave-south-glens-falls','Cooper\'s Cave','South Glens Falls','sar','rock','standing',43.30573,-73.64079,'site','view','walk','','visited by Cooper 1824; novel 1826',
  'James Fenimore Cooper came to the falls with four young English travellers, in 1824 by the markers here and 1825 by the village\'s page. One of them, Edward Stanley, later Prime Minister, told him it was the place for a novel. Two years later The Last of the Mohicans hid its heroes in this cave from their pursuers. It is a passage right through a limestone island, open at both ends. Tourists climbed down to it by wooden steps, then iron ones, then a circular stair on the 1913 viaduct, which was used until 1961.',
  'The dark mouth of the cave in the limestone below Glens Falls, seen from a platform under the road bridge, with panels about the book and the bridges.',
  'The real hideout in The Last of the Mohicans.',
  'There is no way down to the cave now: look from the village\'s viewing platform below the Cooper\'s Cave Bridge on Saratoga Avenue. Free. The village says it is open Memorial Day to October 31, 9 AM to 8 PM.',
  [HM('273630','Cooper\'s Cave'),HM('148661','Cooper\'s Cave'),['Village of South Glens Falls: Cooper\'s Cave','https://villageofsgfny.gov/coopers-cave/']],
  conf='mixed',brick='no',hours='Platform 9 AM to 8 PM, Memorial Day to October 31'),
N('vromans-nose-fulton','Vroman\'s Nose','Fulton','scho','rock','standing',42.58963,-74.3547,'site','public','hike','','raid 1780; saved in the 1980s',
  'A hill that ends in a 600-foot cliff over the Schoharie flats, with a bare top planed smooth by the ice and known as the Dance Floor. The farmland below, called Vrooman\'s Land, was raided on August 9, 1780. A hotel on top was planned in the 1930s and dropped. When a restaurant was proposed in the early 1980s, local people formed a corporation and bought the hill to keep it as it was. It now belongs to the state.',
  'A flat stone floor on the edge of the cliff, with the whole valley spread out below.',
  'A glacier-polished "dance floor" on the edge of a 600-foot cliff.',
  'State land, the 139-acre Vroman\'s Nose Unique Area. The Nose Loop Trail climbs about 600 feet and shares part of the way with the Long Path. Keep well back from the edge. No camping.',
  [W('Vroman\'s Nose'),HM('252630','Vroman\'s Nose'),['The Catskill Geologist: Vroman\'s Nose','https://thecatskillgeologist.com/?p=2836']],
  th=[42.59451,-74.35801],thn='Vroman\'s Nose lot',brick='no'),
]
PIN_NOTES={
 'indian-ladder-tory-cave-thacher':'The coordinate in the Wikipedia article on the Tory Cave, on the cliff line on the bare-earth laser map; the marker stands about 25 m away.',
 'clarksville-cave':'The Ward entrance as OpenStreetMap maps it; the pit shows on the bare-earth laser map.',
 'secret-caverns-howes-cave':'The OpenStreetMap point for Secret Caverns, in the drive by the lodge.',
 'coopers-cave-south-glens-falls':'The cave entrance as OpenStreetMap maps it, on the rock island beside the road bridge.',
 'vromans-nose-fulton':'Moved about 85 m north from the Wikipedia coordinate, which falls below the cliff, to the flat summit behind the cliff edge as the bare-earth laser map shows it.',
}
