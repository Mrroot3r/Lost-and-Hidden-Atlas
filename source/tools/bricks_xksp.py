# Brick, looked up after the places were written (tools/brick.py set; the rules are in tools/brickrule.py).
# id: (red brick yes|some|no, how it is known, the brick's colour or '', the words of a source that says fire brick or '')
# or ('?', 'Looked: <what was seen>', '', '') for a look that settled nothing (tools/brick.py unsure)
BRICK={
 'anyox-ghost-town':('?', 'Looked: Only picture is a 1911 photograph of the town as it was, not the ruins as they stand; does not settle it', '', ''),
 'fort-toulouse-fort-jackson':('?', 'Looked: Only picture is of the modern reconstruction: whitewashed plaster walls, wooden shingle roof, no brick visible; does not show what remains of the original forts', '', ''),
 'glover-school-bealsville':('some', 'Photo: white clapboard wooden school; only a small red brick chimney on the roof shows brick; https://en.wikipedia.org/wiki/Glover_School_(Florida)', 'red', ''),
 'hillside-cemetery-middletown':('no', 'Photo of the cemetery: stone mausoleum and gravestones on a lawn, no brick; https://en.wikipedia.org/wiki/Hillside_Cemetery_(Middletown,_New_York)', 'none', ''),
 'lonely-dell-ranch-lees-ferry':('no', "Photo of Lees Ferry Fort: walls of coursed red sandstone blocks, no brick; https://en.wikipedia.org/wiki/Lee's_Ferry_and_Lonely_Dell_Ranch", 'none', ''),
 'prospect-mountain-incline':('?', "Looked: Article's only picture is the Prospect Mountain highway overlook, not the cable incline ruins; does not settle it", '', ''),
 'witherspoon-building-philadelphia':('no', 'Photo of the entrance: pale cream ornamented facing that could be terracotta or stone; no red brick shows; https://en.wikipedia.org/wiki/Witherspoon_Building', 'maybe', ''),
}
