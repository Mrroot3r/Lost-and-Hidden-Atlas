# December 11, 2026: a "leads" session (PROMPTS.md job 3), sixteen leads from the queue. Sources read: Wikipedia
# (House Island, Maine; Conner Prairie; Frank R. Lautenberg Post Office and Courthouse; Hadley House and Grist Mill),
# Lost New England for First Congregational, Fall River; the Rosenberg Library and Galveston Monthly (two articles)
# for the Galveston Cotton Exchange; NJIT's DANA record and the District of New Jersey's historical society for the
# Newark post office and courthouse; Conner Prairie's own visit page for its hours; National Register records.
from data_b import N
from data_ma import W
BATCH={'key':'leads_fnqs','label':'Leads: Fort Scammell, Fall River\'s First Congregational, Galveston\'s Cotton Exchange, Newark\'s post office and courthouse, the Conner House','added':'2026-12-11 02:06'}

def L(t,u): return [t,u]

PLACES=[
N('fort-scammell-house-island','Fort Scammell, House Island','Portland','mes','fort','ruins',43.65278,-70.20972,'site','boat','boat','forts','1808–1903',
  'A harbour fort built in 1808 by Henry A. S. Dearborn on the west side of House Island, with Fort Preble across the channel, to guard the main ship channel into Portland. It began as a round battery of masonry for fifteen guns and a mortar, with a wooden blockhouse behind. Thomas Lincoln Casey, later known for the Washington Monument, rebuilt it from 1862 to a design unique in the country: two stone-and-brick bastions of casemates joined by earth walls; a third bastion was never finished. Earthworks for big Rodman guns were begun in the 1870s and left part done. It was listed as disarmed in 1903; two anti-aircraft emplacements were added in 1917. Wikipedia notes the name is also spelled Scammel.',
  look='The stone and brick bastions and earth walls on the west end of House Island, seen from the water. The island\'s 1907 immigration quarantine station buildings are on the east side.',
  accn='House Island is privately owned and used for summer rentals: public access is prohibited except for tours the owners agree to on request (Wikipedia). Look at the fort from a boat in Portland Harbor; which public shore or ferry route gives the best view was not checked.',
  links=[W('House Island (Maine)')],
  brick='some'),
N('first-congregational-church-fall-river','First Congregational Church','Fall River','south','worship','standing',41.70548,-71.15270,'area','view','walk','','1913–',
  'Fall River\'s First Congregational Church was gathered in 1816 and worshipped for most of the 1800s at North Main and Elm Streets. This granite Gothic Revival church, given by the parishioner Sarah S. Brayton and designed by the Boston firm Shepley, Rutan & Coolidge, was dedicated on January 9, 1913, the 97th anniversary of the church\'s founding. It is a contributing building of the Highlands Historic District.',
  look='A granite Gothic church with its parish house, in the Highlands neighbourhood a little below the old B.M.C. Durfee High School (now a courthouse). Lost New England, comparing a photograph of about 1913 with 2020, says the outside has hardly changed.',
  accn='Lost New England called it an active congregation in its 2020s photograph; service times were not found on any page read. Look from the street; city street parking.',
  links=[L('Lost New England: First Congregational Church, Fall River','https://lostnewengland.com/?p=21128')],
  brick='no',arch='Shepley, Rutan & Coolidge',archw='Lost New England: designed by the Boston firm of Shepley, Rutan & Coolidge'),
N('galveston-cotton-exchange-1941','Galveston Cotton Exchange Building','Galveston','tx','civic','standing',29.30709,-94.79210,'exact','view','walk','','1941–',
  'The Galveston Cotton Exchange, founded on May 6, 1873, was the first cotton exchange in Texas. Its first building on this corner of 21st Street and Mechanic (Avenue C), by Gibbs and Moser, opened in December 1878 with a ball in an exchange hall 83 by 63 feet; it was damaged in the 1900 hurricane and given a fourth storey. It was razed about 1940, and this building, designed by the Galveston architect Ben Milam, went up in 1941; the Rosenberg Library calls it Art Deco and Galveston Monthly "modernistic". The spot cotton market closed in 1967, and after years as offices and storage and then empty, it was made into 21 apartments, opened in 2025, keeping its granite tiles and glass block.',
  look='A four-storey building at 2102 Mechanic Street, on the northwest corner of 21st Street. The 1878 trading bell of the old exchange is in the Rosenberg Library\'s collection.',
  accn='Private apartments: look from Mechanic and 21st Streets downtown. Street parking.',
  links=[L('Rosenberg Library Museum: Galveston Cotton Exchange','https://www.rosenberg-library-museum.org/treasures/galveston-cotton-exchange'),L('Galveston Monthly: Galveston Cotton Exchange Building','https://galvestonmonthly.com/history/Apr2025/cotton.html'),L('Galveston Monthly: The Cotton Exchange (apartments)','https://galvestonmonthly.com/history/Sept2025/cotton.html')],
  brick='?',arch='Ben Milam',archw='Rosenberg Library and Galveston Monthly: designed by the Galveston architect Ben Milam'),
N('lautenberg-post-office-courthouse-newark','Frank R. Lautenberg Post Office and Courthouse','Newark','njn','civic','standing',40.7306,-74.173,'exact','view','walk','','1933–1935',
  'A New Deal post office and federal courthouse for the District of New Jersey: its cornerstone was laid in 1933 and it was finished in 1935. NJIT\'s architecture record calls it Classical Revival, a Beaux-Arts scheme pared down for Depression budgets, faced in Indiana limestone. It was renamed for Senator Frank Lautenberg in 2000. The newer Martin Luther King, Jr. Federal Building and Courthouse of 1992 stands beside it.',
  look='The limestone federal building filling a downtown block by Federal Square, next to the 1992 courthouse at 50 Walnut Street. The inside was redone several times from the 1960s to 1979 and was not checked.',
  accn='A working federal court and post office: look from the street. Entry is through federal security; post office hours were not checked. Downtown parking garages and street parking.',
  links=[W('Frank R. Lautenberg Post Office and Courthouse'),L('NJIT DANA: U.S. Post Office and Court House, Newark','https://dana-legacy.njit.edu/items/show/131'),L('Historical Society of the U.S. District Court for New Jersey: Newark','https://www.historynjdc.org/courthouses/newark')],
  brick='no'),
N('william-conner-house-fishers','William Conner House (Conner Prairie)','Fishers','in','landmark','standing',39.98453,-86.02886,'area','open','drive','','1823–',
  'A two-storey Federal-style brick house built in 1823 on the terrace above the West Fork of the White River for the trader and settler William Conner; Wikipedia says it is thought to be one of the first brick buildings in central Indiana. Eli Lilly bought the farm in 1933 or 1934, restored the house and opened it to visitors, and in 1964 gave it to a trust. It is the heart of the Conner Prairie living-history museum and is on the National Register.',
  look='The brick house in the museum grounds (the pin is the museum building by the car park), near the Animal Encounters barn; the museum\'s balloon exhibit is in the same area.',
  accn='Conner Prairie, a museum with paid admission (general admission ticket). The outdoor historic areas are seasonal: from November 3 to December 28 only the indoor Museum Experience Center is open (Conner Prairie\'s page, read December 11, 2026). Parking at the museum.',
  links=[W('Conner Prairie'),L('Conner Prairie: plan your visit','https://www.connerprairie.org/plan-your-visit/')],
  brick='?',hours='Spring and summer 10 a.m. to 5 p.m. daily; Nov 3 to Dec 28 indoor museum only, Tue to Sun 10 a.m. to 4 p.m.; the house is in the seasonal outdoor area'),
]

PIN_NOTES={
 'fort-scammell-house-island':'The coordinate in the Wikipedia infobox for Fort Scammell. On the Maine spring aerial it falls on the west shore of House Island, on open grassy ground at the water; the bastions could not be picked out at that scale, so it stays at site precision.',
 'first-congregational-church-fall-river':'OpenStreetMap\'s point for the church fell on a parking lot by the Greek Orthodox church on North Main Street, which is not where Lost New England places it. Its photograph looks up Cherry Street from June Street to the church, with the old Durfee High School beyond Rock Street, so the pin is on the street between June and Rock Streets (address lookups for the corner and for 289 Rock Street), area precision: the church itself was not picked out on the aerial.',
 'galveston-cotton-exchange-1941':'Address lookup for 2102 Mechanic Street; on the satellite picture it sits on the corner building at 21st and Mechanic.',
 'lautenberg-post-office-courthouse-newark':'The Wikipedia coordinate; on the 2020 New Jersey aerial it is on the roof of the block-filling building with the green roof edge.',
 'william-conner-house-fishers':'The Wikipedia coordinate for Conner Prairie, which on the satellite picture falls on the large museum building by the car parks, not on the house; the house is somewhere in the grounds and was not picked out, so area precision.',
}
