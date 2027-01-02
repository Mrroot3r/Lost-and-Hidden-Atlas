# January 1, 2027: two places from the leads queue (Byhalia, Mississippi; Jackson, Missouri). Sources: the Mississippi state
# inventory record and the Byhalia district form (MDAH) for the hotel; The Cash-Book Journal (2021 and 2023) for the Rock House.
# Pins: state inventory point (Byhalia) and OpenStreetMap address point (Jackson), looked at on the aerial. Not visited.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'leads_ctya','label':'Leads: Byhalia and Jackson','added':'2027-01-02 02:07'}
PLACES=[
N('buford-peterson-hotel-byhalia',
  'Buford-Peterson Hotel','Byhalia','ms',
  'worship','standing',
  34.87044,-89.68792,'site',
  'view','walk',
  '','c.1879',
  'This two-story frame building was put up as Byhalia\'s Baptist church and turned into a hotel in 1882. It was remodeled in 1900, and the livery operator next door added a wing in 1907. A 1915 fire insurance map shows it as the Peterson Hotel. The National Register district form (1996) says it is reported to be the oldest public building in town. The state inventory also calls it the Hawkins House.',
  'From Church Street, a front gable over a two-story porch on four square columns, with a spindled balcony. The form says the windows had been replaced with metal ones and the inside divided into two homes. A 2025 aerial picture shows the roof in place. Interior not open to visitors.',
  'A country-town hotel that began as a church.',
  'Private property; look from Church Street only. Parking not checked.',
  [L('Mississippi state historic inventory: Buford-Peterson Hotel','https://www.apps.mdah.ms.gov/Public/prop.aspx?id=21669&view=facts&y=900'),
   L('National Register form: Byhalia Historic District, 1996','https://www.apps.mdah.ms.gov/nom/dist/142.pdf')],
  stars=2,
  brick='?'),
N('criddle-sander-rock-house-jackson-mo',
  'Criddle-Sander House (Rock House)','Jackson','mo',
  'house','standing',
  37.38293,-89.66893,'site',
  'view','walk',
  '','1815',
  'A 2021 report on a survey of uptown Jackson\'s old buildings calls this the first two-story house in the town. Charles Criddle was its first owner. The report says the stone came from Hubble Creek and that enslaved people quarried it and built the house in 1815. The Sander and Ellis families owned it later.',
  'A two-story stone house, of the form the survey calls an I-house. The survey found it a rare surviving example that might qualify for the National Register. It is a private house, used in 2023 by its owner\'s family as a gathering place. Interior not open to visitors.',
  'Stone quarried from the creek, in the middle of town.',
  'Private property; look from North Missouri Street only. Parking not checked.',
  [L('The Cash-Book Journal: Uptown Jackson architecture survey, 2021','https://thecash-book.com/news/history/uptown-jackson-historical-architecture-survey-completed/'),
   L('The Cash-Book Journal: historic Jackson houses, 2023','https://thecash-book.com/news/city-news/historic-jackson-houses-undergo-preservation-work/')],
  stars=2,
  brick='?'),
]
PIN_NOTES={
 'buford-peterson-hotel-byhalia':'The state inventory\'s point, which falls on the roof in a 2025 aerial picture.',
 'criddle-sander-rock-house-jackson-mo':'The OpenStreetMap address point for 119 North Missouri Street.',
}
