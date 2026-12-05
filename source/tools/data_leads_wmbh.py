# December 5, 2026: leads from the queue (PROMPTS.md job 3), settled one at a time. Each place here began as a lead (a name
# from a video tour or a row in an earlier session's note); the lead was a tip only and every fact below comes from the
# sources linked on the place.
from data_b import N
from data_ma import W
BATCH={'key':'leads_wmbh','label':'Leads settled: Los Angeles, New Haven, Lafayette and Yanceyville','added':'2026-12-05 19:52'}

PLACES=[
N('park-plaza-hotel-elks-lodge-99-los-angeles','Elks Lodge No. 99 (Park Plaza Hotel, now The MacArthur)','Los Angeles','ca','hotel','standing',34.06086,-118.27892,'exact','view','walk','','1926',
  'Built as the clubhouse of Elks Lodge No. 99 and completed in 1926 to designs by Claud Beelman, then practising as Curlett and Beelman, it was planned as a memorial to the soldiers of the First World War. Besides 169 hotel rooms it held a ballroom, dining rooms, a gymnasium, a pool and a bowling alley. Later, as the Park Plaza Hotel, it became one of the most filmed buildings in Los Angeles and a nightclub and concert venue; a punk show raided by the police in March 1979 is remembered as the Elks Lodge Riot. The city named it Historic-Cultural Monument No. 267 in 1983, and it is now an event venue called The MacArthur.',
  'A stepped tower over a symmetrical block facing MacArthur Park, mixing classical columns and arches with stylised Art Deco detail: Assyrian-style friezes, figures in military uniform, and cast-stone warrior angels at the corners of the base and tower. Brass elk antlers are still set in the clock over the main entrance. Inside, the lobby and ballroom ceilings were painted by Anthony Heinsbergen; the interior is seen only at events and was not checked.',
  '',
  'Privately owned and used for events and filming, at 607 South Park View Street, across the street from MacArthur Park; the outside is seen from the street and from the park. Whether the public may go in outside booked events was not checked. Parking not checked.',
  [W('Park Plaza Hotel (Los Angeles)')],
  conf='', brick='no', bcol='none', hours='',
  arch='Curlett and Beelman; Claud Beelman', archw="Wikipedia: designed by Claud Beelman when he was practising as Curlett + Beelman"),

N('st-francis-church-fair-haven-new-haven','St. Francis Church, Fair Haven','New Haven','ctsw','worship','standing',41.31067,-72.89560,'site','view','walk','','1868–1869',
  'Irish laborers in Fair Haven first went to Mass at St. Patrick\'s; in 1864 its pastor bought the Clark property on Ferry Street for a church. The parish was founded on October 4, 1868, the day its basement church was dedicated, and the upper church was dedicated on August 1, 1869, before a congregation of about 1,500. A parish school followed in 1881. In 2017 the church was merged with St. Rose of Lima into a new parish, and it is now home to a large Spanish-speaking congregation; it belongs to Blessed Michael McGivney Parish.',
  'A Gothic Revival brick church of two and a half storeys with its gable to Ferry Street, as a postcard of about 1906 in the New Haven Free Public Library describes it. Interior not checked.',
  '',
  'An active Catholic church at 397 Ferry Street, owned by the Archdiocese of Hartford parish that runs it; seen from the street. The parish\'s Mass times page could not be read when this was written, so service times are not given. Parking not checked. Wikipedia\'s article on Fair Haven gives the first service as 1867, a year before the date the parish gives.',
  [['Blessed Michael McGivney Parish: St. Francis Church','https://newhavencatholic.org/st-francis-church/'],['New Haven Free Public Library: St. Francis Roman Catholic Church postcard, about 1906','https://nhfpl.omeka.net/items/show/245'],W('Fair Haven, New Haven')],
  conf='mixed', brick='?', hours='?'),

N('wells-memorial-library-lafayette','Albert A. Wells Memorial Library (Wells Community Cultural Center)','Lafayette','in','civic','standing',40.42130,-86.88976,'exact','open','walk','','1927',
  'Dr. Albert A. Wells, a Lafayette medicine maker and druggist, gave the city this building at Seventh and North Streets for its public library, on condition that it carry his name and have a place for children. Walter Scholer Sr. was the architect, and Mrs. Wells chose the words for the front: THIS LIBRARY IS DEDICATED TO ALL LOVERS OF BOOKS. It was dedicated on August 27, 1927, and served as the library until the new one on South Street opened in October 1989. The Arts Federation now owns it as the Wells Community Cultural Center, renovated in 2018.',
  'A Neoclassical library building, now with three main-floor art galleries, a performance space and a reception hall. The galleries are open to visitors on weekdays. Original fittings inside not checked.',
  '',
  'Owned and run by the Tippecanoe Arts Federation, 638 North Street. Gallery hours from its own site. Parking: the Arts Federation lot just west of the building, the First Christian lot beside it (not on Sundays), or the street along North and Seventh Streets. The ground-floor door is often locked; ring the bell to be let in.',
  [['Tippecanoe County Public Library: library history','https://tcpl.lib.in.us/research/library-history/'],['The Arts Federation: about the Wells Community Cultural Center','https://theartsfederation.org/?p=3184'],['The Arts Federation','https://theartsfederation.org/']],
  conf='', brick='?', hours='Galleries Monday to Friday 9 a.m. to 5 p.m.',
  arch='Walter Scholer', archw="Tippecanoe County Public Library history: 'Mr. Walter Scholer Sr., architect for the building'",
  stone='THIS LIBRARY IS DEDICATED TO ALL LOVERS OF BOOKS', stonew="Tippecanoe County Public Library history page quotes the inscription Mrs. Wells chose for the front of the building"),

N('bartlett-yancey-house-yanceyville','Bartlett Yancey House','Yanceyville','nc','landmark','standing',36.41606,-79.36254,'site','view','drive','','about 1810, 1856',
  'Home of Bartlett Yancey (1785–1828), Congressman, after whom Yanceyville is named. The first part is a Federal house of about 1810 (an auction notice of 2003 says built between 1808 and 1814); a two-storey L-shaped Greek Revival block was added to its front in 1856, with Victorian porches in the late nineteenth century. It was listed on the National Register in 1973.',
  'The house keeps its old outbuildings: a smokehouse, Bartlett Yancey\'s Federal law office, log tobacco barns, and the Yancey family graveyard. Interior not checked.',
  '',
  'A private house on about 15 acres beside US 158 west of the town centre. The National Register keeps its address restricted; the house stands back from the road among trees, so look only from the public road and do not go onto the grounds. Parking not checked.',
  [W('Bartlett Yancey House'),['National Register record 73001310','https://npgallery.nps.gov/AssetDetail/NRIS/73001310'],['Caswell County history blog: the 2003 auction notice','https://ncccha.blogspot.com/2012/08/bartlett-yancey-house-auction-2003.html']],
  conf='mixed', brick='some', bcol='red', hours=''),
]

PIN_NOTES={
  'park-plaza-hotel-elks-lodge-99-los-angeles':'Address lookup for 607 South Park View Street, 25 m from the Wikipedia point; on the aerial it sits on the tall block facing the park.',
  'st-francis-church-fair-haven-new-haven':'Address lookup for 397 Ferry Street. On the aerial it falls on a small building in the block; the large gabled building just north of it may be the church itself, so the pin marks the site.',
  'wells-memorial-library-lafayette':'Address lookup for 638 North Street; on the aerial it sits on a square stone-coloured building with parking lots to the west.',
  'bartlett-yancey-house-yanceyville':'Wikipedia point. On the aerial it sits on a house in open ground about 150 m south of US 158, with outbuildings and trees round it; the house was not identified by any source, so the pin marks the site.',
}
