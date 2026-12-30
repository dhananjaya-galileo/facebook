# S1E4 "Two Hundred Mouths": the single source of truth for the photo episode (script: SCRIPT.md v1, approved 2026-12-28).
# Same format as s1e3/plan.py. Build: python3 scripts/build_episode.py the-world-below/s1e4 check|jobs|voice|edit|subs

TEMPO = 1.1
GAP = 0.3
VOICES = {"N": "pqHfZKP75CvOlQylNhV4",      # narrator: Bill
          "MARA": "Xb7hH8MSUJpSbSDYk0k2",   # Alice
          "SUP": "pNInz6obpgDQGcFmaJgB",    # Adam
          "RUTH": "pFZP5JQG7iQjIQuC4Bku"}   # Lily

# ---------------- characters ----------------
SHEETS = {"hero": ["sheetA.png", "sheetB.png"], "mara": ["sheetMara.png"], "teo": ["sheetTeo.png"], "sup": ["sheetSup.png"], "ruth": ["sheetRuth.png"]}
SHEET_PROMPTS = {}
LOCK = {"ruth": "RUTH (exactly as in her reference sheet): elderly woman, white hair in a bun, small round wire glasses, long dark-green wool coat, grey scarf."}
# one-episode faces: described the same way every time instead of a sheet
NURSE = "the nurse (a woman of about forty, black hair in a short ponytail, plum-coloured cardigan over pale-blue scrubs)"
BEARD = "the bearded man (heavy-set, about fifty, bushy grey beard, brown checked shirt)"
GIRL = "a six-year-old shelter girl (two short black braids, oversized grey knitted jumper)"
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
DIAG = "Lighting: clear diagram lighting."

# ---------------- lines ----------------
LINES = [
 ("L01", "N", "[tense, breathless] Two hundred starving people are running down a staircase built for one."),
 ("L02", "N", "[low, tense] At the bottom, an old woman stands in front of a steel door, with her arms spread wide."),
 ("L03", "RUTH", "[firm, afraid] If you open this door, some of you will die."),
 ("L04", "N", "[grim] She's right. [a beat] Just not for the reason she thinks."),
 # DAY 7 · 03:20 · THEM
 ("L05", "N", "[hushed] The phone is dead in your hand. But you can still see the words. Turn it off. Don't let them know you're alive."),
 ("L06", "N", "[quiet] You climb down in the dark, and you tell one person. Mara."),
 ("L07", "MARA", "[whispering, uneasy] Who's 'them'?"),
 ("L08", "N", "[slow, uneasy] You don't know. The only people up there are the rescuers."),
 ("L09", "MARA", "[whispering, firm] Then until we do know, that light stays off. And nobody hears about this. Not even Teo."),
 ("L10", "N", "[heavy] In the morning, Teo asks if anybody answered. [a beat] You look him in the eye, and you say no."),
 # DAY 7 · 09:00 · HUNGER
 ("L11", "N", "[tired] There is no breakfast. There hasn't been one since Day Two, when the last vending machine was emptied. Two hundred people are living on crumbs."),
 ("L12", "N", "[explaining, calm] Water, you've solved. Barely. A crack in the shelter wall drips into buckets. Mara strains it through a shirt until it's clear, then adds plain bleach from the cleaner's cupboard. Two drops for every litre. Then you wait thirty minutes."),
 ("L13", "N", "[measured] Hunger is slower. A body can last for weeks without food. [ominous] The mind goes first."),
 ("L14", "N", "[storyteller] In 1944, thirty-six healthy men volunteered to live on half rations for six months. They grew irritable. They pulled away from each other. They daydreamed about food, all day long."),
 ("L15", "N", "[flat] That was half rations. You have nothing."),
 ("L16", "N", "[a little hope] Only Teo has good news. He's been marking the flood with chalk. And since Day Five, the water has been going down."),
 ("L17", "N", "[quiet] People cheer. Mara doesn't."),
 ("L18", "MARA", "[low, worried] Water doesn't give up. If it's leaving here, it's going somewhere lower."),
 # DAY 7 · 20:00 · THE BISCUIT
 ("L19", "N", "[soft, warm] That evening, a little girl from the shelter climbs the stairs to play with Teo. She breaks something in two, and gives him the bigger half. [a beat] A biscuit."),
 ("L20", "N", "[slow, suspicious] It isn't stale. It snaps."),
 ("L21", "N", "[quiet] Ruth told you her people came down with nothing but blankets and candles."),
 ("L22", "N", "[tense] You turn the wrapper over. [whispers] Best before: next summer."),
 ("L23", "N", "[tense] You push it deep into your pocket. Too late. [ominous] Behind you, the Supervisor has seen it too."),
 # DAY 8 · 02:20 · THE DOOR
 ("L24", "N", "[ominous] He waits for the middle of the night, when everyone is weakest. Then he climbs onto a bench."),
 ("L25", "SUP", "[loud, stirring] They have food! They've had it all along! They've been eating, while your children went hungry!"),
 ("L26", "N", "[bitter] Every word is true. He just doesn't mention that he's known since the first day."),
 ("L27", "N", "[fast, breathless] One hundred and twelve steps. Two hundred people. Somebody falls. Nobody stops."),
 ("L28", "RUTH", "[desperate, shouting] If you open this door, some of you will die! There's enough for forty! Not for all of you!"),
 ("L29", "N", "[grim] The door opens anyway."),
 ("L30", "N", "[awed] Shelves, from floor to ceiling. Rice. Beans. Tinned fruit. Hundreds of tins, shining in the light. People start to cry. [tense] Then they start to grab."),
 ("L31", "N", "[sudden] And a woman you've never heard speak screams at them to stop. She's a nurse."),
 ("L32", "N", "[urgent, explaining] After five days of almost nothing, your body is running on itself. Flood it with a huge meal, and the salts in your blood can crash. Your heart can stop. Doctors call it refeeding syndrome."),
 ("L33", "N", "[calm, firm] So you start small. Half of what you need, at most, for the first two days."),
 ("L34", "N", "[quiet] Most of them listen. [ominous] One man takes six tins into the dark, and eats until he's full."),
 # DAY 8 · 07:00 · THE COUNT
 ("L35", "N", "[measured] By morning, every tin is out in the open, where both sides can see it. Counted out loud. Twice."),
 ("L36", "MARA", "[steady, blunt] Enough for forty people for thirty days. Or two hundred and fifty people... for less than five."),
 ("L37", "N", "[heavy] On half portions, nine. Your whole future, stacked on a concrete floor."),
 ("L38", "N", "[thinking, uneasy] But something else is bothering you. Nobody grabs a month of food while the street is falling down. This was carried here. Carefully. Box by box."),
 ("L39", "N", "[hushed] At the bottom of a crate, you find a receipt. It's eleven months old."),
 ("L40", "N", "[slow, chilling] Ruth didn't get lucky. [whispers] Ruth knew."),
 # DAY 9 · 11:00 · THE SIGNATURE
 ("L41", "N", "[grim] The man who ate six tins can't stand up. His heart flutters like a trapped bird. The nurse doesn't leave his side. [relieved] He lives. Just."),
 ("L42", "N", "[quiet] And Ruth finally tells the truth."),
 ("L43", "RUTH", "[bitter, controlled] A company was digging under this district. A tunnel that isn't on any public map. I measured the cracks. I told them the ground was moving. [a beat] They told me I was old."),
 ("L44", "N", "[soft] So she stocked the shelter, for the forty neighbours who believed her."),
 ("L45", "N", "[tense] Then she reaches behind the last crate, and pulls out a roll of paper. [awed] The stolen maps."),
 ("L46", "N", "[slow, cold] They were the Supervisor's payment for his bunk. He needed them hidden. Because every safety report on this station carries a signature. And the signature is his."),
 ("L47", "SUP", "[broken, quiet] They said it was only cracks. They paid me to say it was only cracks."),
 ("L48", "N", "[tense, quiet] You ask for the name of the company. Ruth doesn't answer. She winds the radio, until that tired voice comes back, thanking the firm in charge of the rescue."),
 ("L49", "N", "[whispers] It's the same name."),
 ("L50", "N", "[slow, chilling] The people who stopped looking for you... are the people who buried you."),
 # DAY 10 · 16:00 · THE WALL
 ("L51", "N", "[low] With the food moved out, you can see the back wall of the store for the first time. It's wet."),
 ("L52", "N", "[hushed, dread] You put your hand on it. [whispers] It's warm. Like the water in the tunnel, on Day One."),
 ("L53", "N", "[tense, hopeful] Mara unrolls the map, and follows a red line with her finger. The secret tunnel. It runs right behind this wall, and it comes up far outside the collapse."),
 ("L54", "MARA", "[breathless, hope] That's our way out."),
 ("L55", "N", "[slow] Then she presses her ear against the bricks. And her face changes."),
 ("L56", "MARA", "[whispering, dread] And that's where the water went."),
 # DAY 10 · 21:00 · TAG
 ("L57", "N", "[determined] Somebody up there tried to warn you. You need that phone. And on the back of Ruth's radio, under a rubber flap, there's a charging port."),
 ("L58", "N", "[warm, steady] So people who fought over tins two days ago now take turns at the handle. Platform. Shelter. For hours. Nobody asks who is who."),
 ("L59", "N", "[tense] Six percent. One climb. The ladder groans on every rung."),
 ("L60", "N", "[whispers] One bar. You type three words. Who are you?"),
 ("L61", "N", "[whispers, reading slowly] They think you're dead. In forty-eight hours, they fill the shaft with concrete."),
 ("L62", "N", "[dread] The shaft. The only air you have. [grim] Water behind the wall. Concrete from above. Forty-eight hours."),
 ("L63", "N", "[tense] Your thumb is on the power button when the phone buzzes one last time."),
 ("L64", "N", "[whispers, trembling] There's a woman here. She says this is her old phone. [a long beat] She's asking... is Teo alive?"),
]

# ---------------- cards (shown in the pause after a line) ----------------
CARDS = [
 ("L04", 1.4, "day", "DAY 7", "03:20"),
 ("L10", 1.2, "day", "09:00", "DAY 7"),
 ("L12", 2.8, "rule", "RULE 11", "Clear water. Two drops of plain bleach per litre. Wait 30 minutes."),
 ("L18", 1.2, "day", "20:00", "DAY 7"),
 ("L23", 1.4, "day", "DAY 8", "02:20"),
 ("L33", 2.4, "rule", "RULE 12", "After days without food, start small."),
 ("L34", 1.2, "day", "07:00", "DAY 8"),
 ("L40", 1.4, "day", "DAY 9", "11:00"),
 ("L50", 1.4, "day", "DAY 10", "16:00"),
 ("L56", 1.2, "day", "21:00", "DAY 10"),
 ("L58", 2.4, "rule", "RULE 13", "A crank radio can charge a phone."),
 ("L61", 2.8, "text", "THEY THINK YOU'RE DEAD. IN 48 HOURS THEY FILL THE SHAFT WITH CONCRETE.", "UNKNOWN NUMBER"),
 ("L64", 3.2, "text", "THERE'S A WOMAN HERE. SHE SAYS THIS IS HER OLD PHONE. IS TEO ALIVE?", "UNKNOWN NUMBER"),
]
OUTRO = [("end", 3.2, "TO BE CONTINUED...", ""), ("title", 2.6, "THE WORLD BELOW", "EPISODE 4")]

# ---------------- shots ----------------
SHOTS = []
def S(id, line, cue, cast, place, light, desc, cam="push", fx=(), ref=None, use=None):
    SHOTS.append(dict(id=id, line=line, cue=cue, cast=cast, place=place, light=light, desc=desc, cam=cam, fx=list(fx), ref=ref, use=use))

# COLD OPEN (Day 8 · 02:20)
S("S001", "L01", "", [], "stairs", MOB, "Looking straight down the spiral staircase: a long line of desperate people hurrying down in single file, phone torches in hand, their shadows racing around the brick wall. All of them are ordinary strangers in dark everyday clothes; no elderly woman, no green coat.", "tiltDown", ["shake"])
S("S002", "L01", "staircase", [], "stairs", MOB, "Close-up: many shoes hurrying down narrow iron steps one behind another, rust flakes falling.", "push", ["shake"])
S("S003", "L02", "", ["ruth"], "door", MOB, "Wide: Ruth alone in front of the heavy steel door, arms spread wide to block it, torchlight hitting her from the front.", "push")
S("S004", "L03", "", ["ruth"], "door", MOB, "Close-up of Ruth, afraid but firm, torchlight reflected in her round glasses.", "push")
S("S005", "L04", "", [], "door", MOB, "Extreme close-up: the big iron handle of the steel door starting to turn.", "push", ["shake"])
# DAY 7 · 03:20 · THEM
S("S006", "L05", "", [], "phone", SCREEN, "", "hold", use="e3_S115.png")
S("S007", "L05", "words", ["hero"], "shafttop", WATCH, "Close-up: the hero in the dark at the top of the ladder, staring at a black phone screen, fear on his face, lit only by his watch.", "push", ["glowTeal"])
S("S008", "L05", "them", [], "surface", NIGHTSURF, "", "push", use="e3_S116.png")
S("S009", "L06", "", ["hero"], "shaftmid", WATCH, "From above: the hero climbing down the iron ladder into total black, both hands on the rungs, his watch the only light.", "tiltDown")
S("S010", "L06", "tell", ["hero", "mara"], "passage", WATCH, "The hero crouched beside Mara at the foot of the ladder, whispering, her headlamp switched off.", "push")
S("S011", "L07", "", ["mara"], "passage", TEAL, "Close-up of Mara whispering, uneasy, her headlamp off, faint teal light on her face.", "push")
S("S012", "L08", "", ["hero"], "passage", WATCH, "The hero slowly looking up into the black shaft.", "tiltUp")
S("S013", "L08", "rescuers", [], "surface", "", "", "pull", use="e2_S086.png")
S("S014", "L09", "", ["mara"], "passage", TEAL, "Close-up: Mara's hand closing firmly over the lens of her switched-off headlamp.", "push")
S("S015", "L09", "teo", ["teo"], "platform", PHONES, "Teo asleep on a wooden bench under a coat, hugging his green backpack.", "push")
S("S016", "L10", "", ["teo", "hero"], "platform", PHONES, "Teo looking up at the hero with hopeful eyes, sitting on a bench.", "push")
S("S017", "L10", "no", ["hero"], "platform", PHONES, "Close-up: the hero forcing a small smile, guilt in his eyes.", "push")
# DAY 7 · 09:00 · HUNGER
S("S018", "L11", "", [], "platform", PHONES, "Wide: weak, hungry people slumped along the platform benches and floor, barely moving.", "pull")
S("S019", "L11", "vending", [], "platform", PHONES, "A vending machine with its door hanging open, completely empty, a few torn wrappers on the floor.", "push")
S("S020", "L11", "crumbs", [], "platform", PHONES, "Extreme close-up: a woman's fingertip picking up the last crumbs from an opened wrapper on her palm.", "push")
S("S021", "L12", "", [], "shelter", CANDLE3, "Close-up: water dripping from a crack in the curved concrete wall into a metal bucket.", "push")
S("S022", "L12", "mara", ["mara"], "shelter", HEAD, "Mara pouring water from a bucket through a folded white shirt stretched over a second bucket.", "push")
S("S023", "L12", "bleach", ["mara"], "cupboard", HEAD, "Mara taking a plain white bottle from a shelf in the cleaner's cupboard.", "push")
S("S024", "L12", "two", [], "diagram", DIAG, "Diagram: a dropper letting exactly two drops fall into a clear one-litre bottle of clean water, beside a simple clock face with a half-hour wedge shaded.", "push")
S("S025", "L13", "", [], "platform", PHONES, "Close-up: a thin bald man in a brown knitted sweater sitting against the tiles with his arms wrapped around his stomach, bare wrists.", "push")
S("S026", "L13", "mind", [], "platform", PHONES, "Two exhausted people on a bench arguing over nothing, faces twisted with irritation, others turning away.", "push")
S("S027", "L14", "", [], "flashback", MEMORY, "1940s: a line of thin young men in white t-shirts standing in a plain laboratory room, a doctor in a white coat with a clipboard.", "panR")
S("S028", "L14", "irritable", [], "flashback", MEMORY, "1940s: three thin young men in plain white t-shirts and grey trousers sitting far apart on beds in a plain dormitory, heads down, bare wrists, each one alone and tense.", "push")
S("S029", "L14", "daydreamed", [], "flashback", MEMORY, "1940s: a thin young man at a bare table staring at a nearly empty plate, a soft thought bubble above him filled with roast chicken, bread and cake.", "push")
S("S030", "L15", "", ["hero"], "platform", PHONES, "Close-up: the hero turning out an empty jacket pocket, hollow-eyed.", "push")
S("S031", "L16", "", ["teo"], "track", PHONES, "Teo kneeling at the platform edge, drawing a short white chalk line on the tiled wall beside several older chalk lines.", "push")
S("S032", "L16", "water", [], "track", PHONES, "Close-up: a column of short white chalk marks on wet tiles, the dark water surface lying clearly below all of them.", "tiltDown")
S("S033", "L17", "", [], "platform", PHONES, "Tired survivors smiling on the platform: a grey-haired couple in beige coats hugging, a young woman in a red scarf clapping; everyone has bare wrists.", "push")
S("S034", "L17", "mara", ["mara"], "track", HEAD, "Mara standing apart at the platform edge, staring down at the dark water, frowning.", "push")
S("S035", "L18", "", ["mara"], "track", HEAD, "Close-up of Mara speaking quietly, worried.", "push")
S("S036", "L18", "somewhere", [], "diagram", DIAG, "Cross-section diagram: a flooded metro track bed, and below it an unseen lower tunnel slowly filling, with small blue arrows of water seeping down through the rock between them.", "tiltDown")
# DAY 7 · 20:00 · THE BISCUIT
S("S037", "L19", "", ["teo"], "platform", PHONES, f"Teo and {GIRL} sitting cross-legged on the platform floor, playing with bottle caps.", "push")
S("S038", "L19", "breaks", [], "platform", PHONES, f"Close-up: the small hands of {GIRL} snapping a round golden biscuit in two, crumbs flying.", "push")
S("S039", "L19", "biscuit", ["teo"], "platform", PHONES, "Close-up: Teo holding half a biscuit in both hands, eyes huge.", "push", ["glowWarm"])
S("S040", "L20", "", ["hero"], "platform", PHONES, "The hero watching from a bench nearby, his expression sharpening.", "push")
S("S041", "L21", "", [], "shelter", CANDLE3, "Rows of iron bunks with thin folded blankets and a few unlit candles on a crate, nothing else.", "panR")
S("S042", "L22", "", ["hero"], "platform", PHONES, "Extreme close-up: the hero's hands turning over a clean, shiny new biscuit wrapper (print blurred, nothing readable).", "push")
S("S043", "L22", "next", ["hero"], "platform", PHONES, "Close-up: the hero's eyes widening as he understands.", "push")
S("S044", "L23", "", ["hero"], "platform", PHONES, "Close-up: the hero's hand pushing a crumpled wrapper into his jacket pocket.", "push")
S("S045", "L23", "behind", ["sup", "hero"], "platform", PHONES, "The hero in the foreground; several steps behind him, the Supervisor half in shadow, watching with a slow smile.", "push")
# DAY 8 · 02:20 · THE DOOR
S("S046", "L24", "", [], "platform", PHONES, "The platform deep in the night: exhausted people asleep on benches and on the floor, one phone glowing faintly.", "pushL")
S("S047", "L24", "climbs", ["sup"], "platform", PHONES, "The Supervisor stepping up onto a wooden bench above sleeping people, phone light on his high-vis vest.", "tiltUp")
S("S048", "L25", "", ["sup"], "platform", PHONES, "The Supervisor on the bench, one arm raised, shouting to the crowd.", "push")
S("S049", "L25", "eating", [], "platform", PHONES, "Hungry faces waking and turning in the dark, shock becoming anger.", "panR")
S("S050", "L25", "children", [], "platform", PHONES, "A mother holding a weak, pale child in her arms, her face hardening.", "push")
S("S051", "L26", "", ["sup"], "platform", PHONES, "", "push", use="e3_S057.png")
S("S052", "L27", "", [], "stairs", MOB, "", "tiltDown", ["shake"], use="S001")
S("S053", "L27", "somebody", [], "stairs", MOB, "A man stumbling onto his knees on the iron steps, gripping the handrail, while people behind him stop short.", "push", ["shake"])
S("S054", "L28", "", ["ruth"], "door", MOB, "Ruth shouting with her back against the steel door, arms out.", "push", ["shake"])
S("S055", "L28", "forty", [], "door", MOB, "Frightened shelter people standing in a line beside the steel door, facing the crowd.", "push")
S("S056", "L28", "all", [], "shelter", MOB, "Seen from the steel door: a huge crowd filling the arched shelter tunnel, phone torches pointed at the viewer.", "pull")
S("S057", "L29", "", [], "door", MOB, "The heavy steel door swinging open, torchlight spilling into the darkness behind it.", "push", ["dust"])
S("S058", "L30", "", [], "store", MOB, "Wide: the hidden food store revealed, shelves of shining tins, sacks and boxes from floor to ceiling.", "tiltUp", ["glowWarm"])
S("S059", "L30", "hundreds", [], "store", MOB, "Close-up: rows of plain shiny tins gleaming in torchlight, filling the whole frame; no people visible.", "panR")
S("S060", "L30", "cry", [], "store", MOB, "An old man standing before the shelves with tears on his cheeks, one hand on a tin.", "push")
S("S061", "L30", "grab", [], "store", MOB, "Many hands reaching for tins on the shelves, a box tipping over on the edge of a shelf.", "push", ["shake"])
S("S062", "L31", "", [], "store", MOB, f"In the storeroom, {NURSE} standing on a crate with both palms raised, shouting for everyone to stop.", "push")
S("S063", "L31", "nurse", [], "store", MOB, f"Close-up of {NURSE}, fierce and certain.", "push")
S("S064", "L32", "", [], "diagram", DIAG, "Diagram: a simple human figure whose body is slowly using up its own small energy stores, shown as a fading amber glow.", "push")
S("S065", "L32", "flood", [], "diagram", DIAG, "Diagram: a simple human figure in front of a huge pile of food, with small coloured dots of blood salts rushing out of the bloodstream into the cells.", "push")
S("S066", "L32", "heart", [], "diagram", DIAG, "Diagram: one large simple red heart on a plain dark background with a single uneven, jagged white pulse line running through it. Nothing else: no labels, no icons, no arrows, no writing.", "push", ["glowRed"])
S("S067", "L33", "", [], "store", MOB, f"Close-up: {NURSE} spooning a small portion of rice into a cup held by a waiting hand.", "push")
S("S068", "L33", "half", [], "diagram", DIAG, "Diagram: two plates side by side, one full and crossed out with a soft red line, the other half full and marked with a soft green circle.", "push")
S("S069", "L34", "", [], "shelter", CANDLE3, "People sitting quietly on bunks, eating tiny portions from cups, slowly.", "panR")
S("S070", "L34", "six", [], "stairs", DARK("one dim phone lying on a step"), f"On the dark stairs, {BEARD} hunched over six opened tins, eating greedily, alone.", "push")
# DAY 8 · 07:00 · THE COUNT
S("S071", "L35", "", [], "shelter", PHONES, "Wide: hundreds of tins stacked in neat rows on the concrete floor between the bunks, platform people on one side and shelter people on the other.", "pull")
S("S072", "L35", "counted", ["mara"], "shelter", PHONES, "Mara crouched at the stacks of tins on the floor, pointing at them one by one as she counts, people watching from the bunks.", "push")
S("S073", "L36", "", ["mara"], "shelter", PHONES, "Close-up of Mara speaking, blunt and tired.", "push")
S("S074", "L36", "or", [], "diagram", DIAG, "Diagram in two halves: on the left a small group of eight people beside a long row of ten sun symbols; on the right a huge crowd beside a very short row of only two sun symbols. No labels, no writing, no brackets.", "panR")
S("S075", "L37", "", ["hero"], "shelter", PHONES, "The hero looking down at the stacked tins, shoulders heavy.", "push")
S("S076", "L38", "", ["hero"], "store", PHONES, "The hero alone in the food store, studying the neatly arranged shelves.", "push")
S("S077", "L38", "street", [], "surface", "", "", "push", ["shake", "dust"], use="e2_S067.png")
S("S078", "L38", "carried", ["ruth"], "stairs", DARK("one small torch"), "Months earlier: Ruth alone, carrying a heavy cardboard box down a narrow old staircase, tired and determined.", "tiltDown")
S("S079", "L39", "", ["hero"], "store", PHONES, "The hero completely alone, kneeling and lifting a small strip of paper out of the bottom of an open wooden crate; no other person in the room.", "push")
S("S080", "L39", "receipt", ["hero"], "store", PHONES, "Extreme close-up: a long, creased shop receipt held between two fingers (print blurred, nothing readable).", "push")
S("S081", "L40", "", ["ruth"], "shelter", CANDLE3, "Ruth sitting alone on her bunk with her back half turned, looking over her shoulder at the viewer.", "push")
S("S082", "L40", "knew", ["ruth"], "shelter", CANDLE3, "Extreme close-up: Ruth's eyes behind her round glasses, a candle flame reflected in each lens.", "push")
# DAY 9 · 11:00 · THE SIGNATURE
S("S083", "L41", "", [], "shelter", CANDLE3, f"On an iron bunk, {BEARD} lying pale and sweating, one hand on his chest.", "push")
S("S084", "L41", "nurse", [], "shelter", CANDLE3, f"Sitting beside the bunk, {NURSE} holding the wrist of {BEARD} to feel his pulse.", "push")
S("S085", "L42", "", ["ruth", "hero", "mara"], "shelter", CANDLE3, "Ruth on her bunk facing the hero and Mara, who sit on a crate opposite her; she takes a breath to speak.", "push")
S("S086", "L43", "", [], "flashback", "Lighting: harsh industrial work lights.", "Workers and a large digging machine cutting a raw new tunnel deep underground at night.", "push")
S("S087", "L43", "measured", ["ruth"], "flashback", MEMORY, "Ruth in a street, measuring a long crack in a brick house wall with a small ruler.", "push")
S("S088", "L43", "told", ["ruth"], "office", MEMORY, "Ruth standing in front of a desk, holding out a folder; a man in an expensive grey suit not looking up at her.", "push")
S("S089", "L43", "old", ["ruth"], "shelter", CANDLE3, "Close-up of Ruth, bitter and controlled.", "push")
S("S090", "L44", "", ["ruth"], "store", DARK("one small torch"), "Months earlier: Ruth placing tins neatly on a half-filled shelf, with a few neighbours passing boxes behind her.", "pull")
S("S091", "L45", "", ["ruth"], "store", CANDLE3, "Ruth reaching behind a wooden crate.", "push")
S("S092", "L45", "roll", ["ruth"], "store", CANDLE3, "Close-up: Ruth's hands holding out a thick roll of old station plans tied with string.", "push", ["glowWarm"])
S("S093", "L46", "", ["sup"], "staff", "", "", "push", use="e1_S095.png")
S("S094", "L46", "report", ["sup"], "office", MEMORY, "The Supervisor at a desk signing a form, with a plain envelope lying beside his hand.", "push")
S("S095", "L46", "signature#1", [], "office", MEMORY, "Extreme close-up: only a big hand in a white shirt sleeve, with a sliver of yellow high-vis vest, drawing a looping unreadable squiggle with a pen at the bottom of a blank form; no face visible.", "push")
S("S096", "L47", "", ["sup"], "shelter", CANDLE3, "The Supervisor sitting on a bunk, head down, shoulders slumped, his hands open on his knees.", "push")
S("S097", "L47", "paid", ["sup"], "shelter", CANDLE3, "Close-up of the Supervisor, broken, eyes wet.", "push")
S("S098", "L48", "", ["hero", "ruth"], "shelter", CANDLE3, "The hero leaning toward Ruth, asking a question; Ruth silent.", "push")
S("S099", "L48", "winds", ["ruth"], "shelter", CANDLE3, f"Extreme close-up: Ruth's hand turning the crank of {RADIO}.", "push")
S("S100", "L48", "firm", [], "surface", "Lighting: night, cold floodlights.", "Men in clean white helmets and dark coats standing in front of floodlit trucks at the edge of the ruins, one of them speaking to a camera.", "push")
S("S101", "L49", "", ["hero", "mara"], "shelter", CANDLE3, "The hero and Mara slowly turning to look at each other, horrified.", "push")
S("S102", "L50", "", [], "surface", "", "", "push", use="e2_S084.png")
S("S103", "L50", "are", [], "surface", NIGHTSURF, "Low angle: a line of men in white helmets standing on the rubble, black silhouettes against floodlights, looking down.", "tiltUp")
# DAY 10 · 16:00 · THE WALL
S("S104", "L51", "", ["hero"], "empty", PHONES, "The hero standing among bare metal shelves, shining a phone at the brick wall at the back.", "push")
S("S105", "L51", "wet", [], "empty", PHONES, "Close-up: thin trickles of water running down old bricks, the mortar dark and swollen; only the wall fills the frame, no people.", "tiltDown")
S("S106", "L52", "", ["hero"], "empty", PHONES, "Close-up: the hero's left hand pressed flat on the wet bricks, the teal watch on his wrist.", "push")
S("S107", "L52", "warm", ["hero"], "empty", PHONES, "Close-up: the hero's face, recognition turning to dread.", "push")
S("S108", "L53", "", ["mara", "hero"], "empty", HEAD, "Mara unrolling a large old plan across a crate, the hero holding down its corner.", "push")
S("S109", "L53", "red", ["mara"], "empty", HEAD, "Extreme close-up: Mara's finger following a single red line across an old plan of tunnels (no writing).", "panR")
S("S110", "L53", "outside", [], "diagram", DIAG, "Cross-section diagram: a small shelter room deep underground, and directly behind its back wall a long tunnel sloping gently up to daylight far beyond a zone of rubble.", "panR")
S("S111", "L54", "", ["mara"], "empty", HEAD, "Close-up of Mara looking up from the plan, sudden hope on her face.", "push")
S("S112", "L55", "", ["mara"], "empty", HEAD, "Mara pressing her ear against the wet brick wall, listening, eyes shut.", "push")
S("S113", "L56", "", ["mara"], "empty", HEAD, "Extreme close-up: Mara's eyes snapping open, her ear still against the wall.", "push")
S("S114", "L56", "water", [], "diagram", "Lighting: very dark, a faint blue glow.", "Cutaway view: on one side of a thin brick wall a small lit storeroom, on the other side a tall dark tunnel filled almost to its roof with black water.", "pull")
# DAY 10 · 21:00 · TAG
S("S115", "L57", "", ["hero"], "shelter", CANDLE3, f"The hero sitting on a bunk, looking down at {PHONE}, its screen black.", "push")
S("S116", "L57", "back", ["ruth"], "shelter", CANDLE3, f"Extreme close-up: a fingertip lifting a small rubber flap on the back of {RADIO}, revealing a charging port.", "push")
S("S117", "L58", "", [], "shelter", CANDLE3, f"A circle of people around {RADIO} on a crate, a young woman turning its handle, a cable running to {PHONE}.", "push", ["glowWarm"])
S("S118", "L58", "platform", [], "shelter", CANDLE3, "A tired man passing the wind-up radio across to an old woman beside him, both smiling faintly, others waiting for their turn.", "panR")
S("S119", "L59", "", [], "phone", SCREEN, "", "push", ["glowRed"], use="e3_S072.png")
S("S120", "L59", "climb", ["hero"], "shaftmid", WATCH, "Seen from slightly below: the hero climbing a vertical iron ladder, his body upright and close to the ladder, BOTH hands gripping a rung and BOTH boots standing on rungs, exhausted; his watch glowing teal; nothing in his hands.", "tiltUp")
S("S121", "L59", "groans", [], "shaftmid", DARK("a faint teal glow"), "Close-up: a rusted bolt pulling halfway out of the wet brick beside the ladder rail, grit falling.", "push", ["shake", "dust"])
S("S122", "L60", "", [], "phone", SCREEN, "", "hold", ["glowBlue"], use="e3_S034.png")
S("S123", "L60", "type", ["hero"], "phone", SCREEN, "", "push", use="e3_S040.png")
S("S124", "L61", "", ["hero"], "shafttop", SCREEN, "Close-up: the hero reading a glowing phone at the top of the ladder, one arm hooked around a rung, his face going pale.", "push")
S("S125", "L61", "fill", [], "surface", "Lighting: night, cold floodlights.", "Concrete mixer trucks waiting in a line beside the collapsed building, a thick hose lying across the rubble.", "push")
S("S126", "L62", "", [], "shaftmid", DARK("a faint teal glow far above"), "Worm's-eye view looking straight up inside a tall vertical brick chimney-like shaft: the four brick walls converge towards a tiny teal light in the exact centre of the image, an iron ladder bolted flat against one wall; no floor, no path, no rails.", "tiltUp")
S("S127", "L62", "water", [], "empty", HEAD, "Close-up: a brick in the wet storeroom wall bulging outward, a thin jet of water spraying past its edge.", "push", ["shake"])
S("S128", "L62", "concrete", [], "surface", "Lighting: night, cold floodlights.", "Low angle: the open end of a thick concrete hose hanging over a dark crack in the rubble.", "push")
S("S129", "L63", "", ["hero"], "shafttop", SCREEN, "Extreme close-up: the hero's thumb resting on the side button of a glowing phone in a pale-pink case.", "push")
S("S130", "L63", "buzzes", [], "phone", SCREEN, "", "push", ["shake"], use="e3_S112.png")
S("S131", "L64", "", [], "surface", DARK("a phone screen cupped in someone's hands"), "In a dark ruined room above ground: a woman with shoulder-length auburn hair, dusty and exhausted, leaning over a glowing phone held by a hooded figure whose face is in shadow.", "push")
S("S132", "L64", "old", [], "photo", "", "", "push", ["glowWarm"], use="e3_S098.png")
S("S133", "L64", "teo", ["hero"], "shafttop", SCREEN, "Close-up: the hero's face lit by the phone, eyes filling with tears, stunned.", "push", ["glowBlue"])

# ---------------- sound bed cues ----------------
def AMB(A, dur):
    return {"pad": 0.9, "hum_until": -3,  # the fans died in E1: no hum
            "rumbles": [[A("L01", ""), 2.4, 0.5], [A("L27", ""), 3.0, 0.6], [A("L29", "door"), 1.8, 0.6], [A("L38", "street"), 1.8, 0.4],
                        [A("L59", "groans"), 2.0, 0.6], [A("L62", "concrete"), 2.6, 0.6]],
            "water": [[A("L16", ""), A("L19", "")], [A("L51", ""), A("L57", "")]],  # the flooded tracks, the wet wall
            "taps": []}
