# December 5, 2026: two places taken from the leads queue, each checked in sources opened for this batch: Wikipedia,
# the Wyoming State Historic Preservation Office's listing page, an HMdb marker and the Town of Superior's history page
# for the South Superior Union Hall; Wikipedia, Point Loma Nazarene University's own buildings page and its parking page
# for what is left of Lomaland. Nothing comes from a video.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]

BATCH={'key':'leads_trfq','label':'Leads: a coal miners\' union hall in Wyoming and the Theosophists\' Lomaland in San Diego','added':'2026-12-05 20:49'}

PLACES=[
N('south-superior-union-hall','South Superior Union Hall','Superior','wy','civic','standing',41.76229,-108.96815,'site','view','drive','','1921–1964',
  "A two-storey brick hall paid for by six locals of the United Mine Workers in the coal camp of South Superior and built in 1921 (the National Register record gives 1920). Its plan is a parallelogram, which the state preservation office thinks may make it the only building of that shape in Wyoming. Besides the union offices it held doctors' and dentists' offices, a grocery and a bowling alley, and dances and rallies were held in the big meeting hall upstairs. When the Superior mines closed in the 1960s the hall was sold, in 1964; a cafe in it failed and the building stood empty. It was listed on the National Register in 1983 and has since been restored.",
  look="The union's emblem is on the pediment and the words Union Hall over the door (Wikipedia). The ground-floor rooms have been opened up as an interpretive space with displays (Wikipedia), which the town describes as a self-guided walk-through park, and a marker on the union movement stands at the hall (HMdb). Interior not otherwise checked.",
  hook="A coal miners' union hall built on a slant, now a walk-through exhibit.",
  accn="On Main Street in Superior, about 23 miles northeast of Rock Springs. The Town of Superior's own page presents the hall as a self-guided interpretive walk-through park; but no page read says who owns it, and no hours or fees were found, so it is given here as seen from Main Street. Street parking; no mapped lot.",
  links=[W('South Superior Union Hall'),
         L('Wyoming SHPO: South Superior Union Hall','https://wyoshpo.wyo.gov/index.php/programs/national-register/wyoming-listings/view-full-list/835-south-superior-union-hall'),
         L('Town of Superior: History of Superior','https://superiorwyoming.net/history-of-superior'),
         L('HMdb: Unions (marker at the hall)','https://www.hmdb.org/m.asp?m=92217')],
  conf='mixed',brick='?',hours='',
  th=None,thn=None),
N('lomaland-point-loma-nazarene','Lomaland: the Theosophists\' buildings at Point Loma Nazarene University','Point Loma, San Diego','ca','inst','standing',32.71601,-117.25032,'site','ask','walk','','1900–1942',
  "Lomaland was the community the Theosophical leader Katherine Tingley founded on Point Loma in 1900: a boarding school, a college and later a Theosophical university, with a hotel, a theatre, workshops and a publishing house, at its height some sixty or seventy buildings, many in a whimsical style of flattened arches and amethyst glass domes. The society sold the grounds in 1942 and moved to Covina. Since 1973 the campus has been Point Loma Nazarene University, which kept several of the Theosophists' buildings.",
  look="The Greek Amphitheatre, begun on July 1, 1901 and called by the university the first Greek theatre built in the United States; it is still used for the university's events. Cabrillo Hall, of 1909, built as the society's international headquarters and Tingley's home (\"Wachere Crest\"), Greek Revival with Ionic columns and a skylit staircase, now classrooms. Mieras Hall, the 1901 house of the sporting-goods maker Albert G. Spalding, with its amethyst-domed turret restored in 1983, now the president's office. The Bresee Alumni House of about 1902, Tingley's first residence (all from the university's buildings page and Wikipedia). Interiors not checked.",
  hook="A Theosophist utopia's Greek theatre and domed houses on a college campus by the sea.",
  accn="A private university campus. Its parking page says every car on campus needs a permit, and guests visiting students or on university business stop at the Welcome Center at the Lomaland Drive entrance for a one-day visitor permit. Nothing read says casual visitors may walk the grounds, so ask at the Welcome Center first.",
  links=[W('Lomaland'),
         L('Point Loma Nazarene University: Buildings and Locations','https://www.pointloma.edu/about/history/buildings-locations'),
         L('Point Loma Nazarene University: Parking and Driving','https://pointloma.edu/offices/public-safety/parking-driving')],
  conf='',brick='?',hours='',
  th=None,thn=None),
]

PIN_NOTES={
 'south-superior-union-hall':"OpenStreetMap's outline of the South Superior Union Hall on Main Street, about 20 m from the Wikipedia and Register point. The aerial shows the slanted, parallelogram-shaped building beside Main Street under the pin.",
 'lomaland-point-loma-nazarene':"OpenStreetMap's point for the Greek Amphitheater on the campus; the aerial shows the semicircle of the theatre's seats under the pin. Cabrillo Hall is about 60 m east, Mieras Hall and the Bresee Alumni House about 450 to 600 m north.",
}
