# Brick, looked up after the places were written (tools/brick.py set; the rules are in tools/brickrule.py).
# id: (red brick yes|some|no, how it is known, the brick's colour or '', the words of a source that says fire brick or '')
# or ('?', 'Looked: <what was seen>', '', '') for a look that settled nothing (tools/brick.py unsure)
BRICK={
 'bentonsport-iowa':('?', 'Looked: picture shows the village from the bridge: some red-brick and some wooden buildings; a whole village, so not a single answer', '', ''),
 'quality-hill-historic-district-kc':('?', 'Looked: 1910s black-and-white street view of a whole district, buildings hidden by trees; no brick can be judged', '', ''),
 'rothwell-gymnasium-columbia-mo':('?', 'Looked: article is the whole University of Missouri; its first picture is Jesse Hall, another building', '', ''),
 'shirley-shaker':('?', "Looked: 1910 black-and-white photo of the clapboard meetinghouse; walls are wood but the chimney's material cannot be seen", '', ''),
 'sisters-chapel-spelman':('?', 'Looked: article is the whole college; first picture is a portrait of the founders, not the chapel', '', ''),
 'st-annes-shrine-isle-la-motte':('?', 'Looked: picture shows a statue on a fieldstone pillar in the grounds, not the chapel or fort site; brick not settled', '', ''),
 'st-josephs-orphanage-fall-river':('yes', "Photo of the building: red brick walls with stone trim and a slate mansard dome; https://en.wikipedia.org/wiki/St._Joseph's_Orphanage_(Fall_River,_Massachusetts)", 'red', ''),
 'terrell-state-hospital-tx':('?', 'Looked: c. 1890 small black-and-white view of the original building; wall material cannot be judged', '', ''),
 'us-grant-hotel-san-diego':('no', 'Facade photograph: smooth cream-white walls with no red brick showing, likely render or terracotta; https://en.wikipedia.org/wiki/U.S._Grant_Hotel', 'maybe', ''),
 'williston-west-church-portland':('yes', 'Photo of the church (2025): red brick walls and tower, stone trim; https://en.wikipedia.org/wiki/Williston-West_Church_and_Parish_House', 'red', ''),
}
