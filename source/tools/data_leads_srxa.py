# December 6, 2026: three places taken from the leads queue, each checked in sources opened for this batch: the National
# Register record and nomination form and Wikipedia for the Bennington station; the Schenectady Digital History Archive,
# HistoryForge and the 1932 marker as transcribed on HMdb for the Sanders house; Wikipedia, the National Register record
# and the 1932 marker on HMdb for the Stone House in Cape Vincent. Nothing comes from a video.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
def NRR(ref,t): return ['National Register record: '+t,'https://npgallery.nps.gov/AssetDetail/NRIS/%s'%ref]

BATCH={'key':'leads_srxa','label':'Leads: a marble railroad station in Bennington and two stone and brick houses in New York','added':'2026-12-06 00:49'}

PLACES=[
N('bennington-railroad-station','Bennington Railroad Station','Bennington','vt','rail','standing',42.88181,-73.19898,'exact','view','drive','stations','1897–1898',
  "Built in 1897–98 for the Bennington and Rutland Railroad to designs by the local architect William C. Bull, replacing a depot in decline. The Register nomination calls it a one-story, hip-roofed Richardsonian Romanesque station of rock-faced blue marble quarried in West Rutland, and Wikipedia calls it the only Richardsonian railroad station in Vermont. Passenger service ended in 1933; the building was sold into private hands in 1966 and became a restaurant in 1970 (about 1970 in the nomination). It was listed on the National Register in 1988, and the restaurant closed in 2018 (Wikipedia).",
  look="The rock-faced blue marble walls with tooled trim, a semicircular bay under a half-conical roof that was the agent's office, marble-faced dormers, the slate roof with its copper crest and a porte-cochere carried on massive marble piers (Register nomination). A modern addition for restaurant seating runs south along the old platform, and unused track lies just to the west. The nomination of 1988 says the inside had been much altered by its later uses, though a marble fireplace and other fittings survived; what is inside now was not checked. What the building is used for today was not checked.",
  hook="Vermont's only Richardsonian railroad station, in blue marble.",
  accn="At the southwest corner of Depot and River streets, just northwest of downtown Bennington. Privately owned; the restaurant that used it closed in 2018 and the present use was not checked, so look from the street and the sidewalk.",
  links=[W('Bennington station'),NRR('88001301','Bennington Railroad Station'),
         L('National Register nomination: Bennington Railroad Station','https://npgallery.nps.gov/GetAsset/07cce393-43e6-4a9e-af8d-8822ed66082f')],
  conf='',brick='no',bcol='none',hours='',
  arch='William C. Bull',archw='National Register record and nomination; Wikipedia: the railroad commissioned the local architect William C. Bull in 1897',
  th=None,thn=None),
N('robert-sanders-house-schenectady','Robert Sanders House (43–45 Washington Avenue)','Schenectady','sch','landmark','standing',42.81613,-73.94899,'exact','view','walk','','1750 (marker) or 1785–1791 (HistoryForge)',
  "A large three-story house in the Stockade. The 1932 state marker and a county history of 1925 date it to 1750 and say George Washington visited (the history says he took tea here) in 1775, when he came to look at the town's fortifications, and that it later housed the Schenectady Female Academy. The city's HistoryForge record tells it differently: two attached Federal houses built between 1785 and 1791 for John Glen Jr. (or for Alexander McMichael and John Bonney, who bought the lots from Glen in 1791), which passed to John Sanders and his son Robert in the early 1800s and were joined into one; the girls' school, Miss Sheldon's, was here from 1834 to 1837. It stayed with the Beekman family, Robert Sanders's heirs, until 1921.",
  look="A three-story brick front laid in Flemish bond, with brownstone belt courses and lintels on a sandstone foundation. To the left of the present door a bricked-up arch marks the old entrance to No. 43, where a carriage way once ran through; filled brickwork under the window to the right marks the lost door of No. 45 (HistoryForge). HistoryForge says many rooms keep their mantels, doors, trim and cornices and a basement cooking fireplace with a beehive oven, but it is a private home and the inside cannot be visited. The 1932 marker was missing in 2026 (HMdb).",
  hook="Two Federal houses made into one, with a marker that calls them 1750.",
  accn="On Washington Avenue in the Stockade, on the right going north, a few steps from the Stockade's other old houses. A private residence: look from the sidewalk. Street parking in the Stockade.",
  links=[L('Schenectady Digital History Archive: Robert Sanders House, 1750 (from History of the Mohawk Valley, 1925)','https://schenectadyhistory.org/resources/mvgw/images/robert_sanders_house.html'),
         L('HistoryForge: 43 Washington Ave, Schenectady','https://schenectady.historyforge.net/buildings/16'),
         L('HMdb: Robert Sanders House 1750 (marker missing)','https://www.hmdb.org/m.asp?m=77588')],
  conf='mixed',brick='?',hours='',
  th=None,thn=None),
N('vincent-leray-house-cape-vincent','Vincent LeRay House (the Stone House)','Cape Vincent','nny','landmark','standing',44.12528,-76.34278,'area','view','drive','','1815',
  "A two-and-a-half-story stone house, five bays by four, built in 1815 by James D. LeRay (J. D. Le Ray de Chaumont, the great North Country landowner) for his son Vincent, after whom the village is named. Vincent left it empty when he moved into his father's mansion at LeRaysville, and in 1873 sold it to the Peugnet family, who kept it into the twentieth century (Wikipedia). The 1932 state marker says Canadian rebels were sheltered here during the Patriot War of 1838. It was listed on the National Register in 1973 and stands in the Broadway Historic District.",
  look="The stone house itself on Broadway (Route 12E); Wikipedia says a limestone boathouse, a two-story stucco cottage and a board-and-batten garage stand on the same property. The state marker stands on Broadway west of Vincent Street. A private property: the inside was not checked and is not open.",
  hook="A Frenchman's stone house of 1815 that hid rebels in 1838.",
  accn="On Broadway (NY 12E) in the village of Cape Vincent, by the St. Lawrence. Who owns it now was not checked; it is a private property, so look from the road and the sidewalk.",
  links=[W('Vincent LeRay House'),NRR('73001195','LeRay, Vincent, House'),
         L('HMdb: Stone House (1932 marker)','https://www.hmdb.org/m.asp?m=75682')],
  conf='',brick='no',hours='',
  th=None,thn=None),
]

PIN_NOTES={
 'bennington-railroad-station':'Wikipedia coordinate moved 40 m east onto the station building at the corner of Depot and River streets on the aerial.',
 'robert-sanders-house-schenectady':'HMdb position of the 1932 marker at 43 Washington Avenue, moved 16 m east off the street onto the house front on the aerial.',
 'vincent-leray-house-cape-vincent':'Wikipedia coordinate; it falls in an open lawn and the stone house could not be picked out among the buildings nearby on the aerial, so the pin marks only the vicinity on Broadway.',
}
