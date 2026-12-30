# S1E3 "No Survivors": the single source of truth for the photo episode (script: SCRIPT.md v1, approved 2026-12-18).
# Same format as s1e2/plan.py. Build: python3 scripts/build_episode.py the-world-below/s1e3 check|jobs|voice|edit|subs

TEMPO = 1.1
GAP = 0.3
VOICES = {"N": "pqHfZKP75CvOlQylNhV4",      # narrator: Bill
          "MARA": "Xb7hH8MSUJpSbSDYk0k2",   # Alice
          "SUP": "pNInz6obpgDQGcFmaJgB",    # Adam
          "RUTH": "pFZP5JQG7iQjIQuC4Bku"}   # Lily

# ---------------- characters ----------------
SHEETS = {"hero": ["sheetA.png", "sheetB.png"], "mara": ["sheetMara.png"], "teo": ["sheetTeo.png"], "sup": ["sheetSup.png"], "ruth": ["sheetRuth.png"]}
SHEET_PROMPTS = {}
# Teo's backpack stays at the foot of the ladder all episode: never in his fixed description (E2 lesson)
LOCK = {"ruth": "RUTH (exactly as in her reference sheet): elderly woman, white hair in a bun, small round wire glasses, long dark-green wool coat, grey scarf.",
        "teo": "TEO (exactly as in his reference sheet): eight-year-old boy, messy light-brown hair, yellow jacket over a red-and-white striped t-shirt, jeans, white sneakers. He is NOT wearing a backpack."}
PHONE = "an old smartphone in a pale-pink case"

# ---------------- places and light ----------------
L = {
 "passage": "a narrow old brick passage behind a broken bricked-up doorway: cobwebs, damp bricks, an iron ladder climbing up into a black ventilation shaft, a rusty pipe running down into a hole in the floor",
 "shaft": "inside a narrow vertical brick ventilation shaft with a wet, rusty iron ladder bolted to the wall",
 "shaftmid": "twenty metres up inside a narrow vertical brick ventilation shaft: a wet, rusty iron ladder bolted to the wall, black depth below, a faint grey glow far above",
 "shafttop": "the top of the ventilation shaft: a rusted steel grate, and above it slabs of broken concrete from a collapsed building with a thin crack",
 "platform": "a deep underground metro platform after a collapse: curved vault of aged cream tiles, both tunnels blocked by fallen rock, wooden benches, people with bags sitting and lying on the floor",
 "stairs": "a narrow iron spiral staircase winding down a round brick shaft, old rivets, damp walls",
 "shelter": "a 1941 deep air-raid shelter: a long arched tunnel of curved concrete segments, two rows of old iron bunk beds along both walls, blankets, crates",
 "surface": "the ruined city above ground at night: broken buildings, a collapsed building lying in a heap of concrete slabs, dust in the air",
 "phone": "",
 "diagram": "a clean explanatory illustration in the same art style, like a page from a survival manual",
 "photo": "a happy holiday snapshot drawn in the same art style, warm and bright",
}
def DARK(src): return f"Lighting: TOTAL DARKNESS. The only light comes from {src}; everything else falls into deep blue-black shadow."
HEAD = DARK("the white beam of Mara's headlamp")
CROWD = DARK("the white beam of Mara's headlamp and many phone screens held up by the crowd")
PHONES = DARK("a few phone screens glowing blue-white")
CLIMB = DARK("the faint teal glow of the hero's watch and phone lights far below")
DAYSHAFT = "Lighting: a thin crack of cold grey daylight far above and the small white glow of a phone screen; everything else very dark."
NIGHT = DARK("the white beam of a headlamp; the crack above shows only black night")
SCREEN = DARK("the phone screen itself, glowing blue-white")
WATCH = DARK("the glowing teal face of the hero's watch")
CANDLE3 = "Lighting: only three small candles burning in the long dark shelter; deep shadows; the air clear."
NIGHTSURF = "Lighting: night, no moon; cold distant floodlights far away; deep shadows."
DIAG = "Lighting: clear diagram lighting."

# ---------------- lines ----------------
LINES = [
 ("L01", "N", "[tense, breathless] The rung under your left foot snaps."),
 ("L02", "N", "[strained] You've got one hand on the ladder... and the other on an eight-year-old boy."),
 ("L03", "N", "[dread] Thirty metres of black below you. [whispers] And above you, the building starts to move."),
 ("L04", "N", "[low] Ten minutes earlier, the whole platform is crowded into the passage, staring up into the dark. Mara grabs your arm before you touch the ladder."),
 ("L05", "MARA", "[firm, urgent] Those rungs are eighty years of rust. Three points of contact. Two hands and a foot, or two feet and a hand. Always three. Never two."),
 ("L06", "N", "[quiet] She clips her safety lanyard onto your belt. Then she leans close, so nobody else can hear."),
 ("L07", "MARA", "[whispering, serious] If you feel the ladder shake, you don't go up. You come down. Even without him."),
 ("L08", "N", "[determined] You don't answer. You climb."),
 ("L09", "N", "[effort, tense] The first ten metres are easy. Then the brick starts to sweat, the iron goes slick, and your arms begin to shake."),
 ("L10", "N", "[tense] Above you, Teo's phone light swings back and forth as he climbs. [slow] Then it stops swinging."),
 ("L11", "N", "[whispers, dread] Teo isn't climbing any more."),
 ("L12", "N", "[hushed] You find him pressed flat against the ladder, eyes shut, knuckles white. The rung above his head is gone. Just two rusty stumps."),
 ("L13", "N", "[gentle] You ask him why. Why climb?"),
 ("L14", "N", "[soft, heartbroken] He whispers that the man on the radio said nobody down here is alive. And if they think he's dead... they'll stop looking for his mum too. So somebody has to go up and show them."),
 ("L15", "N", "[calm, gentle] You clip Mara's lanyard to the rung between his hands. Then one small instruction at a time. Open your eyes. Look at me. Not down. At me. Breathe with me."),
 ("L16", "N", "[softer] His breathing slows. His hands stay where they are."),
 ("L17", "N", "[surprised, hushed] And that's when his pocket lights up. His phone. His mum's old phone. The screen is inches from the crack of daylight."),
 ("L18", "N", "[whispers, hope] One bar. [awed] The first signal anyone has had in five days."),
 ("L19", "N", "[urgent] You call the emergency number. It rings once... and drops. [frustrated] Again. It doesn't even ring."),
 ("L20", "N", "[tense] From far below, Mara's voice comes up the shaft."),
 ("L21", "MARA", "[shouting from far below] Don't call! Text! A text needs a fraction of the signal."),
 ("L22", "N", "[shaky, fast] Your thumbs are shaking. Hollow Lane station. Two hundred and fifty alive. Forty metres down. Vent shaft under the fallen building. [a beat] Send."),
 ("L23", "N", "[tense] Sending... [dread] Dust pours through the crack. Somewhere above you, concrete groans like a ship in a storm."),
 ("L24", "N", "[whispers, crushed] The bar disappears. Not delivered."),
 ("L25", "N", "[tense, slow] Going down is worse. You can't see your feet. Teo's foot first, then yours. One rung at a time."),
 ("L26", "N", "[sudden, panicked] And then the rung under your left foot snaps. [breathless] For one second, you hang there, the boy's weight pulling at your arm."),
 ("L27", "N", "[relieved, breathing out] But two hands and one foot are still on iron. Three points. Nobody falls."),
 ("L28", "N", "[warm, quiet] At the bottom, Mara wraps Teo in her jacket and doesn't let go for a long time."),
 ("L29", "N", "[slow, ominous] Then you look up. The Supervisor is standing in the doorway, watching. Not you. Not Teo. [a beat] He's watching the phone."),
 ("L30", "N", "[measured] By afternoon, the platform has a new idea. If a phone can reach the top, why can't people? Climb the shaft. Push up the grate. Walk out into the daylight."),
 ("L31", "N", "[dry] Mara lets them talk until they run out of breath. Then she draws the shaft in the dust on the floor."),
 ("L32", "MARA", "[steady, blunt] Thirty metres of rusted rungs. Two of them already gone. A steel grate with a building lying on top of it. And every person who climbs shakes the whole ladder."),
 ("L33", "N", "[quiet] Someone asks how she knows the building is lying on the grate."),
 ("L34", "MARA", "[flat, quiet] Because I put my hand on it."),
 ("L35", "N", "[low] Nobody talks about climbing out after that. But later, when the others are asleep, she sits down beside you and says what she wouldn't say in front of them."),
 ("L36", "MARA", "[whispering, worried] That ladder won't take many more climbs. Maybe ten. Maybe two. I don't know which."),
 ("L37", "N", "[tense] Nine percent battery. [explaining] Mara turns on airplane mode. A phone that's searching for a signal burns its battery fast. In airplane mode, it waits."),
 ("L38", "N", "[determined] The plan is simple. Once a night, somebody climbs. Phone on. Send. Phone off."),
 ("L39", "N", "[a little hope] News of the signal spreads along the platform faster than any announcement. For the first time since the radio, people talk about tomorrow."),
 ("L40", "N", "[measured] Down in the shelter, Ruth has blown out every candle but three. Her people breathe easier. [a beat] They still don't trust you."),
 ("L41", "N", "[ominous] Then the Supervisor comes up the spiral stairs, and holds out his hand."),
 ("L42", "SUP", "[smooth, persuasive] Give me the phone. I know people who can actually get us out."),
 ("L43", "N", "[tense] Two hundred faces turn toward you. Some of them want you to give it to him. [slow] Ruth doesn't look at the phone. She looks at him."),
 ("L44", "RUTH", "[calm, cutting] He wasn't trying to call for help. He was trying to call someone."),
 ("L45", "N", "[storyteller] Ruth spent forty years in tunnels. She knows how lost people are found."),
 ("L46", "RUTH", "[calm, firm] Three of anything means help. Three whistles. Three fires. Three flashes."),
 ("L47", "N", "[tense, quiet] So every hour, you climb past the broken rung to the grate, and put Mara's headlamp to the crack. Flash. Flash. Flash."),
 ("L48", "N", "[waiting, tense] You count to sixty. Nothing. Flash. Flash. Flash. [deflated] Nothing."),
 ("L49", "N", "[soft, tender] Between climbs, Teo sits next to you at the foot of the ladder, holding his backpack. He turns the phone over and shows you the picture on the lock screen. A woman laughing on a beach, holding a much smaller Teo."),
 ("L50", "N", "[gentle] He doesn't say anything. He doesn't need to."),
 ("L51", "N", "[grim] At midnight, the battery reads three percent."),
 ("L52", "N", "[tense, quiet] One last climb. Three percent. You hold the phone to the crack. Airplane mode off."),
 ("L53", "N", "[whispers] One bar. You send the message again."),
 ("L54", "N", "[breathless, hope] Delivered. [fast] Your heart is hammering so hard you almost drop it."),
 ("L55", "N", "[awed, hushed] And then, through the crack, a light flashes back. Once. Twice. Three times. Somebody up there has seen you."),
 ("L56", "N", "[tense] The phone buzzes. Unknown number."),
 ("L57", "N", "[whispers, reading slowly] We see your light. Turn it off. Don't let them know you're alive."),
 ("L58", "N", "[slow, grim] The screen goes black. [a beat] It isn't the rescuers. [whispers, chilling] It's someone hiding from them."),
]

# ---------------- cards (shown in the pause after a line) ----------------
MSG = "Hollow Lane station. 250 alive. 40 m down. Vent shaft under the fallen building."
CARDS = [
 ("L03", 1.4, "day", "DAY 5", "06:40"),
 ("L05", 2.4, "rule", "RULE 8", "Three points of contact. Always."),
 ("L21", 2.2, "rule", "RULE 9", "Text, don't call."),
 ("L22", 2.6, "text", MSG, "SENDING..."),
 ("L29", 1.2, "day", "15:00", "DAY 5"),
 ("L36", 1.4, "day", "DAY 6", "12:00"),
 ("L44", 1.2, "day", "22:00", "DAY 6"),
 ("L46", 2.4, "rule", "RULE 10", "Three of anything means help."),
 ("L51", 1.4, "day", "DAY 7", "03:10"),
 ("L56", 3.0, "text", "WE SEE YOUR LIGHT. TURN IT OFF. DON'T LET THEM KNOW YOU'RE ALIVE.", "UNKNOWN NUMBER"),
]
OUTRO = [("end", 3.2, "TO BE CONTINUED...", ""), ("title", 2.6, "THE WORLD BELOW", "EPISODE 3")]

# ---------------- shots ----------------
SHOTS = []
def S(id, line, cue, cast, place, light, desc, cam="push", fx=(), ref=None, use=None):
    SHOTS.append(dict(id=id, line=line, cue=cue, cast=cast, place=place, light=light, desc=desc, cam=cam, fx=list(fx), ref=ref, use=use))

# COLD OPEN (Day 5 · 07:05, high in the shaft)
S("S001", "L01", "", [], "shaftmid", DAYSHAFT, "Extreme close-up: a rusted iron rung snapping in half under a brown work boot, flakes of rust and dust bursting out.", "push", ["shake", "dust"])
S("S002", "L02", "", ["hero", "teo"], "shaftmid", DAYSHAFT, "From below: the hero hanging from the ladder by one hand, his other arm locked around Teo's waist, one boot dangling in the air, Teo clinging to his jacket, both terrified.", "tiltUp", ["shake"])
S("S003", "L02", "boy", ["hero"], "shaftmid", DAYSHAFT, "Extreme close-up: the hero's left hand gripping a wet iron rung, knuckles white, the black watch with a glowing teal face on his wrist.", "push")
S("S004", "L03", "", [], "shaftmid", DAYSHAFT, "Looking straight down the shaft from high up: the iron ladder disappearing into total black, a tiny pool of phone light far, far below.", "tiltDown")
S("S005", "L03", "above", [], "shafttop", DAYSHAFT, "Looking up: the rusted steel grate and the broken concrete slabs above it shifting, fresh cracks spreading, dust pouring down through the grey light.", "push", ["shake", "dust"])
# DAY 5 · 06:40 · THE CLIMB
S("S006", "L04", "", ["hero", "mara"], "passage", CROWD, "Wide: a crowd of survivors packed into the narrow brick passage, phones held up, everyone staring up into the black ventilation shaft; the hero and Mara at the foot of the iron ladder.", "pushL")
S("S007", "L04", "staring", [], "shaft", HEAD, "", "tiltUp", use="e2_S093.png")
S("S008", "L04", "grabs", ["mara", "hero"], "passage", HEAD, "Close-up: Mara's hand gripping the hero's forearm as he reaches for the ladder (his watch on his LEFT wrist); Mara's stern face.", "push")
S("S009", "L05", "", ["mara"], "passage", HEAD, "Close-up of Mara speaking urgently, deadly serious, the iron ladder behind her.", "push")
S("S010", "L05", "three", [], "diagram", DIAG, "Diagram: two simple figures on ladders showing three points of contact: one with two hands and one foot on the rungs, one with two feet and one hand, each contact point marked with a soft green circle.", "push")
S("S011", "L06", "", ["mara", "hero"], "passage", HEAD, "Close-up: Mara clipping a short yellow safety lanyard with a steel carabiner onto the hero's belt.", "push")
S("S012", "L06", "leans", ["mara", "hero"], "passage", HEAD, "Mara leaning close to the hero's ear and speaking quietly, the crowd's phone lights blurred behind them.", "pushR")
S("S013", "L07", "", ["mara"], "passage", HEAD, "Extreme close-up: Mara's eyes under the headlamp, worried and serious.", "push")
S("S014", "L07", "even", ["hero"], "passage", HEAD, "Close-up: the hero's face, jaw set, looking up the shaft, saying nothing.", "push")
S("S015", "L08", "climb", ["hero"], "shaft", CLIMB, "From below: the hero climbing the iron ladder into the black shaft, the yellow lanyard hanging from his belt.", "tiltUp")
S("S016", "L09", "", ["hero"], "shaft", CLIMB, "Side view: the hero climbing steadily, both hands and one foot on the rungs, the brick wall glistening wet.", "pushR")
S("S017", "L09", "arms", ["hero"], "shaft", CLIMB, "Close-up: the hero's arm trembling, his hand slipping slightly on a slick wet rung, the watch glowing teal.", "push", ["shake"])
S("S018", "L10", "", [], "shaft", CLIMB, "Looking up the shaft: far above, a small white phone light swinging on the ladder, leaving a faint blur.", "tiltUp")
S("S019", "L10", "stops", [], "shaft", CLIMB, "The same frame as the attached scene image, but the small white phone light far above is now perfectly still.", "hold", ref="S018")
S("S020", "L11", "", ["hero"], "shaft", CLIMB, "Close-up: the hero looking up, worried, breath visible in the cold, the faint teal glow of his watch on his face.", "push")
# DAY 5 · 06:52 · TWENTY METRES UP
S("S021", "L12", "", ["teo"], "shaftmid", DAYSHAFT, "Looking up from just below: Teo pressed flat against the ladder, eyes squeezed shut, his phone glowing in his jacket pocket.", "tiltUp")
S("S022", "L12", "knuckles", ["teo"], "shaftmid", DAYSHAFT, "Extreme close-up: Teo's small hands clenched white around a wet rusty rung, his eyes shut tight above them.", "push")
S("S023", "L12", "rung", [], "shaftmid", DAYSHAFT, "Close-up: the gap where a rung is missing on the iron ladder: only two rusty broken stumps sticking out of the wet brick.", "push")
S("S024", "L13", "", ["hero", "teo"], "shaftmid", DAYSHAFT, "The hero one rung below Teo, speaking gently to him; Teo's face turned to the wall.", "push")
S("S025", "L14", "", ["teo"], "shaftmid", DAYSHAFT, "Close-up of Teo whispering, eyes wet, cheek pressed against the ladder.", "push")
S("S026", "L14", "mum", [], "", "", "", "push", use="e1_S065.png")
S("S027", "L14", "show", ["teo"], "shaftmid", DAYSHAFT, "Teo looking up toward the faint grey light above, tears on his cheeks, determined.", "tiltUp")
S("S028", "L15", "", ["hero", "teo"], "shaftmid", DAYSHAFT, "Close-up: the hero's hand clipping the yellow lanyard's carabiner around the rung between Teo's hands.", "push")
S("S029", "L15", "open", ["teo"], "shaftmid", DAYSHAFT, "Teo opening his eyes, frightened, looking straight at the hero.", "push")
S("S030", "L15", "breathe", ["hero", "teo"], "shaftmid", DAYSHAFT, "Close two-shot: the hero and Teo face to face on the ladder, breathing together, the hero calm and steady.", "pushR")
S("S031", "L17", "", ["teo"], "shaftmid", DAYSHAFT, "Close-up: Teo's yellow jacket pocket glowing white from a phone screen inside.", "push", ["glowBlue"])
S("S032", "L17", "mums", ["hero", "teo"], "shaftmid", DAYSHAFT, f"The hero carefully pulling {PHONE} from Teo's pocket, the screen glowing.", "push")
S("S033", "L17", "inches", [], "shafttop", DAYSHAFT, f"Close-up: {PHONE} held up toward a thin crack of grey daylight between broken concrete slabs above a rusted grate.", "tiltUp")
S("S034", "L18", "", [], "phone", SCREEN, "Extreme close-up: the top corner of a phone screen with a tiny signal icon: one single bar lit, the others empty; everything else soft and blurred.", "push", ["glowBlue"])
S("S035", "L18", "first", ["hero"], "shaftmid", DAYSHAFT, "Close-up: the hero's face lit blue-white by a phone screen, stunned, a flicker of hope.", "push")
S("S036", "L19", "", ["hero"], "shaftmid", DAYSHAFT, f"The hero on the ladder, one hand on a rung, holding {PHONE} to his ear, listening hard.", "push")
S("S037", "L20", "", [], "shaft", HEAD, "Looking straight down the shaft from high up: far below, a tiny headlamp beam pointing up the ladder.", "tiltDown")
S("S038", "L21", "", ["mara"], "shaft", HEAD, "Seen from high above: Mara at the foot of the ladder far below, shouting upward with a cupped hand, her headlamp beam pointing up.", "tiltDown")
S("S039", "L21", "text", [], "diagram", DIAG, "Diagram: a phone under rubble; a big wavy phone-call signal is blocked by the rubble, while a small envelope-shaped message squeezes through a thin gap.", "push")
# DAY 5 · 07:00 · ONE BAR
S("S040", "L22", "", ["hero"], "shaftmid", DAYSHAFT, "Extreme close-up: the hero's thumbs typing on a phone screen, hands shaking (keyboard blurred, nothing readable).", "push")
S("S041", "L22", "hollow", ["teo"], "shaftmid", DAYSHAFT, "Close-up: Teo watching the phone screen over the hero's shoulder, its glow on his face.", "push")
S("S042", "L22", "send", ["hero"], "phone", SCREEN, "Extreme close-up: a thumb pressing a round send button with a simple arrow icon on a phone screen.", "push")
S("S043", "L23", "", [], "phone", SCREEN, "Extreme close-up: a phone screen with one message bubble (blurred, nothing readable) and a small spinning progress circle beside it.", "hold")
S("S044", "L23", "dust", [], "shafttop", DAYSHAFT, "", "push", ["dust", "shake"], use="e2_S029.png")
S("S045", "L23", "concrete", [], "shafttop", DAYSHAFT, "Looking up: huge concrete slabs above the grate grinding against each other, new cracks spreading, dust raining down.", "tiltUp", ["shake", "dust"])
S("S046", "L24", "", [], "phone", SCREEN, "Extreme close-up: the phone's signal icon now completely empty, and a small red warning circle next to the blurred message bubble.", "push", ["glowRed"])
S("S047", "L24", "not", ["hero", "teo"], "shaftmid", DAYSHAFT, "The hero and Teo frozen on the ladder, looking up as dust rains down on them.", "tiltUp", ["dust"])
S("S048", "L25", "", ["hero", "teo"], "shaftmid", DAYSHAFT, "From below: Teo climbing down just above the hero, the hero guiding Teo's sneaker onto a rung with one hand.", "tiltDown")
S("S049", "L25", "one", ["hero"], "shaftmid", DAYSHAFT, "Close-up: the hero's brown boot feeling for the next rung in the dark.", "push")
S("S050", "L26", "", [], "shaftmid", DAYSHAFT, "", "pull", ["shake", "dust"], use="S001")
S("S051", "L26", "hang", [], "shaftmid", DAYSHAFT, "", "push", ["shake"], use="S002")
S("S052", "L27", "", ["hero"], "shaftmid", DAYSHAFT, "Close-up: two hands and one boot locked on the iron ladder, the other boot dangling over the black, the teal watch glowing.", "push")
S("S053", "L27", "nobody", ["hero", "teo"], "shaftmid", DAYSHAFT, "The hero pulling Teo tight against the ladder, both breathing hard, safe.", "pushR")
S("S054", "L28", "", ["mara", "teo"], "passage", HEAD, "At the foot of the ladder: Mara, in a grey t-shirt, wrapping Teo in her teal work jacket and holding him tight, her eyes closed.", "push", ["glowWarm"])
S("S055", "L29", "", ["hero"], "passage", HEAD, "The hero at the foot of the ladder slowly turning to look toward the broken doorway.", "push")
S("S056", "L29", "doorway", ["sup"], "passage", PHONES, "In the broken doorway of the passage, the Supervisor stands half in shadow, watching, his face lit from below by a phone glow.", "push")
S("S057", "L29", "phone", ["sup"], "passage", PHONES, "Extreme close-up: the Supervisor's narrowed eyes, fixed hungrily on something off-screen.", "push")
# DAY 5 · 15:00 · THE LADDER
S("S058", "L30", "", [], "platform", PHONES, "On the platform: survivors talking excitedly in groups, someone pointing toward the passage.", "push")
S("S059", "L30", "climb", [], "platform", PHONES, "Survivors gathering bags and coats, ready to leave, hopeful faces in phone light.", "pushR")
S("S060", "L31", "", ["mara"], "platform", PHONES, "Mara leaning against a tiled pillar, arms folded, letting the crowd talk.", "push")
S("S061", "L31", "draws", ["mara"], "platform", PHONES, "Close-up: Mara's finger drawing a tall narrow shaft with a ladder in the thick dust on the platform floor, phone lights around it.", "push")
S("S062", "L32", "", ["mara"], "platform", PHONES, "Mara crouched beside her dust drawing, speaking bluntly to the crowd around her.", "push")
S("S063", "L32", "grate", [], "shafttop", HEAD, "", "push", use="e2_S027.png")
S("S064", "L32", "shakes", [], "shaftmid", HEAD, "The whole iron ladder in the shaft vibrating, a bolt working loose from the brick, flakes of rust falling.", "push", ["shake"])
S("S065", "L33", "", [], "platform", PHONES, "A young man in the crowd raising his hand to ask a question, doubtful.", "push")
S("S066", "L34", "", ["mara"], "platform", PHONES, "Close-up of Mara, flat calm expression, eyes heavy.", "push")
S("S067", "L34", "hand", ["mara"], "shafttop", HEAD, "Mara's hand pressed flat against rough broken concrete above a rusted grate, her headlamp lighting the dust.", "push")
S("S068", "L35", "", [], "platform", PHONES, "Wide: the crowd silently going back to their benches, heads low.", "pull")
S("S069", "L35", "asleep", [], "platform", PHONES, "The platform at night: people asleep on benches and on the floor, one phone glowing faintly.", "pushL")
S("S070", "L35", "sits", ["mara", "hero"], "platform", WATCH, "Mara sitting down on the floor beside the hero against the tiled wall, both whispering, lit by his watch's teal glow.", "push", ["glowTeal"])
S("S071", "L36", "", ["mara"], "platform", WATCH, "Close-up: Mara whispering, worried, staring at the floor.", "push")
# DAY 6 · 12:00 · NINE PERCENT
S("S072", "L37", "", [], "phone", SCREEN, "Extreme close-up: a phone battery icon almost empty, tinted red (no numbers).", "push", ["glowRed"])
S("S073", "L37", "airplane", ["mara"], "platform", PHONES, f"Close-up: Mara's thumb switching on airplane mode on {PHONE} (a small airplane icon on the screen).", "push")
S("S074", "L38", "", ["hero", "mara"], "platform", PHONES, f"The hero and Mara sitting together, the hero holding the dark {PHONE}, both nodding.", "push")
S("S075", "L39", "", [], "platform", PHONES, "Survivors whispering to each other along the platform, faces lifting with hope.", "panR")
S("S076", "L39", "tomorrow", [], "platform", PHONES, "A mother and her small daughter sharing a smile on a bench in phone light.", "push")
S("S077", "L40", "", ["ruth"], "shelter", CANDLE3, "Ruth blowing out a candle, a thin trail of smoke rising; only a few candles still burning.", "push")
S("S078", "L40", "breathe", [], "shelter", CANDLE3, "The dark shelter: rows of bunks, people resting peacefully, only three small candle flames.", "pull")
S("S079", "L41", "", ["sup"], "stairs", PHONES, "The Supervisor climbing up the iron spiral staircase, emerging from the darkness.", "tiltUp")
S("S080", "L41", "hand", ["sup", "hero"], "platform", PHONES, "The Supervisor holding his open hand out to the hero, demanding.", "push")
S("S081", "L42", "", ["sup"], "platform", PHONES, "Close-up of the Supervisor, smooth confident smile, persuasive.", "push")
S("S082", "L43", "", [], "platform", PHONES, "Wide: two hundred people on the platform all turning to look toward the camera, phones in hand.", "pull")
S("S083", "L43", "some", [], "platform", PHONES, "Several survivors nodding toward the Supervisor, hopeful.", "push")
S("S084", "L43", "ruth", ["ruth", "sup"], "platform", PHONES, "Ruth standing near the Supervisor, looking at him coldly.", "push")
S("S085", "L44", "", ["ruth"], "platform", PHONES, "Close-up of Ruth, calm and cutting.", "push")
S("S086", "L44", "someone", ["sup"], "platform", PHONES, "Close-up: the Supervisor's smile freezing, a flicker of fear in his eyes.", "push")
# DAY 6 · 22:00 · SIGNAL IN THREES
S("S087", "L45", "", ["ruth", "hero"], "platform", PHONES, "Ruth sitting on a bench beside the hero, explaining calmly.", "push")
S("S088", "L46", "", [], "diagram", DIAG, "Diagram in three panels: a whistle with three short sound waves; three small campfires in a triangle; a torch giving three bright flashes.", "push")
S("S089", "L46", "flashes", ["ruth"], "platform", PHONES, "Close-up of Ruth holding up three fingers.", "push")
S("S090", "L47", "", ["hero"], "shaftmid", NIGHT, "The hero climbing past the gap of the missing rung in the dark, careful, three points of contact.", "tiltUp")
S("S091", "L47", "headlamp", ["hero"], "shafttop", NIGHT, "The hero at the top of the ladder under the rusty grate, pressing a headlamp in his hand to a crack in the concrete.", "push")
S("S092", "L47", "flash", [], "shafttop", NIGHT, "Close-up: a bright headlamp beam shining up into a narrow crack between dark concrete slabs.", "push", ["flicker"])
S("S093", "L48", "", ["hero"], "shafttop", NIGHT, "The hero waiting in the dark, looking up at the black crack, breath visible.", "hold")
S("S094", "L48", "flash", [], "shafttop", NIGHT, "", "push", ["flicker"], use="S092")
S("S095", "L48", "nothing#1", [], "shafttop", NIGHT, "The black crack above the grate, no light at all, only silent darkness.", "hold")
S("S096", "L49", "", ["hero", "teo"], "passage", WATCH, "The hero and Teo sitting on the floor at the foot of the ladder; Teo hugging his green backpack in his lap.", "push")
S("S097", "L49", "lock", ["teo"], "passage", SCREEN, f"Close-up: Teo turning {PHONE} toward the hero, the lock-screen photo glowing.", "push")
S("S098", "L49", "woman", [], "photo", "Lighting: bright summer sunshine.", "A woman with shoulder-length auburn hair laughing on a sunny beach, holding a small toddler boy with light-brown hair on her hip; sea and sky behind.", "push", ["glowWarm"])
S("S099", "L50", "", ["teo"], "passage", SCREEN, "Close-up: Teo looking down at the photo, quiet, a tear on his cheek.", "push")
S("S100", "L50", "need", ["hero", "teo"], "passage", WATCH, "The hero putting an arm around Teo's shoulders at the foot of the ladder.", "pull")
S("S101", "L51", "", ["hero"], "passage", WATCH, f"Extreme close-up: the hero's watch glowing teal beside {PHONE}, its battery icon almost empty and red.", "push", ["glowRed"])
# DAY 7 · 03:10 · TAG
S("S102", "L52", "", ["hero"], "shaftmid", NIGHT, "The hero climbing again, exhausted, a phone in his jacket pocket.", "tiltUp")
S("S103", "L52", "crack", ["hero"], "shafttop", NIGHT, f"The hero holding {PHONE} up to the crack in the concrete above the grate.", "push")
S("S104", "L53", "", [], "phone", SCREEN, "", "hold", ["glowBlue"], use="S034")
S("S105", "L53", "send", [], "phone", SCREEN, "", "push", use="S042")
S("S106", "L54", "", [], "phone", SCREEN, "Extreme close-up: a blurred message bubble on a phone screen with a small double tick mark beside it.", "push", ["glowBlue"])
S("S107", "L54", "heart", ["hero"], "shafttop", SCREEN, "Close-up of the hero's face in the dark, eyes wide, lit by the phone screen.", "push")
S("S108", "L55", "", [], "shafttop", NIGHT, "Looking up through the crack in the concrete into the night: a small white light flashing from somewhere above.", "push", ["flicker"])
S("S109", "L55", "twice", [], "shafttop", NIGHT, "", "push", ["flicker"], use="S108")
S("S110", "L55", "three", ["hero"], "shafttop", NIGHT, "The hero's face suddenly lit white from above, stunned.", "push", ["flicker"])
S("S111", "L55", "somebody", [], "surface", NIGHTSURF, "From outside, at night: a hooded figure crouching on the rubble of the collapsed building, pointing a small torch down into a crack; face hidden in shadow.", "push")
S("S112", "L56", "", [], "phone", SCREEN, "Extreme close-up: a phone lighting up and buzzing in a hand, a new message notification on the screen (blurred, nothing readable).", "push", ["shake"])
S("S113", "L57", "", ["hero"], "shafttop", SCREEN, "Close-up: the hero reading the phone screen, his face falling, cold fear.", "push")
S("S114", "L57", "turn", [], "shafttop", NIGHT, "Extreme close-up: a thumb switching off the headlamp; the beam dying into darkness.", "push")
S("S115", "L58", "", [], "phone", "Lighting: almost total darkness; the last glow of a phone screen fading.", "A phone screen going black in a hand, the last glow fading into darkness.", "hold")
S("S116", "L58", "rescuers", [], "surface", NIGHTSURF, "Far away across the ruins at night: silhouettes of men in helmets with floodlights moving through the rubble, cold and sinister.", "push")
S("S117", "L58", "hiding", [], "surface", NIGHTSURF, "The hooded figure pressed flat in the dark rubble, switching off a small torch as a floodlight beam sweeps past above.", "push")

# ---------------- sound bed cues ----------------
def AMB(A, dur):
    return {"pad": 0.9, "hum_until": -3,  # the fans died in E1: no hum
            "rumbles": [[A("L01", "snaps"), 1.6, 0.6], [A("L03", "building"), 3.0, 0.8], [A("L23", "concrete"), 3.0, 0.9],
                        [A("L26", "snaps"), 1.6, 0.6], [A("L32", "shakes"), 1.8, 0.3]],
            "water": [[A("L04", ""), A("L29", "")]],  # the wet shaft and passage
            "taps": []}
