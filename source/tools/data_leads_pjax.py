# December 22, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Five places added: Highland Hall, Hollidaysburg, Pennsylvania; the Dixie Brewery tower, New Orleans;
# the Broadway Theater, Louisville; the Aroostook County Courthouse and Jail, Houlton, Maine;
# the Maine Apartments on The Paseo, Kansas City.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]

BATCH={'key':'leads_pjax','label':'Leads settled: a Hollidaysburg seminary, the Dixie Brewery, a Louisville theatre, Houlton\'s courthouse and a Paseo apartment house','added':'2026-12-22 06:54'}

PLACES=[
N('highland-hall-hollidaysburg','Highland Hall (Courthouse Annex)','Hollidaysburg','pac','school','standing',40.43194,-78.39210,'exact','view','walk','','c. 1865',
  "Built about 1865 to designs by the Philadelphia architect Samuel Sloan as a Presbyterian seminary for boys and girls. It became a girls' academy named Highland Hall in 1911 and stayed one until 1940, then was a Franciscan minor seminary until 1968; the county turned it into offices in 1969, and it has been apartments for people over 65 since 2016, Wikipedia says.",
  look="A four-storey L-shaped stone building with a mansard roof in the Second Empire style, on Walnut Street above the town centre. It is listed on the National Register on its own, apart from the Hollidaysburg historic district. Now flats, so the inside is not open.",
  hook='A seminary, a girls\' school and county offices, all in one Second Empire block.',
  accn='Privately run apartments for people over 65 at 517 Walnut Street; look from the street. Street parking in town.',
  links=[W('Highland Hall (Hollidaysburg, Pennsylvania)'),L('National Register record 78002351','https://npgallery.nps.gov/AssetDetail/NRIS/78002351')],
  brick='?',hours='',arch='Samuel Sloan',archw='Wikipedia and the National Register record name Samuel Sloan',
  apart='hollidaysburg-historic-district: the town as a whole; this is one building, listed separately'),

N('dixie-brewery-new-orleans','Dixie Brewery tower (VA Medical Center)','New Orleans','la','industry','standing',29.96068,-90.08711,'site','view','drive','','1907',
  "Valentine Merz founded Dixie Brewing in 1907, and its brick brewery at Tulane Avenue and Tonti Street, designed by the German-born architect Louis Lehle, was finished that year; a wooden extension followed in 1919. Hurricane Katrina's flood in 2005 shut it for good. The old brewery was taken into the footprint of the new Veterans Affairs hospital in Mid-City, which kept and repaired the six- and four-storey sections with the tower lettered Dixie Brewery and built new behind the old front, Wikipedia says.",
  look="The brick brewery tower and its older blocks on Tulane Avenue, with a modern hospital rising behind. The metal letters taken off the old building went to the company's new brewery in eastern New Orleans, which copied the tower. Inside not open to sightseers.",
  hook='The beer tower Katrina closed, kept inside a hospital.',
  accn='Part of the Department of Veterans Affairs medical center on the 2400 block of Tulane Avenue; look from the public sidewalk on Tulane Avenue. Paid and street parking nearby.',
  links=[W('Faubourg Brewing Company')],
  brick='?',hours='',arch='Louis Lehle',archw='Wikipedia: designed by the German architect Louis Lehle, completed in 1907',conf='mixed'),

N('broadway-theater-louisville','Broadway Theater (East Broadway Theater, The Mad Hatter)','Louisville','ky','theatre','standing',38.24426,-85.73863,'exact','view','walk','','1915',
  "A movie house called the East Broadway Theatre opened here in 1908 and was enlarged twice; the present Broadway Theater, designed by the Louisville firm Joseph and Joseph, opened in May 1915 as a vaudeville house with about 800 seats and a Wurlitzer organ. It showed films until about 1959, was the Catholic Theatre Guild's stage from 1960, and in the 1970s became the Mad Hatter rock club. Saved from demolition in the 1980s, it was a furniture showroom for some thirty years, then offices, and in 2025 reopened with its lower floor restored as an events space (Cinema Treasures; After the Final Curtain).",
  look="A theatre front of 1915 at 816 East Broadway. Inside, plasterwork, the balcony-level projection booth and the stage survived behind later ceilings and walls; the balcony was still closed off in 2025. Seen from the street unless an event is on.",
  hook='Vaudeville, Pink Floyd and a furniture showroom under one roof.',
  accn='Privately owned events venue at 816 East Broadway; the inside is open only for its events. Street parking.',
  links=[L('Cinema Treasures: Broadway Theater','https://cinematreasures.org/theaters/26768'),L('After the Final Curtain: The Broadway Theatre (2026)','https://afterthefinalcurtain.net/2026/03/19/the-broadway-theatre-louisville-kentucky/')],
  brick='?',hours='',arch='Joseph and Joseph',archw='Cinema Treasures and After the Final Curtain: designed by Joseph and Joseph of Louisville'),

N('aroostook-county-courthouse-houlton','Aroostook County Courthouse and Jail','Houlton','men','gov','standing',46.12472,-67.83944,'site','view','walk','','1859–1928',
  "Before this the county's court sat in the Black Hawk Putnam Tavern and then in rooms of Houlton Academy. Gridley J. F. Bryant of Boston designed the courthouse in 1858, Harrison D. Clement of Lawrence, Massachusetts, took the contract for $14,400, and it was built between April and November 1, 1859. Wilfred E. Mansur of Bangor added a north block in 1895, when the brick jail and sheriff's house were also built, and a long wing in 1928 doubled the courthouse (National Register form).",
  look="A long brick building of two storeys with a bell-shaped mansard roof and a clock cupola, the 1859 block with round-arched windows set in brick panels on a granite foundation; the later wings copy it. Behind, the 1895 brick sheriff's house with its round-arched porch, the old jail cells now inside a newer jail. A working court and county building.",
  hook='Built in seven months of 1859, the county courthouse of Maine\'s far north.',
  accn='County courthouse on Court Street in the middle of Houlton; look from the streets. It is a working court with security, not a place to tour. Street parking.',
  links=[W('Aroostook County Courthouse and Jail'),L('National Register form (1990)','https://npgallery.nps.gov/GetAsset/c92575e0-4244-40c9-b2ec-7769d23ae4e0')],
  brick='?',hours='',arch='Gridley J. F. Bryant; Wilfred E. Mansur',builder='Harrison D. Clement',
  archw='National Register form: designed by Gridley J. F. Bryant (1858), additions by Wilfred E. Mansur; contract to Harrison D. Clement of Lawrence, Massachusetts',
  apart='market-square-historic-district-houlton: the business district; the courthouse is a separate listing'),

N('maine-apartments-kansas-city-mo','The Maine Apartments (The Thomas), The Paseo','Kansas City','kcmo','house','standing',39.09789,-94.56462,'exact','view','walk','','1901',
  "Walter Davis, a local politician and real estate man and brother of Mayor Webster Davis, built this three-storey apartment house at 13th Street and The Paseo in 1901, one of the apartment buildings that lined the north end of the boulevard between 1900 and 1930. It was divided from six flats into twelve in 1944, became public housing in a 1975 remodelling, and was listed on the National Register in 2002 with ten other Paseo apartment buildings set for rehabilitation (National Register form).",
  look="Red brick in Flemish bond over a limestone foundation, with brick quoins, white glazed-brick pilasters, a bracketed wooden cornice and a two-storey front porch on paired Doric columns facing The Paseo. Still flats, so seen from the sidewalk.",
  hook='A porch-fronted 1901 flat block from the Paseo\'s apartment boom.',
  accn='Private apartments at 1300 The Paseo, at 13th Street; look from the public sidewalk. Street parking.',
  links=[W('Maine Apartments'),L('National Register form (Missouri State Parks copy)','https://mostateparks.com/sites/g/files/zuston361/files/media/pdf/2025/02/maine-apartments.pdf')],
  brick='yes',bcol='red',hours='',builder='Walter M. Davis',archw='National Register form: Walter Davis identified as owner on the 1901 water permit and as builder by the city\'s Landmarks Commission records'),
]

PIN_NOTES={
 'highland-hall-hollidaysburg':'Street-address point for 517 Walnut Street, matching the Wikipedia coordinate; on the L-shaped building on the leaf-off aerial.',
 'dixie-brewery-new-orleans':'Street-address point for 2401 Tulane Avenue, the brewery address Wikipedia gives (its infobox point is the newer brewery in eastern New Orleans); on an older block among the hospital buildings on the aerial.',
 'broadway-theater-louisville':'Street-address point for 816 East Broadway; on a building on the south side of Broadway on the aerial.',
 'aroostook-county-courthouse-houlton':'Wikipedia coordinate for the courthouse on Court Street; on the long building on the aerial.',
 'maine-apartments-kansas-city-mo':'OpenStreetMap building at 1300 The Paseo, named there as The Thomas (the form gives The Thomas Apartments as another name); on the building at the corner of the 13th Street circle on the aerial.',
}
