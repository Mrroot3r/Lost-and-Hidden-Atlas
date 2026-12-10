# December 10, 2026: places finished from the leads queue (leads job, batch leads_btak).
# Facts from the linked sources only, read when this was written: Wikipedia, the Brooklyn Academy of Music's own history
# page, the University of Wisconsin's Overture Center collection, Cinema Treasures, Overture Center's fact sheet, the
# National Register record and form for Reed's Fort Post Office, and the U.S. Fish and Wildlife Service's pages for
# Cross Creeks National Wildlife Refuge with the Stewart County iron marker on HMdb.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
def NR(n,label): return L('National Register record: '+label,'https://npgallery.nps.gov/AssetDetail/NRIS/'+n)

BATCH={'key':'leads_btak','label':'Leads finished (December 10, 2026)','added':'2026-12-10 12:53'}

PLACES=[
N('brooklyn-academy-of-music-lafayette','Brooklyn Academy of Music (Peter Jay Sharp Building)','Brooklyn (Fort Greene)','nyc','civic','standing',40.68673,-73.97775,'exact','open','walk','','1906–1908',
  "The Academy's first house, on Montague Street in Brooklyn Heights, opened in 1861 and burned in November 1903. Its replacement on Lafayette Avenue was designed by the theatre architects Herts & Tallant, and opening events were held in November 1908. Wikipedia gives the cornerstone as May 25, 1907; the Academy's own history page says April 1906. The building's main hall is now the Howard Gilman Opera House.",
  look="A Renaissance Revival front (the Academy's page calls it Beaux Arts) on a high base of grey granite, with cream-coloured brick trimmed in terracotta and some marble above; the front was restored in 2004. Inside, the opera house kept its two balconies; a later renovation left its paint faded and some masonry bare on purpose. The Montague Street house is gone.",
  accn="At 30 Lafayette Avenue in Fort Greene, run by the Brooklyn Academy of Music. Seen from the street at any time; the halls are open to ticket holders for performances and films. No visiting hours were found on the Academy's visit page; box office 718-636-4100.",
  links=[W('Brooklyn Academy of Music'),L('BAM: its buildings','https://www.bam.org/about/history/bam-hamm-archives/bam-buildings'),L('BAM: visit','https://www.bam.org/visit')],
  conf='mixed',brick='no',bcol='buff',hours='?',arch='Herts & Tallant',archw='Wikipedia and the Academy\'s own history page: Herts & Tallant designed the new building.'),

N('capitol-theater-madison','Capitol Theater (inside the Overture Center)','Madison','wi','civic','standing',43.07465,-89.38865,'site','open','walk','','1927–1928',
  "A movie palace on State Street that opened on January 20, 1928, one of two show houses the businessman Stanley C. Hanks planned on either side of State Street; both were designed by Rapp & Rapp of Chicago, and the other is the Orpheum across the street. It had a Grand Barton theatre organ built at Oshkosh. From 1940 it served more and more as a concert hall, became part of the Madison Civic Center in the 1970s and the Oscar Mayer Theater in 1978, and was restored and given back its old name when the Overture Center was built round it, reopening in 2006.",
  look="The theatre sits inside the Overture Center of 2004; Wikipedia says it was downsized when it was restored. Its Barton organ is still played: Cinema Treasures says silent films are shown with it a few times a year. About 1,089 seats now, against 2,250 when it opened. Exterior not checked on a picture.",
  accn="At 201 State Street, run by Overture Center for the Arts. The Overture Center's fact sheet gives building hours of Monday to Saturday 11 a.m. to 6 p.m. and longer hours on event days; the theatre itself is seen at performances. City parking ramps and street parking downtown.",
  links=[W('Overture Center for the Arts'),L('Overture Center collection (UW–Madison): the Capitol Theater','https://avdh.commarts.wisc.edu/s/overturecenter/page/capitol'),L('Cinema Treasures: Capitol Theatre','https://cinematreasures.org/theaters/9932'),L('Overture Center fact sheet','https://www.overture.org/media/cyqpfrww/2526_ov_factsheet_r4.pdf')],
  apart='orpheum-theater-madison: the Orpheum is the other Rapp & Rapp theatre, a separate building across State Street',
  brick='?',hours='Overture Center building: Mon–Sat 11 a.m.–6 p.m., longer on event days',arch='Rapp & Rapp',archw='Overture Center collection (UW–Madison) and Cinema Treasures: Rapp & Rapp designed the Capitol.'),

N('reeds-fort-post-office-lewistown','Reed\'s Fort Post Office','Lewistown','mt','landmark','standing',47.05620,-109.42332,'site','public','walk','','1880',
  "A one-room cabin of square hewn logs built in 1880 by Mose LaTray, which served as Lewistown's first post office from 1880 to 1885, under the name Reed's Fort. It still stands where it was built. The building and its lot were deeded to the city in 1931; the Daughters of the American Revolution had it preserved in the late 1930s, and a volunteer group led by the builder's grandson restored it again in 1970. It was listed on the National Register in 2010.",
  look="A small square log cabin, about 16 feet each way, with a low side-gabled roof, a board door of upright planks and corners joined with V-notches and square notches, under pines and cottonwoods in a small city park. Interior not checked.",
  accn="In a small city park owned by the City of Lewistown, on Casino Creek Drive about a tenth of a mile southwest of Brassey Street and 6th Avenue (the Register's directions). Seen from the park at any time; street parking.",
  links=[NR('10000545',"Reed's Fort Post Office"),L('National Register form','https://npgallery.nps.gov/GetAsset/91d4d988-22ab-490b-a627-e5ecf6ae0eef')],
  brick='no',bcol='none',arch='Mose LaTray',archw='National Register record and form: the original builder was Mose LaTray.'),

N('bellwood-furnace-stewart','Bellwood Furnace','Bumpus Mills (Cross Creeks National Wildlife Refuge)','tn','industry','ruins',36.51033,-87.76446,'site','public','walk','','1850–1862',
  "A charcoal iron furnace built in 1850 by Woods, Yeatman and Co. on the Cumberland River. The U.S. Fish and Wildlife Service says it and the Rolling Mill Furnace were destroyed by Union gunboats coming up the river after the fall of Fort Donelson in 1862, and that part of the massive stack is the only reminder of the iron industry on the refuge. It is listed on the National Register, with its address kept back.",
  look="What is left of the stone stack; the Stewart County iron marker names Bellwood among the sites with recognizable furnace ruins. How much stands was not checked on the ground or on a picture.",
  accn="On Cross Creeks National Wildlife Refuge (U.S. Fish and Wildlife Service). The refuge is open in daylight only (30 minutes before sunrise to 30 minutes after sunset), and its land and roads are closed from November 15 to March 15 for wintering birds; hunting seasons apply in marked areas. The pin is the federal names file's point for the furnace, beside Bellwood Landing Road, where the bare-ground LiDAR shows a raised oval mound in the trees; whether that is the stack was not checked on the ground. No parking lot is mapped: park off the road where the refuge allows. Refuge office at 643 Wildlife Road, Dover.",
  links=[L('Cross Creeks NWR: our history','https://www.fws.gov/locations/cross-creeks-national-wildlife-refuge/our-history'),L('Cross Creeks NWR: rules','https://www.fws.gov/locations/cross-creeks-national-wildlife-refuge/law-enforcement'),L('Cross Creeks NWR','https://www.fws.gov/refuge/cross-creeks'),L('HMdb: Stewart County iron industry marker','https://www.hmdb.org/m.asp?m=278525'),NR('88000382','Bellwood Furnace (40SW210)')],
  conf='mixed',brick='?',hours='Daylight only; refuge land and roads closed Nov 15 to Mar 15',builder='Woods, Yeatman and Co.',archw='The Stewart County iron industry marker (HMdb 278525): built 1850 by Woods, Yeatman and Co.'),
]

PIN_NOTES={
'brooklyn-academy-of-music-lafayette':'Address point for 30 Lafayette Avenue, checked on the aerial.',
'capitol-theater-madison':'Address point for 201 State Street, inside the Overture Center block; the theatre is inside the building.',
'reeds-fort-post-office-lewistown':'From the UTM reference on the National Register form, checked on the aerial.',
'bellwood-furnace-stewart':'The federal names file point for Bellwood Furnace, on refuge land beside Bellwood Landing Road. The bare-ground LiDAR shows a raised oval mound at the point, in trees on the aerial; not confirmed on the ground to be the stack.',
}
