# December 10, 2026: two places taken from the leads queue, each checked in sources opened for this batch. Trinity Auditorium:
# Wikipedia and the Los Angeles Theatres blog's page on the building (updated into 2026). Grant's Cabin: the National Park
# Service's City Point pages, the Grant's Cabin marker as transcribed on HMdb, and the PhillyHistory blog for its years in
# Fairmount Park. Both names came from videos; nothing here comes from a video.
from data_b import N
from data_ma import W

BATCH={'key':'leads_tfqc','label':'Leads: Trinity Auditorium and Grant\'s Cabin','added':'2026-12-10 18:52'}

PLACES=[
N('trinity-auditorium-los-angeles','Trinity Auditorium (Embassy Hotel)','Los Angeles','ca','civic','standing',34.04501,-118.25905,'exact','view','walk','','1911–1914',
  'A nine-story Beaux-Arts building at Ninth Street and Grand Avenue, put up from 1911 to 1914 by the Methodist Episcopal Church, South, as a church auditorium with church offices and a hotel for men on the upper floors. Harry C. Deckbar designed it with Thornton Fitzhugh and Frank George Krucker; its cornerstone was laid on November 29, 1913, and it opened on September 20, 1914, at a reported cost of $1 million. The Los Angeles Philharmonic gave its first concerts here in 1919, and the hotel became the Embassy Hotel in 1930. The building was a University of Southern California annex from 1987 to 1998, was then sold to the Chetrit Group, and has stood mostly empty since through several hotel plans that never opened.',
  look='The Beaux-Arts front on Grand Avenue, with the auditorium\'s dome on the roof. Inside, the auditorium has balconies on three sides and a ceiling dome with a stained glass medallion; it was used for events from September 2025 and again in early 2026, while the hotel floors stayed closed. Whether it is open on any given day was not checked.',
  hook='The church that built a concert hall and a men\'s hotel in one block, and the hotel that never reopened.',
  accn='Privately owned by the Chetrit Group (as of the latest source read). Seen from the public sidewalks of Grand Avenue and Ninth Street; the inside opens only for occasional ticketed events. Downtown street and garage parking; no lot of its own.',
  links=[W('Trinity Auditorium'),['Los Angeles Theatres: Trinity Auditorium','https://losangelestheatres.blogspot.com/2017/09/trinity-auditorium.html']],
  brick='?', arch='Harry C. Deckbar; Thornton Fitzhugh; Frank George Krucker',
  archw='Wikipedia: designed by Harry C. Deckbar as the main architect, assisted by Thornton Fitzhugh and Frank George Krucker; the Los Angeles Theatres blog names the same three'),

N('grants-cabin-city-point','General Grant\'s Cabin, City Point','Hopewell','va','landmark','standing',37.31693,-77.27632,'exact','public','walk','','1864',
  'Ulysses S. Grant\'s headquarters from November 1864 to March 1865, during the siege of Petersburg: one of 22 log cabins built that November for Grant and his staff on the Eppes family\'s Appomattox plantation at City Point, and the only one left. Grant gave the cabin to Philadelphia after the war, and it was reassembled in Fairmount Park, where it stood on display for 116 years; by the 1970s it was rotting and defaced, and the Park Service asked for it back. In 1981 the Park Service returned it to City Point and reassembled it on its first site, where it is now part of Petersburg National Battlefield.',
  look='The small log cabin on the lawn near Appomattox Manor, with a Park Service marker beside it. The cabin\'s original door is kept in the visitor building in Appomattox Manor. Interior not checked.',
  hook='Lincoln visited Grant here; then the cabin spent 116 years in a Philadelphia park.',
  accn='Petersburg National Battlefield, City Point Unit, run by the National Park Service. The grounds are open in daylight hours; Appomattox Manor and the visitor contact station were closed when the Park Service\'s walking page was read. Park in the lot on Cedar Lane, on the left as you come up to the plantation house, and walk across the lawn; watch for dips in the mowed grass.',
  hours='Grounds open daylight hours',
  links=[['NPS: General Grant\'s Cabin','https://www.nps.gov/places/general-grants-cabin.htm'],['NPS: Walk Around City Point','https://www.nps.gov/thingstodo/walk-city-point.htm'],['HMdb: Grant\'s Cabin marker','https://www.hmdb.org/m.asp?m=3798'],['PhillyHistory blog: Ulysses S. Grant\'s Philadelphia','https://blog.phillyhistory.org/index.php/2020/04/ulysses-s-grants-philadelphia']],
  th=[37.31522,-77.27731], thn='Cedar Lane parking, City Point', brick='some', bcol='red'),
]

PIN_NOTES={
 'trinity-auditorium-los-angeles':'The geocoder\'s point for 855 South Grand Avenue fell in the street; moved onto the building with the round roof dome on the aerial, beside Wikipedia\'s coordinate.',
 'grants-cabin-city-point':'OpenStreetMap\'s outline of the cabin on Pecan Avenue, checked on the aerial.',
}
