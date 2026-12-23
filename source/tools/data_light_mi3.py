# Lake St. Clair Light, Michigan: left over from the state's list of lighthouses, read on Lighthousefriends.com and the Lighthouse Directory.
from data_b import N

def LF(n): return ['Lighthousefriends.com', 'https://www.lighthousefriends.com/light.asp?ID=' + n]
LSE = ['The Lighthouse Directory: southeastern Lower Peninsula', 'https://ibiblio.org/lighthouse/misel.htm']

BATCH={'key':'light_mi3','label':'Lighthouses, Michigan (Lake St. Clair)','added':'2026-12-23 15:49'}

PLACES=[
N('lake-st-clair-light','Lake St. Clair Light','St. Clair Shores (Lake St. Clair)','mi','light','standing',42.46539,-82.75452,'exact','view','boat','','1938–1941',
  'It took the place of a small lightship with no engine, which was towed out here every spring. In 1935 her crew was taken off and she was worked by radio from a station miles away, the first lightship in the country to be run like that. One of her earlier crew, Joseph Desjardins, had saved six people from an upset yacht, and all the same was dismissed in 1909 after an inspector caught him drinking on Christmas Eve. The pier was built with Public Works money, and the light went into service in June 1941.',
  look='A plain square white tower with a green band, about 40 feet tall, on a round pier in the middle of the lake.',
  hook='It replaced a ship with nobody on board.',
  accn='Owned by the Coast Guard; closed. It stands about seven miles off St. Clair Shores and is seen only from a boat.',
  links=[LF('705'), LSE],
  brick='no'),

]

PIN_NOTES={
 'lake-st-clair-light':'The position Lighthousefriends.com gives. No picture shows this water, so the tower could not be seen; the government topographic map puts the spot in Michigan, about 1 km west of the Canadian line.',
}
