# S1E5 "Daylight" (season finale): the single source of truth for the photo episode (script: SCRIPT.md v1, approved 2026-12-28).
# Same format as s1e4/plan.py. Build: python3 scripts/build_episode.py the-world-below/s1e5 check|jobs|voice|edit|subs

TEMPO = 1.1
GAP = 0.3
VOICES = {"N": "pqHfZKP75CvOlQylNhV4",      # narrator: Bill
          "MARA": "Xb7hH8MSUJpSbSDYk0k2",   # Alice
          "SUP": "pNInz6obpgDQGcFmaJgB",    # Adam
          "RUTH": "pFZP5JQG7iQjIQuC4Bku",   # Lily
          "RADIO": "onwK4e9ZLuTAKqWW03F9"}  # Daniel (the broadcaster from E2)

# ---------------- characters ----------------
SHEETS = {"hero": ["sheetA.png", "sheetB.png"], "mara": ["sheetMara.png"], "teo": ["sheetTeo.png"], "sup": ["sheetSup.png"], "ruth": ["sheetRuth.png"]}
SHEET_PROMPTS = {}
# he leaves his vest on the bunk (S040), so he never wears it in this episode
LOCK = {"sup": "THE SUPERVISOR (same face, hair and build as in his reference sheet, but WITHOUT the high-vis vest): big man, slicked-back black hair, thick black moustache, dirty white shirt with rolled sleeves and a loosened dark tie. He is NOT wearing any yellow vest.",
        "ruth": "RUTH (exactly as in her reference sheet): elderly woman, white hair in a bun, small round wire glasses, long dark-green wool coat, grey scarf."}
# one-episode faces: described the same way every time instead of a sheet
MUM = "Teo's mother (a woman of about thirty-five, shoulder-length auburn-red hair, dusty dark jacket)"
DAD = "Teo's father (a man of about thirty-eight, light-brown hair, short beard, grey hoodie, one leg in a white plaster cast, on two crutches)"
HOST = "the radio presenter (a tired man of about forty-five, dark curly hair going grey, stubble, rumpled pale-blue shirt, headphones around his neck)"
BEARD = "the bearded man (heavy-set, about fifty, bushy grey beard, brown checked shirt)"
PHONE = "an old smartphone in a pale-pink case"
RADIO = "an old wind-up radio with a folding crank handle"

# ---------------- places and light ----------------
L = {
 "passage": "a narrow old brick passage behind a broken bricked-up doorway: cobwebs, damp bricks, an iron ladder climbing up into a black ventilation shaft, a rusty pipe running down into a hole in the floor",
 "shaftmid": "twenty metres up inside a narrow vertical brick ventilation shaft: a wet, rusty iron ladder bolted to the wall, black depth below",
 "shafttop": "the top of the ventilation shaft: a rusted steel grate, and above it slabs of broken concrete from a collapsed building with a thin crack",
 "platform": "a deep underground metro platform after a collapse: curved vault of aged cream tiles, both tunnels blocked by fallen rock, wooden benches, people with bags sitting and lying on the floor",
 "track": "the edge of a deep underground metro platform: dark still flood water covering the track bed below, a tide mark on the tiled wall above the water",
 "cupboard": "a small station cleaner's cupboard with mops, buckets and plain unlabelled bottles",
 "stairs": "a narrow iron spiral staircase winding down a round brick shaft, old rivets, damp walls",
 "shelter": "a 1941 deep air-raid shelter: a long arched tunnel of curved concrete segments, two rows of old iron bunk beds along both walls, blankets, crates",
 "door": "the far end of a 1941 deep air-raid shelter: a heavy grey riveted steel door in a curved concrete wall",
 "store": "a long low food store behind a steel door in a 1941 shelter: metal shelves from floor to ceiling full of plain unlabelled tins, sacks and boxes",
 "empty": "a long low storeroom in a 1941 shelter with bare metal shelves, and an old brick wall at the back",
 "office": "a plain modern site office with a desk and rolled-up plans",
 "surface": "the ruined city above ground at night: broken buildings, a collapsed building lying in a heap of concrete slabs, dust in the air",
 "drowned": "the same 1941 shelter, now flooded waist deep with dark water: curved concrete segments, the upper bunks above the water, blankets and crates floating",
 "breach": "a long low storeroom in a 1941 shelter with metal shelves, and an old brick wall at the back with a hole broken in its top",
 "tunnel": "a raw modern tunnel deep underground: smooth grey concrete rings, no rails, no lamps, gently sloping upward into blackness",
 "steel": "the dead end of a raw modern concrete tunnel, closed by a huge flat rust-brown steel door welded shut around its edges",
 "studio": "a small cluttered radio studio at night: a microphone on an arm, a desk lamp, stacks of paper lists, a dark window",
 "yard": "a fenced construction yard on a grassy hillside at sunrise, a square concrete tunnel mouth with a cut-open steel door, a line of parked concrete mixer trucks, the hazy damaged city far away",
 "flashback": "",
 "phone": "",
 "diagram": "a clean explanatory illustration in the same art style, like a page from a survival manual",
}
def DARK(src): return f"Lighting: TOTAL DARKNESS. The only light comes from {src}; everything else falls into deep blue-black shadow."
HEAD = DARK("the white beam of Mara's headlamp")
PHONES = DARK("a few phone screens glowing blue-white")
MOB = DARK("many phone torches held by the crowd, throwing long moving shadows")
SCREEN = DARK("the phone screen itself, glowing blue-white")
WATCH = DARK("the glowing teal face of the hero's watch")
TEAL = DARK("a faint teal glow from outside the frame") + " Mara's wrists are bare: she wears no watch."
CANDLE3 = "Lighting: only three small candles burning in the long dark shelter; deep shadows; the air clear."
NIGHTSURF = "Lighting: night, no moon; cold distant floodlights far away; deep shadows."
MEMORY = "Lighting: muted grey daylight, slightly faded like a memory."
LAMP = "Lighting: one warm desk lamp in a dark room."
SPARKS = DARK("a line of brilliant white welding sparks burning around the edge of the steel door")
DAWN = "Lighting: BRIGHT golden sunrise, open pale-blue and peach sky, long soft shadows; this scene is light, warm and airy, NOT dark: it overrides the dark palette."
DIAG = "Lighting: clear diagram lighting."

# ---------------- lines ----------------
LINES = [
 ("L01", "N", "[hushed, tense] Behind this wall is enough water to drown everyone you've saved."),
 ("L02", "N", "[slow, disbelieving] And Ruth is holding a hammer."),
 ("L03", "RUTH", "[quiet, steady, sad] Once I start, there's no shelter to come back to."),
 ("L04", "N", "[tense] Mara nods. [a beat] Ruth swings."),
 # DAY 10 · 21:40 · THE VOICE
 ("L05", "N", "[whispers, trembling] Is Teo alive? Your thumbs won't stop shaking. [soft] Alive. Brave. Asking for her."),
 ("L06", "N", "[tense] Then you ask again. Who are you?"),
 ("L07", "N", "[whispers, reading slowly] You know my voice. I read the lists on the radio. [a beat] I read yours."),
 ("L08", "N", "[stunned, quiet] The tired man. The one who told the city you were dead."),
 ("L09", "N", "[measured] Your text reached his desk on Day Seven. His orders were to delete it. [warm] Instead, he walked to the ruins with a torch, and saw three flashes in the rubble."),
 ("L10", "N", "[frustrated] He's tried to tell people. The company says it's a cruel joke. He needs proof. A name. [slow] Somebody who signed something."),
 ("L11", "N", "[tense] Two percent. You switch it off."),
 # DAY 11 · 08:00 · THE PLAN
 ("L12", "N", "[focused] Mara draws the tunnel in the dust. It dips behind the shelter, then climbs, for almost two kilometres, to the surface. Only the dip is flooded."),
 ("L13", "N", "[grim] You can't pump it. You can't swim it. Not with children. Not in the dark."),
 ("L14", "MARA", "[thinking, then certain] In here, we never beat the bad air. We gave it somewhere to go. So we do the same with the water."),
 ("L15", "N", "[slow, realizing] It takes a second to understand. [whispers] She wants to let the flood into the shelter."),
 ("L16", "N", "[heavy] The beds. The last of the food. The only safe room for a mile. Gone, in one night."),
 ("L17", "N", "[quiet] Every face turns to Ruth. She spent a year filling this place."),
 ("L18", "RUTH", "[calm, resolved] I built it to keep people alive. Not to be buried in it."),
 ("L19", "N", "[serious, explaining] But you can't just knock down the wall. Every metre of depth pushes with the weight of a tonne on every square metre. Break it at the bottom, and it all comes at once."),
 ("L20", "N", "[firm] So. One brick. At the very top. [a beat] Then the next."),
 # DAY 11 · 22:00 · THE EMPTY BENCH
 ("L21", "N", "[steady] All day, people carry what matters up to the staircase. Water. Blankets. [dry] The man who ate six tins."),
 ("L22", "N", "[uneasy] At ten o'clock, Mara counts heads. She's one short."),
 ("L23", "N", "[tense, building] The Supervisor's bunk is empty. So is the drawer with the safety reports. [slow] And so is your pocket."),
 ("L24", "N", "[cold] He has the phone."),
 ("L25", "RUTH", "[bitter, quiet] I told you. He was always trying to call someone."),
 ("L26", "N", "[grim] There's no time to look for him."),
 # DAY 12 · 01:00 · THE WALL
 ("L27", "N", "[hushed] Two hundred and fifty people sit on a hundred and twelve steps, and listen."),
 ("L28", "N", "[intense] Ruth swings. The first brick gives. A jet of black water crosses the room, and smashes the shelves on the other side."),
 ("L29", "N", "[tense, steady] Brick by brick, she lowers the edge. Ankles. Knees. The bunks begin to float."),
 ("L30", "N", "[quiet, awed] For two hours, the shelter drinks the tunnel. Then the roar becomes a whisper. The water in here, and the water out there, are level."),
 ("L31", "N", "[relieved, warm] Waist deep. Mara laughs out loud. You can walk through waist deep."),
 ("L32", "N", "[ominous] And then, from high above you, comes a sound like gravel falling down a well."),
 ("L33", "N", "[dread] Teo runs down from the passage, grey to the elbows. It isn't dust. It's wet. [whispers] It's concrete."),
 ("L34", "N", "[grim] They didn't wait forty-eight hours. They started early."),
 # DAY 12 · 03:30 · THE BROADCAST
 ("L35", "N", "[low, dread] The shaft was your chimney. Every breath you've taken since Day Three came through it. Now it's closing."),
 ("L36", "N", "[quiet] Ruth grabs the one thing she saved, and winds the handle. If this is the end, she wants to hear a voice."),
 ("L37", "RADIO", "[tired, steady broadcaster] Fulton Road: rescue continuing. Mercer Square..."),
 ("L38", "N", "[hushed] He stops. You hear paper being pushed aside."),
 ("L39", "RADIO", "[quiet, voice shaking, then firm] I'm not going to read that. Hollow Lane station. Two hundred and fifty people are alive. I have a message from the man who ran it."),
 ("L40", "N", "[awed] And he reads it, to the whole city."),
 ("L41", "SUP", "[quiet, ashamed, out of breath] I signed the reports. They paid me to say it was only cracks. I hid the maps. I hid the door. The people below me did nothing wrong. [pleading] Come and get them."),
 ("L42", "N", "[stunned, slow] He didn't steal the phone to save himself."),
 ("L43", "N", "[heavy] That ladder had one climb left in it. Mara told everyone. [whispers] He knew."),
 ("L44", "N", "[tense, slow] High in the dark, iron tears out of brick. One long, falling scream of metal. [a long beat] Then nothing."),
 ("L45", "N", "[soft, sorrowful] Nobody ever liked him. Nobody on the stairs says a word."),
 # DAY 12 · 04:20 · THE TUNNEL
 ("L46", "N", "[urgent] You go in through the hole in the wall. Children on shoulders. The current still pulls at your legs. Fifteen centimetres of fast water can knock an adult down, and this is deeper."),
 ("L47", "MARA", "[shouting over water] Hold on to each other! Don't lift your feet! Slide them!"),
 ("L48", "N", "[determined, warm] Strongest first. Arms locked. One long chain of people who, four days ago, were fighting over tins."),
 ("L49", "N", "[sudden, sharp] Somebody reaches for a lighter. Mara slaps it out of their hand. [explaining, low] This tunnel has been shut for months. You don't know what's in the air."),
 ("L50", "N", "[quiet, hopeful] So you walk by the glow of one watch. Knees. Ankles. [relieved] Dry ground."),
 ("L51", "N", "[weary, uneasy] Uphill. A kilometre. Two. The air gets thick. That old headache comes back."),
 ("L52", "N", "[crushed] And then the tunnel ends. A steel door. [slow] Welded shut, from the other side."),
 ("L53", "N", "[broken, quiet] People slide down the walls. No one has the breath to cry."),
 ("L54", "N", "[hushed] Teo doesn't sit. He puts his ear against the steel. [whispers] I can hear my mum, he whispers."),
 ("L55", "N", "[sad, gentle] You heard that once before. It was only water."),
 ("L56", "N", "[quiet, trembling] You kneel down. You pick up a stone. And you tap. Three times."),
 ("L57", "N", "[barely a whisper] You wait."),
 ("L58", "N", "[whispers, overwhelmed] Three taps come back."),
 # DAY 12 · 06:12 · DAYLIGHT
 ("L59", "N", "[awed] A line of white fire crawls around the edge of the door. Mara covers Teo's face with her jacket. After twelve days in the dark, daylight can hurt."),
 ("L60", "N", "[breathless wonder] The door falls. [a long beat] And there's a sky."),
 ("L61", "N", "[warm, building] It isn't rescuers who cut it open. It's welders. Bus drivers. Neighbours. They heard the radio, and they walked straight through the company's gates, past forty concrete trucks with their engines off."),
 ("L62", "N", "[emotional] A woman with red hair is running. Behind her, a man on crutches, trying to. [soft] Teo's parents never stopped looking."),
 ("L63", "N", "[tender, choked] He says one word. You already know what it is."),
 ("L64", "N", "[quiet, bittersweet] Mara counts them out, one by one, into the sun. Two hundred and fifty-one. [slow] She waits by the door for a long time, in case there's one more."),
 ("L65", "N", "[gentle] Ruth sits down on the grass, and turns the handle of the radio. That tired voice isn't reading a list any more. He's reading names. Yours. All of them. [firm] And the company's."),
 ("L66", "N", "[soft wonder] You look at your watch. Twelve past six. Twelve days, to the minute."),
 ("L67", "N", "[warm] Somebody puts something warm in your hand. [a beat] A coffee."),
 ("L68", "N", "[smiling, quiet] This time, you finish it."),
]

# ---------------- cards (shown in the pause after a line) ----------------
CARDS = [
 ("L04", 1.4, "day", "DAY 10", "21:40"),
 ("L07", 2.8, "text", "YOU KNOW MY VOICE. I READ THE LISTS ON THE RADIO. I READ YOURS.", "UNKNOWN NUMBER"),
 ("L11", 1.4, "day", "DAY 11", "08:00"),
 ("L19", 2.8, "rule", "RULE 14", "A metre of water pushes like a tonne. Let it out slowly, from the top."),
 ("L20", 1.2, "day", "22:00", "DAY 11"),
 ("L26", 1.4, "day", "DAY 12", "01:00"),
 ("L34", 1.2, "day", "03:30", "DAY 12"),
 ("L45", 1.4, "day", "04:20", "DAY 12"),
 ("L47", 2.4, "rule", "RULE 15", "In moving water, hold together and shuffle."),
 ("L49", 2.4, "rule", "RULE 16", "Never strike a flame in air you don't know."),
 ("L58", 1.6, "day", "06:12", "DAY 12"),
 ("L59", 2.4, "rule", "RULE 17", "After the dark, cover your eyes."),
]
OUTRO = [("end", 3.2, "END OF SEASON ONE", ""), ("title", 3.0, "THE WORLD BELOW", "EPISODE 5")]

# ---------------- shots ----------------
SHOTS = []
def S(id, line, cue, cast, place, light, desc, cam="push", fx=(), ref=None, use=None):
    SHOTS.append(dict(id=id, line=line, cue=cue, cast=cast, place=place, light=light, desc=desc, cam=cam, fx=list(fx), ref=ref, use=use))

# COLD OPEN (Day 12 · 01:00)
S("S001", "L01", "", [], "empty", HEAD, "Low angle: the old brick wall towering over the viewer, wet and bulging, water running from its joints; no people.", "tiltUp", ["shake"])
S("S002", "L01", "drown", [], "diagram", "", "", "pull", use="e4_S114.png")
S("S003", "L02", "", ["ruth"], "empty", HEAD, "Ruth standing on a crate in front of the wet brick wall, holding a heavy hammer in both hands.", "push")
S("S004", "L03", "", ["ruth"], "empty", HEAD, "Close-up of Ruth, sad but certain, looking back over her shoulder.", "push")
S("S005", "L04", "", ["mara"], "empty", HEAD, "Close-up of Mara nodding once, jaw tight.", "push")
S("S006", "L04", "swings", ["ruth"], "empty", HEAD, "Ruth swinging the hammer at the topmost bricks of the wall, mid-swing, coat flying.", "push", ["shake"])
# DAY 10 · 21:40 · THE VOICE
S("S007", "L05", "", ["hero"], "shafttop", SCREEN, "Close-up: the hero at the top of the ladder, tears in his eyes, looking at the phone in his hand.", "push", ["glowBlue"])
S("S008", "L05", "alive#1", ["teo"], "platform", PHONES, "Teo sitting on a bench hugging his green backpack, looking up toward the ceiling.", "push")
S("S009", "L06", "", ["hero"], "shafttop", SCREEN, "Extreme close-up: the hero's thumb typing on the glowing phone screen, screen content blurred.", "push")
S("S010", "L07", "", ["hero"], "shafttop", SCREEN, "Inside the shaft just BELOW the closed steel grate (the grate and broken concrete are above his head): the hero standing on the ladder rungs, one arm hooked round the ladder, reading the glowing phone, his mouth falling open.", "push", ["glowBlue"])
S("S011", "L08", "", [], "studio", LAMP, f"{HOST[0].upper()+HOST[1:]} sitting at the microphone, reading from a long paper list, exhausted.", "push", ["glowWarm"])
S("S012", "L08", "dead", [], "studio", LAMP, "Close-up: a hand holding a paper list of blurred lines, one line crossed out.", "push")
S("S013", "L09", "", [], "studio", LAMP, f"{HOST[0].upper()+HOST[1:]} staring at a glowing computer screen, one hand over his mouth.", "push")
S("S014", "L09", "delete", [], "studio", LAMP, "Extreme close-up: a finger hovering above a plain keyboard key, not pressing it.", "push")
S("S015", "L09", "walked", [], "surface", DARK("one small torch"), "A lone man in a dark hooded coat climbing over the ruins at night with a torch, seen from behind.", "push")
S("S016", "L09", "three", [], "surface", NIGHTSURF, "Close-up: a thin crack between broken concrete slabs with a bright white light shining out of it.", "push", ["flicker"])
S("S017", "L10", "", [], "surface", "Lighting: night, cold floodlights.", "The man in the dark hooded coat holding out his phone to two men in white helmets, who turn away laughing.", "push")
S("S018", "L10", "proof", [], "studio", LAMP, f"Close-up of {HOST}, frustrated, his forehead resting on his hand.", "push")
S("S019", "L11", "", ["hero"], "shafttop", WATCH, "The hero with one arm hooked round the ladder, sliding a dark phone into his jacket pocket.", "push", ["glowRed"])
# DAY 11 · 08:00 · THE PLAN
S("S020", "L12", "", ["mara"], "shelter", HEAD, "Mara kneeling on the dusty floor, drawing one long curved line in the dust with her finger, people crouched around her.", "push")
S("S021", "L12", "climbs", [], "diagram", DIAG, "Cross-section diagram: a long tunnel underground that dips low on the left, where it is filled with blue water, then climbs gently in a long dry slope to daylight on the right.", "panR")
S("S022", "L13", "", [], "tunnel", DARK("a faint blue glow"), "A tunnel completely filled with still black water up to its roof, empty and silent; no people, no divers, nothing in the water.", "push")
S("S023", "L13", "children", [], "shelter", CANDLE3, "Three small children sitting close together on a bunk under one blanket.", "push")
S("S024", "L14", "", ["mara"], "shelter", HEAD, "Close-up of Mara, an idea forming on her face.", "push")
S("S025", "L14", "air", [], "diagram", DIAG, "Simple cutaway diagram: a tall narrow brick shaft like a chimney above a small underground room; soft pale-blue curved arrows of air rise from the room, up the shaft and out at the top. No people, no fire, no red, no labels.", "tiltUp")
S("S026", "L14", "water", [], "diagram", DIAG, "Diagram: a tall tunnel full of blue water beside a big empty room, a small opening at the top of the wall between them, and an arrow of water flowing down into the room.", "panL")
S("S027", "L15", "", ["hero"], "shelter", CANDLE3, "The hero slowly turning from the drawing on the floor to look at the rows of bunks behind him.", "push")
S("S028", "L16", "", [], "shelter", CANDLE3, "Wide: the shelter at its most homely, made beds, folded blankets, a child's drawing pinned above a bunk, candles.", "panR", ["glowWarm"])
S("S029", "L16", "food", [], "shelter", CANDLE3, "Close-up: a small last stack of plain unlabelled tins on a crate.", "push")
S("S030", "L17", "", ["ruth"], "shelter", CANDLE3, "A ring of people all looking at Ruth, who sits very still in the middle.", "push")
S("S031", "L17", "year", ["ruth"], "shelter", CANDLE3, "Close-up: Ruth's old hand resting flat on the iron frame of a bunk.", "push")
S("S032", "L18", "", ["ruth"], "shelter", CANDLE3, "Close-up of Ruth lifting her chin, calm and resolved.", "push")
S("S033", "L19", "", [], "diagram", DIAG, "Diagram: a brick wall seen from the side holding back deep blue water, with arrows pushing against it, small at the top and very large at the bottom.", "tiltDown")
S("S034", "L19", "break", [], "diagram", DIAG, "Simple side-view diagram filling the whole frame edge to edge: a brick wall breaking open at its base and a huge blue wave bursting through into an empty room. No people, no border, no frame, no circles, no arrows.", "push", ["shake"])
S("S035", "L20", "", [], "empty", HEAD, "Close-up: a hand marking one single brick at the very top of the wet wall with white chalk.", "push")
# DAY 11 · 22:00 · THE EMPTY BENCH
S("S036", "L21", "", [], "stairs", PHONES, "People passing water bottles and rolled blankets hand to hand up the spiral staircase.", "tiltUp")
S("S037", "L21", "man", [], "stairs", PHONES, f"Two people helping {BEARD}, weak and pale, up the iron steps, his arms over their shoulders.", "push")
S("S038", "L22", "", ["mara"], "stairs", HEAD, "Mara on the staircase pointing along the seated people as she counts them.", "panR")
S("S039", "L22", "short", ["mara"], "stairs", HEAD, "Close-up of Mara frowning, her pointing hand frozen in the air.", "push")
S("S040", "L23", "", [], "shelter", CANDLE3, "An empty iron bunk with a yellow high-vis vest left folded on the blanket.", "push")
S("S041", "L23", "drawer", [], "shelter", CANDLE3, "Close-up: an old wooden drawer pulled open, completely empty.", "push")
S("S042", "L23", "pocket", ["hero"], "stairs", PHONES, "The hero patting his empty jacket pocket, alarm on his face.", "push")
S("S043", "L24", "", ["sup"], "passage", SCREEN, "Seen from behind: the Supervisor in a dirty white shirt, no vest, hurrying away down the brick passage with a glowing phone in his hand.", "push")
S("S044", "L25", "", ["ruth"], "stairs", PHONES, "Close-up of Ruth, bitter, holding the heavy hammer against her shoulder.", "push")
S("S045", "L26", "", ["hero", "mara"], "stairs", HEAD, "The hero looking up the dark staircase while Mara pulls him the other way by the sleeve.", "push")
# DAY 12 · 01:00 · THE WALL
S("S046", "L27", "", [], "stairs", PHONES, "Looking up the spiral staircase: hundreds of quiet people sitting on every step, winding upward into the dark, faces lit by a few phones. All ordinary strangers in dark clothes.", "tiltUp")
S("S047", "L28", "", ["ruth"], "empty", HEAD, "", "push", ["shake"], use="S006")
S("S048", "L28", "jet", [], "breach", HEAD, "A thick, powerful jet of clear dark-blue water with white foam bursting from a small gap at the very top of a brick wall and arcing across the empty storeroom; no people.", "push", ["shake"])
S("S049", "L28", "smashes", [], "breach", HEAD, "Metal shelves toppling over under the force of a jet of water, spray everywhere.", "push", ["shake"])
S("S050", "L29", "", ["ruth"], "breach", HEAD, "Ruth, soaked, knocking another brick from the lowered top edge of the wall, water pouring over it like a weir beside her.", "push", ["shake"])
S("S051", "L29", "ankles", [], "breach", HEAD, "Close-up: boots standing in fast ankle-deep dark water on a concrete floor.", "push")
S("S052", "L29", "bunks", [], "drowned", DARK("one last candle on an upper bunk"), "Blankets, a pillow and wooden crates floating between the iron bunks.", "panR")
S("S053", "L30", "", [], "drowned", DARK("one last candle on an upper bunk"), "Wide: the long arched shelter half filled with dark water, empty bunks standing in it, reflections of candlelight on the ceiling; completely empty, no people.", "pull")
S("S054", "L30", "whisper", [], "breach", HEAD, "The broken wall with calm black water lying at the same level on both sides of the gap.", "push")
S("S055", "L31", "", ["mara", "hero"], "drowned", HEAD, "Mara standing waist deep in the calm dark water, laughing out loud, the hero beside her grinning.", "push", ["glowWarm"])
S("S056", "L32", "", ["mara", "hero"], "drowned", HEAD, "Close-up: Mara and the hero's smiles fading as they look up.", "push", ["shake"])
S("S057", "L33", "", ["teo"], "stairs", HEAD, "Teo running down the spiral stairs, his hands and forearms coated in wet grey concrete, terrified.", "push")
S("S058", "L33", "wet", ["teo"], "stairs", HEAD, "Extreme close-up: Teo's small open hands dripping thick wet grey concrete.", "push")
S("S059", "L34", "", [], "surface", "", "", "push", use="e4_S125.png")
S("S060", "L34", "started", [], "surface", "Lighting: night, cold floodlights.", "Thick grey concrete pouring from the end of a hose into a dark crack in the rubble.", "push", ["shake"])
# DAY 12 · 03:30 · THE BROADCAST
S("S061", "L35", "", [], "shaftmid", DARK("a faint grey glow far above"), "Looking up the brick shaft: grey sludge sliding down the walls and over the ladder rungs.", "tiltUp", ["dust"])
S("S062", "L35", "closing", [], "passage", HEAD, "Wet grey concrete slumping out of the bottom of the shaft and spreading across the passage floor.", "push", ["shake"])
S("S063", "L36", "", ["ruth"], "stairs", PHONES, f"Ruth sitting on a step, soaked, turning the crank of {RADIO} on her knees, people leaning close.", "push")
S("S064", "L37", "", [], "studio", LAMP, f"{HOST[0].upper()+HOST[1:]} at the microphone, a paper list in his hand, eyes heavy.", "push")
S("S065", "L38", "", [], "studio", LAMP, "Close-up: a hand pushing a pile of paper lists off the desk, sheets falling.", "push")
S("S066", "L39", "", [], "studio", LAMP, f"Close-up of {HOST}, leaning into the microphone, suddenly awake and determined.", "push", ["glowWarm"])
S("S067", "L39", "hollow", [], "stairs", PHONES, "People on the staircase lifting their heads all at once, stunned.", "panR")
S("S068", "L40", "", [], "surface", "Lighting: night, warm windows and lamps.", "A tired crowd of ordinary people around a car with its door open, listening to its radio in a dark damaged street.", "push")
S("S069", "L41", "", ["sup"], "shafttop", SCREEN, "The Supervisor, without his high-vis vest, in his dirty white shirt and tie, clinging to the top of the ladder with one arm, typing on a glowing phone.", "push")
S("S070", "L41", "paid", ["sup"], "shafttop", SCREEN, "Close-up of the Supervisor in a dirty white shirt and loose tie, no vest, ashamed, sweat and tears on his face, lit by the phone.", "push")
S("S071", "L41", "people", ["sup"], "shafttop", SCREEN, "Inside the shaft just BELOW the closed steel grate (the grate and broken concrete are above his head): the Supervisor in a dirty white shirt, no vest, clinging to the ladder and stretching one arm up to hold the glowing phone against the bars of the grate, grey sludge dripping past him.", "tiltUp", ["dust"])
S("S072", "L42", "", ["hero", "ruth"], "stairs", PHONES, "The hero and Ruth sitting side by side on the steps, turning to look at each other over the wind-up radio on her knees, stunned; the hero's hands are empty on his knees, he holds no phone.", "push")
S("S073", "L43", "", [], "shaftmid", "", "", "push", ["shake"], use="e4_S121.png")
S("S074", "L43", "knew", ["sup"], "shafttop", DARK("a phone glowing in his shirt pocket"), "Inside the shaft just BELOW the closed steel grate (the grate and broken concrete are above his head): the Supervisor in a dirty white shirt, no vest, holding on to the ladder with both hands and looking down into the black depth, calm, almost smiling.", "push")
S("S075", "L44", "", [], "shaftmid", DARK("a faint grey glow far above"), "The empty rusty ladder tearing away from the brick wall, bolts and grit flying; nobody on it.", "tiltDown", ["shake", "dust"])
S("S076", "L44", "nothing", [], "shaftmid", DARK("a small pale-blue phone glow far above"), "Worm's-eye view straight up an empty round brick shaft like the inside of a well, one tiny pale-blue light at the very top centre, torn bolt holes in the wall where a ladder used to be, dust drifting; no ladder, no steps, no people.", "pull", ["dust"])
S("S077", "L45", "", [], "stairs", PHONES, "Rows of people on the stairs with their heads bowed.", "panR")
S("S078", "L45", "nobody#1", [], "shelter", CANDLE3, "", "push", use="S040")
# DAY 12 · 04:20 · THE TUNNEL
S("S079", "L46", "", ["hero", "teo"], "breach", WATCH, "The hero wading through the gap in the broken brick wall with Teo on his shoulders, water around his waist.", "push")
S("S080", "L46", "children", [], "tunnel", HEAD, "A line of adults wading waist deep through the dark tunnel with small children on their shoulders.", "panR")
S("S081", "L46", "fifteen", [], "diagram", DIAG, "Diagram: a simple human figure standing in fast shallow water only just above the ankles, tipping sideways, with arrows showing the current.", "push")
S("S082", "L47", "", ["mara"], "tunnel", HEAD, "Mara in rushing thigh-deep water, shouting back over her shoulder, one arm linked with the person behind her.", "push", ["shake"])
S("S083", "L47", "slide", [], "tunnel", HEAD, "Underwater close-up: a row of boots sliding along a concrete floor, side by side.", "panR")
S("S084", "L48", "", [], "tunnel", HEAD, "Three strong adults side by side with arms locked, leaning into the current, a long chain of people sheltering behind them.", "push")
S("S085", "L48", "chain", [], "tunnel", HEAD, "Close-up: many different hands and arms locked together in a chain.", "panR")
S("S086", "L49", "", [], "tunnel", HEAD, "Close-up: a man's hand holding a small unlit metal lighter, thumb on the wheel.", "push")
S("S087", "L49", "slaps", ["mara"], "tunnel", HEAD, "Mara, furious, her arm across the frame, an unlit lighter splashing into the water.", "push", ["shake"])
S("S088", "L49", "shut", [], "tunnel", DARK("a faint teal glow"), "The long black tunnel ahead, faint haze hanging under its roof.", "push")
S("S089", "L50", "", ["hero", "teo"], "tunnel", WATCH, "The hero walking in front holding his left wrist up high, the glowing watch lighting the faces behind him, Teo holding his other hand.", "push", ["glowTeal"])
S("S090", "L50", "dry", [], "tunnel", WATCH, "Close-up: wet boots stepping out of the water's edge onto dry concrete.", "push")
S("S091", "L51", "", [], "tunnel", DARK("a small teal glow at the front of the line"), "Wide: a very long line of tiny people walking uphill through the huge dark tunnel.", "pull")
S("S092", "L51", "air", ["mara"], "tunnel", HEAD, "Mara leaning on the curved wall, a hand on her forehead, breathing hard.", "push")
S("S093", "L52", "", ["hero", "mara"], "steel", HEAD, "Wide: the hero and Mara stopped in front of the huge steel door that closes the tunnel, tiny against it.", "pull")
S("S094", "L52", "welded", [], "steel", HEAD, "Close-up: a thick rough weld seam along the edge of the steel door.", "tiltDown")
S("S095", "L53", "", [], "steel", PHONES, "Exhausted people sitting slumped against the tunnel walls, heads down.", "panR")
S("S096", "L54", "", ["teo"], "steel", DARK("a faint teal glow from outside the frame"), "Teo alone at the huge steel door, his ear and both palms pressed against it; Teo's wrists are bare, he wears no watch.", "push")
S("S097", "L54", "hear", ["teo"], "steel", DARK("a faint teal glow from outside the frame"), "Close-up: Teo's face against the steel, eyes wide, listening; his hands are not visible.", "push")
S("S098", "L55", "", ["hero"], "steel", WATCH, "Close-up: the hero looking at Teo with pity, eyes shining.", "push")
S("S099", "L55", "water", [], "track", "", "", "push", use="e4_S034.png")
S("S100", "L56", "", ["hero", "teo"], "steel", WATCH, "The hero kneeling beside Teo at the steel door, picking up a stone from the floor.", "push")
S("S101", "L56", "tap", ["hero"], "steel", WATCH, "Extreme close-up: the hero's hand knocking a stone against the steel door.", "push")
S("S102", "L57", "", [], "steel", DARK("a faint teal glow from outside the frame"), "Rows of many tired faces in dark clothes all turned the same way, listening, holding their breath; everyone's wrists are bare.", "panR")
S("S103", "L58", "", ["hero", "teo"], "steel", WATCH, "Close-up: the hero and Teo staring at each other in disbelief, mouths open.", "push", ["glowTeal"])
# DAY 12 · 06:12 · DAYLIGHT
S("S104", "L59", "", [], "steel", SPARKS, "The huge steel door seen from inside the dark empty tunnel: a thin line of white-hot light and sparks cutting through its edge from the OTHER side; nobody in the picture.", "push", ["flicker"])
S("S105", "L59", "covers", ["mara", "teo"], "steel", SPARKS, "Mara crouching and holding the front of her jacket over Teo's face, both turned away from the sparks.", "push")
S("S106", "L60", "", [], "steel", "Lighting: a blinding wall of warm golden daylight pouring into a dark tunnel, long light rays through dust.", "The steel door falling outward, people in the tunnel as silhouettes shielding their eyes.", "push", ["shake", "glowWarm"])
S("S107", "L60", "sky", [], "yard", DAWN, "Looking up from inside the square tunnel mouth: an enormous peach and pale-blue sunrise sky with a few birds.", "tiltUp", ["glowWarm"])
S("S108", "L61", "", [], "yard", DAWN, "A crowd of ordinary people outside the tunnel mouth: a woman in a lifted welding mask, a bus driver in uniform, neighbours in coats, all staring in wonder.", "panR")
S("S109", "L61", "gates", [], "yard", DAWN, "A big crowd of ordinary people walking through wide-open wire gates into the construction yard.", "push")
S("S110", "L61", "trucks", [], "yard", DAWN, "A long line of parked concrete mixer trucks, drivers standing beside them with their helmets off.", "panR")
S("S111", "L62", "", [], "yard", DAWN, f"{MUM[0].upper()+MUM[1:]} running across the grass toward the viewer, arms out.", "push")
S("S112", "L62", "crutches", [], "yard", DAWN, f"{DAD[0].upper()+DAD[1:]} hurrying awkwardly over the grass, his face lit with joy.", "push")
S("S113", "L63", "", ["teo"], "yard", DAWN, f"Teo hugging {MUM} tightly, both crying with happiness, his green backpack fallen on the grass.", "push", ["glowWarm"])
S("S114", "L63", "know", ["teo"], "yard", DAWN, f"Teo held between {MUM} and {DAD}, the three of them in one embrace.", "pull", ["glowWarm"])
S("S115", "L64", "", ["mara"], "yard", DAWN, "Mara at the tunnel mouth touching the shoulder of each person walking out into the light, counting.", "panR")
S("S116", "L64", "waits", ["mara"], "yard", DAWN, "Mara alone, seen from behind, looking back into the empty black tunnel mouth, cap in her hand.", "push")
S("S117", "L65", "", ["ruth"], "yard", DAWN, f"Ruth sitting on the grass in the sunlight, turning the crank of {RADIO} on her lap.", "push", ["glowWarm"])
S("S118", "L65", "names", [], "studio", "Lighting: soft golden sunrise through the studio window; the desk lamp is off.", f"{HOST[0].upper()+HOST[1:]} at the microphone, smiling with tears on his face.", "push")
S("S119", "L65", "companys", [], "yard", DAWN, "Two police officers walking a man in an expensive grey suit past a silent crowd.", "push")
S("S120", "L66", "", ["hero"], "yard", DAWN, "Close-up: the hero's raised left wrist with the black watch in golden sunlight, its face simply glowing teal, no numbers.", "push")
S("S121", "L66", "days", ["hero"], "yard", DAWN, "Wide: the hero sitting on the grass on the hillside, looking at the sunrise over the hazy city.", "pull")
S("S122", "L67", "", ["hero"], "yard", DAWN, "Close-up: a stranger's hands giving a steaming plain paper cup of coffee into the hero's hands.", "push", ["glowWarm"])
S("S123", "L68", "", ["hero"], "yard", DAWN, "The hero drinking from a plain paper coffee cup with his eyes closed, sunlight on his face, a small smile.", "push", ["glowWarm"])

# ---------------- sound bed cues ----------------
def AMB(A, dur):
    return {"pad": 0.9, "hum_until": -3,  # the fans died in E1: no hum
            "rumbles": [[A("L04", "swings"), 1.8, 0.6], [A("L28", "first"), 3.0, 0.6], [A("L32", ""), 2.6, 0.6], [A("L34", "started"), 2.4, 0.5],
                        [A("L44", ""), 4.0, 0.6], [A("L60", "falls"), 2.2, 0.6]],
            "water": [[A("L01", ""), A("L05", "")], [A("L28", "first"), A("L35", "")], [A("L46", ""), A("L51", "")]],
            # three taps near, then three far away through the steel (mirrors E1)
            "taps": [[A("L56", "tap") + k * 0.45, 1.0, 0.0] for k in range(3)] + [[A("L58", "") + 0.5 + k * 0.45, 0.9, 0.9] for k in range(3)]}
