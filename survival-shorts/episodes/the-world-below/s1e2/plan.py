# S1E2 "The Shelter Below": the single source of truth for the photo episode (script: SCRIPT.md v2, approved).
# Same format as s1e1/plan.py. Build: python3 scripts/build_episode.py the-world-below/s1e2 check|jobs|voice|edit|subs

TEMPO = 1.1
GAP = 0.3
VOICES = {"N": "pqHfZKP75CvOlQylNhV4",      # narrator: Bill
          "MARA": "Xb7hH8MSUJpSbSDYk0k2",   # Alice
          "SUP": "pNInz6obpgDQGcFmaJgB",    # Adam
          "RUTH": "pFZP5JQG7iQjIQuC4Bku",   # Lily (calm, mature British)
          "RADIO": "onwK4e9ZLuTAKqWW03F9"}  # Daniel (steady broadcaster)

# ---------------- characters ----------------
SHEETS = {"hero": ["sheetA.png", "sheetB.png"], "mara": ["sheetMara.png"], "teo": ["sheetTeo.png"], "sup": ["sheetSup.png"], "ruth": ["sheetRuth.png"]}
SHEET_PROMPTS = {
 "sheetRuth.png": "RUTH: a stylized cartoon woman in her seventies, a retired tunnel engineer, calm and tough. Big smooth round head with warm off-white skin, no nose, small ears, white hair pulled back in a neat bun, small round wire glasses. Two dark oval eyes with tiny white catchlights behind the glasses, thin expressive eyebrows, a firm patient mouth. Long dark-green wool coat buttoned up, grey knitted scarf, dark trousers, sturdy black boots. She holds an old wind-up emergency radio with a folding crank handle.",
}
LOCK = {"ruth": "RUTH (exactly as in her reference sheet): elderly woman, white hair in a bun, small round wire glasses, long dark-green wool coat, grey scarf, wind-up radio."}

# ---------------- places and light ----------------
L = {
 "passage": "a narrow old brick passage behind a broken bricked-up doorway: cobwebs, damp bricks, an iron ladder climbing up into a black ventilation shaft, a rusty pipe running down into a hole in the floor",
 "gate": "the far end of the old brick passage: a heavy rusted iron gate with a chain, and behind its bars a narrow iron spiral staircase descending into darkness",
 "stairs": "a narrow iron spiral staircase winding down a round brick shaft, old rivets, damp walls",
 "shaft": "inside a narrow vertical brick ventilation shaft with an iron ladder bolted to the wall",
 "shafttop": "the top of the ventilation shaft: a rusted steel grate, and above it slabs of broken concrete from a collapsed building with a thin crack of grey daylight",
 "platform": "a deep underground metro platform after a collapse: curved vault of aged cream tiles, both tunnels blocked by fallen rock, wooden benches, people with bags sitting and lying on the floor",
 "shelter": "a 1941 deep air-raid shelter: a long arched tunnel of curved concrete segments, two rows of old iron bunk beds along both walls, blankets, crates, dozens of candles on shelves and bunks",
 "surface": "the ruined city above ground: broken buildings, a huge sinkhole, dust in the air, dusk",
 "diagram": "a clean explanatory illustration in the same art style, like a page from a survival manual",
 "flashback": "a flashback illustration in the same art style with a warm faded sepia tint",
}
def DARK(src): return f"Lighting: TOTAL DARKNESS. The only light comes from {src}; everything else falls into deep blue-black shadow."
HEAD = DARK("the white beam of Mara's headlamp")
FLAME = DARK("the small flame of a lighter and the glowing teal face of the hero's watch")
PHONES = DARK("a few phone screens glowing blue-white")
WATCH = DARK("the glowing teal face of the hero's watch and one phone screen")
CANDLE = "Lighting: warm flickering light from dozens of candles; deep shadows in the arches; a faint grey haze under the ceiling."
TORCH = DARK("one harsh white torch beam pointed straight at the viewer, and candles far behind")
DAYCRACK = "Lighting: a thin crack of cold grey daylight from above, and the white beam of a headlamp; everything else very dark."
DIAG = "Lighting: clear diagram lighting."

# ---------------- lines ----------------
LINES = [
 ("L01", "N", "[hushed, tense] A torch hits your face so hard you can't see who's holding it. [quiet] A woman's voice, old and very calm, asks you one question."),
 ("L02", "RUTH", "[calm, quiet, slightly menacing] How many of you are up there?"),
 ("L03", "N", "[low] You tell her the truth. [a beat, grim] That's your first mistake."),
 ("L04", "N", "[tense, quiet] Three taps came back from below. That was ten minutes ago. Now the three of you stand in a brick passage that nobody has walked through in eighty years."),
 ("L05", "N", "[ominous] The iron ladder goes up, into an old ventilation shaft. Up there is the city that tried to bury you."),
 ("L06", "N", "[curious, low] The pipe goes down, into a hole in the floor. And at the end of the passage, there's a gate. Rusted iron. Spiral stairs behind it, falling away into the dark."),
 ("L07", "N", "[slow] Mara puts her headlamp on the lock. Everything down here is rust and dust. [a beat] Except the padlock. [whispers] It's brand new."),
 ("L08", "N", "[ominous] Somebody went down those stairs... and locked the gate behind them."),
 ("L09", "N", "[urgent, low] But first, two hundred people are breathing air that's almost four percent carbon dioxide."),
 ("L10", "N", "[focused] Mara holds the lighter at the doorway. The flame doesn't just lean now. It bends flat, toward the shaft."),
 ("L11", "N", "[explaining] That shaft is a chimney. Warm air rises, and every breath you breathe out is warm. Give that air a way up, and fresh air is pulled in behind it, through every crack in the rubble."),
 ("L12", "N", "[determined] So you knock out every brick in the doorway."),
 ("L13", "N", "[relieved, warm] By noon, the headaches ease. People sit up. Somebody laughs, for the first time in three days."),
 ("L14", "N", "[curious] Mara wants to see where the air is going. So she climbs. Thirty metres of iron rungs, slick with damp. Her headlamp gets smaller and smaller, until it's a star."),
 ("L15", "N", "[tense, quiet] Then she calls down, very quietly. At the top, there's a steel grate. Above the grate, a crack of grey daylight... and concrete. Tons of it. A building came down on top of the shaft."),
 ("L16", "N", "[dread] And while she watches, a little dust trickles through the crack. [whispers] The building is still settling."),
 ("L17", "N", "[slow] When Mara comes down, she doesn't say anything for a long time. Then she says one sentence."),
 ("L18", "MARA", "[grave, quiet] If that building moves again, nobody should be on that ladder."),
 ("L19", "N", "[tense] That evening, the water runs out on the platform. The last tank is dry."),
 ("L20", "N", "[determined] So you stand on a bench, the way Mara did, and you ask the Supervisor where the bottles are."),
 ("L21", "SUP", "[smooth, confident] Safe. Rationed. In my staff room. For when it really matters."),
 ("L22", "N", "[bitter] A few people boo. More people nod. He's the one in the vest. He sounds like he has a plan."),
 ("L23", "N", "[slow, suspicious] And when the crowd goes back to their benches, he's smiling. [a beat] Like a man who already has somewhere else to go."),
 ("L24", "N", "[hushed] That night, the tapping comes back. Not three taps. Short ones and long ones. A pattern."),
 ("L25", "N", "[tense] Mara counts on her fingers, and her face goes white."),
 ("L26", "MARA", "[whispering, shaken] It's Morse code. S... T... A... Y."),
 ("L27", "N", "[whispers, ominous] Stay. Somebody down there doesn't want you to come."),
 ("L28", "N", "[quiet, tense] You can't sleep. So you're awake when the Supervisor creeps past the benches with a bag full of water bottles. [bitter] Your water. The water he locked away on Day Zero."),
 ("L29", "N", "[suspenseful] He walks straight into the passage, takes a key from his pocket, and opens the brand new lock."),
 ("L30", "N", "[realization, low] Five handprints on the wall. A scrap of high-vis on the bricks. It was him. He found this door on the very first day... and told no one."),
 ("L31", "N", "[hushed] You and Mara count to sixty. Then you follow him down."),
 ("L32", "N", "[slow, eerie] One hundred and twelve steps. With every turn, the air gets colder and stiller."),
 ("L33", "N", "[whispering] At the bottom, old black paint on the wall. A word and a year. [a beat] Shelter. Nineteen forty-one."),
 ("L34", "N", "[storyteller] During the Second World War, cities dug shelters deep beneath their underground railways, deep enough that the bombs couldn't reach. After the war, most were sealed and forgotten. [ominous] This one wasn't forgotten."),
 ("L35", "N", "[tense] Rows of iron bunks. Forty faces turning toward you. And candles. Dozens of them."),
 ("L36", "N", "[explaining, worried] Mara's eyes go straight to the candles, and you can see her counting. A burning candle eats oxygen and breathes out carbon dioxide. One candle puts out about as much as a resting person. [grave] Thirty candles, and this room is breathing like seventy people."),
 ("L37", "N", "[cold] And in the middle of it all, the Supervisor, handing your water to a white-haired woman with a radio on her knees."),
 ("L38", "N", "[measured] Her name is Ruth. She spent forty years as an engineer in these tunnels. When the ground moved, she led her people down an old shaft from the street. The shaft collapsed behind them."),
 ("L39", "RUTH", "[calm, matter-of-fact] Your supervisor found us on the first day. We made a deal. Water now... and when it gets bad up there, a bunk down here."),
 ("L40", "MARA", "[sharp] A bunk for who?"),
 ("L41", "N", "[slow, damning] Ruth looks at the Supervisor. The Supervisor looks at the floor. [bitter] For one person. Just him."),
 ("L42", "N", "[tense] Then the torch swings to your face."),
 ("L43", "RUTH", "[quiet, firm] How many of you are up there?"),
 ("L44", "N", "[low] And you tell her. Two hundred and twelve. [whispers] The whole shelter goes very, very quiet."),
 ("L45", "N", "[grim, understanding] That's why they tapped stay. There isn't enough room, or air, for two hundred more."),
 ("L46", "N", "[a little hope] But Ruth has something you haven't had for five days. News. A wind-up radio. No batteries. Turn the handle for a minute, and it talks for a few more."),
 ("L47", "N", "[tense, quiet] She turns the handle. Static. Then a tired, steady voice, reading a list."),
 ("L48", "RADIO", "[tired, steady broadcaster] Fulton Road: rescue continuing. Mercer Square: rescue continuing. Hollow Lane station: search ended. No survivors expected."),
 ("L49", "N", "[stunned, slow] You hear it twice before it sinks in. [quiet] Up there, they've stopped digging. [whispers, devastated] Up there, you're already dead."),
 ("L50", "N", "[urgent, breathless] You climb the hundred and twelve steps as fast as your lungs allow. But the news got to the platform before you did. Someone followed you down, heard the radio, and ran back up."),
 ("L51", "N", "[tense] People are crying. Someone is shouting at the Supervisor's empty bench. [slow dread] And Teo's bench is empty too."),
 ("L52", "N", "[quiet, dread] His green backpack is lying at the foot of the iron ladder. High above you, in the black of the shaft, you hear small hands on the rungs."),
 ("L53", "N", "[whispers, terrified] Teo is climbing. Alone. [slow, grim] Up the shaft that Mara said nobody should climb. Toward a building that's still falling down."),
]

# ---------------- cards (shown in the pause after a line) ----------------
CARDS = [
 ("L03", 1.4, "day", "DAY 3", "04:15"),
 ("L08", 1.2, "day", "06:30", "DAY 3"),
 ("L13", 2.4, "rule", "RULE 5", "Find the draft. Give the air a way out."),
 ("L18", 1.2, "day", "20:00", "DAY 3"),
 ("L27", 1.4, "day", "DAY 4", "02:00"),
 ("L33", 1.2, "day", "02:40", "DAY 4"),
 ("L36", 2.6, "rule", "RULE 6", "Every flame breathes your air. Blow out what you don't need."),
 ("L44", 1.4, "day", "DAY 5", "06:00"),
 ("L46", 2.4, "rule", "RULE 7", "Keep a radio that doesn't need batteries."),
]
OUTRO = [("end", 3.2, "TO BE CONTINUED...", ""), ("title", 2.6, "THE WORLD BELOW", "EPISODE 2")]

# ---------------- shots ----------------
SHOTS = []
def S(id, line, cue, cast, place, light, desc, cam="push", fx=(), ref=None, use=None):
    SHOTS.append(dict(id=id, line=line, cue=cue, cast=cast, place=place, light=light, desc=desc, cam=cam, fx=list(fx), ref=ref, use=use))

# COLD OPEN (Day 4 · 02:40, the shelter)
S("S001", "L01", "", ["hero"], "shelter", TORCH, "Close-up: the hero squinting into a blinding white torch beam pointed straight at him, one hand raised against the glare, orange cap, eyes narrowed.", "push", ["glowWarm"])
S("S002", "L01", "a#1", ["ruth"], "shelter", TORCH, "Behind the blinding torch beam: only the silhouette of an old woman with her hair in a bun, small round glasses glinting, candles glowing far behind her.", "push")
S("S003", "L02", "", ["ruth"], "shelter", TORCH, "Extreme close-up: Ruth's round glasses reflecting the torch, her calm mouth half in shadow.", "push")
S("S004", "L03", "", ["hero"], "shelter", CANDLE, "From behind the hero: he stands at the end of a candle-lit arched tunnel facing a crowd of silent silhouettes on iron bunks.", "pull")
S("S005", "L03", "thats", ["hero"], "shelter", CANDLE, "Close-up of the hero's face, grim, a drop of sweat, candlelight on one side.", "push")
# DAY 3 · DOWN OR UP
S("S006", "L04", "", ["hero", "mara", "teo"], "passage", HEAD, "The hero, Mara and Teo standing together in the old brick passage, cobwebs everywhere, Mara's headlamp lighting the bricks.", "push")
S("S007", "L04", "now", [], "passage", HEAD, "Wide view along the old brick passage: thick dust on the floor, cobwebs, untouched for decades, a headlamp beam cutting through.", "pushR")
S("S008", "L05", "", [], "passage", HEAD, "", "tiltUp", use="e1_S118.png")
S("S009", "L05", "up#1", [], "surface", "Lighting: cold dusk light, dust in the air.", "The ruined city above: broken buildings leaning, a huge sinkhole swallowing a street, dust drifting, no people.", "pull", ["dust"])
S("S010", "L06", "", [], "passage", HEAD, "", "push", use="e1_S119.png")
S("S011", "L06", "and", ["mara"], "gate", HEAD, "Mara's headlamp beam landing on a heavy rusted iron gate at the far end of the passage.", "push")
S("S012", "L06", "spiral", [], "gate", HEAD, "Through the bars of the gate: a narrow iron spiral staircase disappearing down into blackness.", "tiltDown")
S("S013", "L07", "", ["mara"], "gate", HEAD, "Mara crouching at the gate, her headlamp aimed at the lock and chain.", "push")
S("S014", "L07", "except", [], "gate", HEAD, "Extreme close-up: an old rusted chain wrapped around the gate bars, locked with a shiny brand-new brass padlock gleaming in the headlamp beam.", "push", ["glowWarm"])
S("S015", "L08", "", [], "stairs", HEAD, "Looking down the spiral staircase: one fresh muddy footprint on a dusty iron step, the steps winding away into darkness.", "tiltDown")
# 06:30 · BREATHING ROOM
S("S016", "L09", "", [], "platform", PHONES, "The dark platform: people slumped against the tiles, panting, sweating, rubbing their heads, lit by a few phones.", "push")
S("S017", "L09", "four", [], "platform", PHONES, "Close-up: an exhausted man breathing hard through his mouth, sweat on his forehead, phone light from below.", "push")
S("S018", "L10", "", ["mara", "hero"], "passage", FLAME, "At the broken doorway: Mara holding a lit lighter; the flame bent almost flat, pointing into the passage toward the shaft; the hero watching.", "push", ["glowWarm"])
S("S019", "L11", "", [], "diagram", DIAG, "Cross-section diagram: the platform, the doorway, the passage and the tall vertical shaft; warm orange arrows of air rising up the shaft, cool blue arrows of fresh air coming in through cracks in the rubble.", "tiltUp")
S("S020", "L11", "give", [], "shaft", HEAD, "Looking up the shaft from the bottom: dust motes streaming upward through the headlamp beam like smoke up a chimney.", "tiltUp", ["dust"])
S("S021", "L12", "", ["hero"], "passage", PHONES, "The hero and two other men swinging a metal bar, knocking the last bricks out of the doorway, dust flying.", "hold", ["shake", "dust"])
S("S022", "L13", "", [], "platform", PHONES, "On the dark platform people are sitting up, breathing easier; a mother smiles at her child; a few phones light their faces.", "pull")
S("S023", "L13", "somebody", [], "platform", PHONES, "Close-up of an old man laughing, tears in his eyes, a phone lighting his face.", "push")
# DAY 3 · THE TOP OF THE SHAFT
S("S024", "L14", "", ["mara"], "shaft", HEAD, "From below: Mara starting to climb the wet iron ladder, headlamp on, tool belt, looking up.", "tiltUp")
S("S025", "L14", "her", [], "shaft", HEAD, "Looking straight up the black shaft: a tiny star of headlamp light very far above.", "tiltUp")
S("S026", "L15", "", ["mara"], "shaft", DAYCRACK, "Near the top of the shaft: Mara gripping the rungs, looking up, her face lit by her headlamp and a sliver of grey daylight.", "push")
S("S027", "L15", "at", [], "shafttop", DAYCRACK, "Point of view looking up: a rusted steel grate, and above it broken concrete slabs with a thin crack of grey daylight.", "push")
S("S028", "L15", "building", [], "shafttop", DAYCRACK, "", "pull", use="S027")  # regeneration blocked by Flow; reuse the grate/concrete view with a pull-out
S("S029", "L16", "", [], "shafttop", DAYCRACK, "Extreme close-up: a thin stream of dust trickling through the crack in the concrete, falling through the headlamp beam.", "push", ["dust"])
S("S030", "L16", "the#1", ["mara"], "shafttop", DAYCRACK, "Close-up of Mara frozen on the ladder, dust falling on her cap and headlamp, eyes wide.", "push", ["dust"])
S("S031", "L17", "", ["mara", "hero"], "passage", HEAD, "Mara sitting at the foot of the ladder, staring at nothing; the hero kneeling beside her.", "push")
S("S032", "L18", "", ["mara"], "passage", HEAD, "Close-up of Mara speaking gravely, her headlamp switched off, faint light from below.", "push")
# 20:00 · WATER
S("S033", "L19", "", ["hero"], "platform", PHONES, "The hero tipping an empty water container over a cup; not a single drop comes out; phone light.", "push")
S("S034", "L19", "the#2", [], "platform", PHONES, "Close-up: the bottom of an empty, dry water tank lit by a phone torch.", "push")
S("S035", "L20", "", ["hero"], "platform", PHONES, "The hero standing on a wooden bench in the dark, addressing the crowd, phone lights pointed at him.", "pull")
S("S036", "L21", "", ["sup"], "platform", PHONES, "The Supervisor answering calmly with his palms open, his high-vis vest reflecting the phone lights.", "push")
S("S037", "L22", "", [], "platform", PHONES, "The crowd divided: a few people booing, more people nodding, faces lit from below.", "panR")
S("S038", "L22", "hes", ["sup"], "platform", PHONES, "The Supervisor in the middle of the crowd, people looking at him with trust.", "push")
S("S039", "L23", "", ["sup"], "platform", PHONES, "Close-up: the Supervisor turning away from the crowd with a small secret smile.", "push")
S("S040", "L24", "", [], "passage", DARK("faint teal watch light"), "The rusty pipe in the dark passage vibrating, small sound rings drawn around it.", "push", ["shake"])
S("S041", "L24", "short", [], "diagram", DIAG, "Sound rings travelling along a metal pipe in a pattern of short and long pulses, shown as small dots and dashes of light along the pipe (no letters).", "panR")
S("S042", "L25", "", ["mara"], "passage", HEAD, "Mara counting on her fingers in her own headlamp light, her face going pale.", "push")
S("S043", "L26", "", ["mara"], "passage", HEAD, "Close-up of Mara whispering, shaken, eyes wide.", "push")
S("S044", "L27", "", ["hero", "mara"], "passage", HEAD, "The hero and Mara staring down at the black hole in the floor where the pipe disappears.", "tiltDown")
# DAY 4 · THE KEY
S("S045", "L28", "", ["hero"], "platform", WATCH, "The hero lying awake on the platform floor in the dark, eyes open, his watch glowing teal.", "push", ["glowTeal"])
S("S046", "L28", "your", ["sup"], "platform", DARK("a dim phone screen held low"), "The Supervisor creeping between sleeping people, carrying a heavy bag full of water bottles.", "panR")
S("S047", "L29", "", ["sup"], "gate", DARK("one small torch held in the Supervisor's mouth"), "The Supervisor unlocking the shiny brass padlock with a key, glancing over his shoulder.", "push")
S("S048", "L30", "", [], "passage", FLAME, "", "push", use="e1_S004.png")
S("S049", "L30", "a", [], "passage", FLAME, "", "push", use="e1_S107.png")
S("S050", "L30", "it", ["sup"], "passage", DARK("a small torch"), "Close-up: the Supervisor's big hand pressing flat on the dusty bricks, fitting exactly into one of the handprints.", "push")
S("S051", "L31", "", ["hero", "mara"], "gate", DARK("a faint torchlight disappearing down the stairs"), "The hero and Mara hiding behind the gate frame, watching a torchlight disappear down the spiral stairs.", "push")
S("S052", "L32", "", ["hero", "mara"], "stairs", HEAD, "Looking down the spiral staircase from above: the hero and Mara descending, headlamp beam on the iron steps.", "tiltDown")
S("S053", "L32", "with", ["hero"], "stairs", HEAD, "Close-up: the hero's breath fogging in the cold air on the stairs.", "push")
S("S054", "L33", "", [], "stairs", HEAD, "At the bottom of the stairs: old black stencilled paint on a concrete wall, faded shapes, lit by the headlamp.", "push")
S("S055", "L33", "shelter", [], "shelter", DARK("a warm glow of candles far down a tunnel"), "A dark arched tunnel entrance at the bottom of the stairs, with a faint warm candle glow far inside.", "push")
# 02:40 · THE SHELTER
S("S056", "L34", "", [], "flashback", "Lighting: dim bulbs in a 1940s shelter.", "1940s families sleeping in rows of bunk beds in a deep arched shelter, people in wartime clothes, a child holding a teddy bear.", "push")
S("S057", "L34", "after", [], "flashback", "Lighting: grey daylight.", "1940s workmen bricking up the entrance of a deep shelter.", "push")
S("S058", "L34", "this", [], "shelter", CANDLE, "The arched shelter tunnel today: rows of old iron bunks lit by candles, warm and eerie.", "push")
S("S059", "L35", "", [], "shelter", CANDLE, "Rows of iron bunks with about forty people sitting up and turning to look toward the viewer, candle-lit faces.", "pull")
S("S060", "L35", "and", [], "shelter", CANDLE, "Close-up: dozens of burning candles crowded on a shelf and on crates.", "push", ["glowWarm"])
S("S061", "L36", "", ["mara"], "shelter", CANDLE, "Close-up of Mara's eyes in the candlelight, counting the flames.", "push")
S("S062", "L36", "a", [], "diagram", DIAG, "Diagram: a burning candle beside a resting person; both have small arrows of oxygen going in and equal arrows of carbon dioxide coming out.", "push")
S("S063", "L36", "thirty", [], "shelter", CANDLE, "Wide shelter view: candle flames everywhere and a thin grey haze hanging under the arched ceiling.", "pull")
S("S064", "L37", "", ["sup", "ruth"], "shelter", CANDLE, "The Supervisor handing the bag of water bottles to Ruth, who sits on a bunk with a wind-up radio on her knees.", "push")
S("S065", "L38", "", ["ruth"], "shelter", CANDLE, "Medium shot of Ruth on her bunk, calm and composed, radio on her knees, candles behind her.", "push")
S("S066", "L38", "when", ["ruth"], "shaft", DARK("several torches"), "Ruth leading a line of people down an old ladder in a narrow brick street shaft, torches in hand, dust falling from above.", "tiltDown", ["dust"])
S("S067", "L38", "the#2", [], "shaft", DARK("dust-filled torchlight"), "Rocks and rubble crashing down a narrow vertical shaft, a cloud of dust.", "hold", ["shake", "dust"])
S("S068", "L39", "", ["ruth"], "shelter", CANDLE, "Close-up of Ruth speaking calmly, candlelight in her round glasses.", "push")
S("S069", "L40", "", ["mara"], "shelter", CANDLE, "Mara stepping forward, sharp and angry.", "push")
S("S070", "L41", "", ["ruth"], "shelter", CANDLE, "Ruth turning her head to look at someone off-frame, eyebrows raised.", "push")
S("S071", "L41", "supervisor#1", ["sup"], "shelter", CANDLE, "The Supervisor looking down at the floor, ashamed, avoiding everyone's eyes.", "push")
S("S072", "L41", "for", [], "shelter", CANDLE, "Close-up: one empty iron bunk with a neatly folded blanket and a yellow high-vis vest laid on top of it.", "push")
S("S073", "L42", "", ["hero"], "shelter", TORCH, "", "push", ["glowWarm"], use="S001")
S("S074", "L43", "", ["ruth"], "shelter", TORCH, "Ruth holding the torch steady, her glasses glinting, face calm and serious.", "push")
S("S075", "L44", "", ["hero"], "shelter", CANDLE, "The hero answering, grim, candlelight on his face.", "push")
S("S076", "L44", "the", [], "shelter", CANDLE, "Wide: everyone in the shelter frozen and silent, the candle flames perfectly still.", "pull")
# DAY 5 · THE RADIO
S("S077", "L45", "", [], "shelter", CANDLE, "A packed row of bunks: people squeezed together, a thin haze in the air.", "push")
S("S078", "L46", "", ["ruth"], "shelter", CANDLE, "Close-up of Ruth lifting the old wind-up radio onto her lap.", "push")
S("S079", "L46", "a", ["ruth"], "shelter", CANDLE, "Extreme close-up: Ruth's hand turning the folding crank of the radio; a faint glow from its dial.", "push")
S("S080", "L47", "", ["hero", "mara", "ruth", "sup"], "shelter", CANDLE, "The hero, Mara, Ruth and the Supervisor gathered around the radio in candlelight with shelter people leaning in.", "push")
S("S081", "L47", "then", [], "shelter", CANDLE, "Extreme close-up: the small speaker grille of the radio with a faint dial glow.", "push")
S("S082", "L48", "", [], "surface", "Lighting: night, floodlights.", "Rescue workers with helmets and floodlights digging through a collapsed street at night.", "push")
S("S083", "L48", "mercer", [], "surface", "Lighting: night, floodlights.", "An excavator and rescuers working on a collapsed square at night under bright work lights.", "push")
S("S084", "L48", "hollow", [], "surface", "Lighting: cold rain at night, no floodlights.", "A collapsed metro station entrance buried in rubble, barrier tape across it, no rescuers, empty and dark in the rain.", "push")
S("S085", "L49", "", ["hero"], "shelter", CANDLE, "Close-up of the hero's face, stunned, not moving.", "push")
S("S086", "L49", "up", [], "surface", "Lighting: grey dawn, rain.", "Rescuers packing up equipment and walking away from the buried station entrance.", "pull")
S("S087", "L49", "up#1", ["hero"], "shelter", CANDLE, "Extreme close-up of the hero's eyes, wet, devastated.", "push")
# DAY 5 · TAG
S("S088", "L50", "", ["hero"], "stairs", WATCH, "The hero running up the spiral iron staircase, his watch glowing, breathing hard.", "tiltUp", ["glowTeal"])
S("S089", "L50", "but", [], "platform", PHONES, "On the platform: people crying and arguing in the dark, phone lights waving.", "push")
S("S090", "L51", "", [], "platform", PHONES, "A man shouting at an empty wooden bench.", "push")
S("S091", "L51", "and", [], "platform", PHONES, "An empty bench with a small folded blanket on it, lit by one phone.", "push")
S("S092", "L52", "", [], "passage", PHONES, "A small green backpack lying alone on the floor at the foot of the iron ladder.", "push")
S("S093", "L52", "high", ["teo"], "shaft", DAYCRACK, "Looking straight up the black shaft: a tiny figure of a boy climbing far above, toward a faint grey crack of light.", "tiltUp")
S("S094", "L53", "", ["teo"], "shaft", DARK("a faint grey light from far above"), "Close-up: Teo's small hands gripping a wet iron rung, dust falling past them.", "push", ["dust"])
S("S095", "L53", "up", ["teo"], "shafttop", DAYCRACK, "Teo far below the steel grate at the top of the shaft, dust trickling through the crack above him.", "tiltUp", ["dust"])
S("S096", "L53", "toward", [], "shafttop", DAYCRACK, "", "push", ["shake", "dust"], use="S029")

# ---------------- sound bed cues ----------------
def AMB(A, dur):
    morse = []  # S ... T - A .- Y -.-- (dots short, dashes as heavier taps with a longer pause)
    t = A("L24", "short")
    for sym in "... - .- -.--".split(" "):
        for ch in sym:
            morse.append([round(t, 3), 0.8 if ch == "." else 1.1, 0.85]); t += 0.22 if ch == "." else 0.5
        t += 0.45
    return {"pad": 0.9, "hum_until": -3,  # the fans died in E1: no hum at all
            "rumbles": [[A("L05", "up#1"), 2.0, 0.35], [A("L16", ""), 2.4, 0.4], [A("L38", "the#2"), 2.6, 0.8], [A("L53", "toward"), 4.0, 1.0]],
            "water": [[A("L04", ""), A("L31", "")]],  # station only, not the shelter
            "static": [[A("L47", "static") - 0.1, A("L48", "") + 0.3]],
            "taps": morse}
