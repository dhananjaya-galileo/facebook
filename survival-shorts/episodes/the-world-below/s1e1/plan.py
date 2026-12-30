# S1E1 "Seventy Hours": the single source of truth for the photo episode.
# LINES: narration/dialogue takes (ElevenLabs v3 with emotion tags; voice per speaker).
# SHOTS: one still per shot, cut in on a cue word of a line (word#n = n-th occurrence, "" = line start).
# CARDS: shown in the pause after (or before) a line.  scripts/build_episode.py turns this into images jobs,
# voice takes, a word-timed edit and a sound bed.

TEMPO = 1.1   # the v3 narrator reads ~133 wpm with long dramatic pauses; 1.1x keeps the emotion and tightens the pace
GAP = 0.3     # breath between lines (s)
VOICES = {"N": "pqHfZKP75CvOlQylNhV4",   # narrator: Bill (free premade, older American)
          "MARA": "Xb7hH8MSUJpSbSDYk0k2",  # Alice (free premade, clear British)
          "SUP": "pNInz6obpgDQGcFmaJgB"}   # Adam (free premade, firm)

# ---------------- characters (Flow sheets; hero sheets already exist) ----------------
SHEETS = {
    "hero": ["sheetA.png", "sheetB.png"],
    "mara": ["sheetMara.png"], "teo": ["sheetTeo.png"], "sup": ["sheetSup.png"],
}
SHEET_PROMPTS = {
 "sheetMara.png": "MARA: a stylized cartoon woman in her forties, metro maintenance engineer. Big smooth round head with warm off-white skin, no nose, small ears, short practical dark-grey hair tucked under a GREY work cap with a small black HEADLAMP strapped to the front. Two dark oval eyes with tiny white catchlights, thin expressive eyebrows, a calm determined mouth. Dark teal work jacket with silver reflective stripes on the arms, black work trousers with knee pads, black boots, a leather tool belt.",
 "sheetTeo.png": "TEO: a stylized cartoon boy, eight years old, small and thin. Big smooth round head with warm off-white skin, no nose, small ears, messy light-brown hair. Two big dark oval eyes with white catchlights, thin expressive eyebrows, small mouth. Yellow raincoat-style jacket unzipped over a striped red-and-white t-shirt, blue jeans, small white sneakers, and a GREEN backpack he never takes off.",
 "sheetSup.png": "THE SUPERVISOR: a stylized cartoon man in his fifties, big and broad. Big smooth round head with warm off-white skin, no nose, small ears, thinning slicked-back black hair, a thick black moustache. Two dark oval eyes with tiny white catchlights, heavy thick eyebrows, a stubborn mouth. A bright YELLOW high-visibility vest with silver stripes over a white shirt and a dark tie, grey suit trousers, black shoes, a walkie-talkie and a big ring of keys on his belt.",
}

# ---------------- places and light ----------------
L = {
 "platform": "a deep underground metro platform: curved barrel-vault ceiling of aged cream tiles, the track bed with two rails on the left, a yellow safety line, wooden benches against the right wall, a teal station-name sign with no readable text",
 "sealed": "a deep underground metro platform after a collapse: curved vault of aged cream tiles, both dark tunnel mouths blocked by piles of fallen rock and twisted rails, dust on everything, wooden benches, people with bags sitting on the floor",
 "escalator": "a long steep escalator shaft with escalators side by side, bronze lamp posts with glowing tops between them, a curved tiled tunnel",
 "passage": "a narrow concrete side passage off the platform leading to a plant room: pipes and cable trays on the walls, a yellow diesel generator on a metal skid",
 "staff": "the end of the platform where a grey metal staff-room door with a small wired-glass window stands next to two emptied vending machines",
 "toilets": "small tiled staff toilets: white toilets with ceramic cisterns (water tanks) on the wall behind them",
 "control": "a cramped station control room: dead monitors, a desk with a dead phone, a grey metal plan chest with wide shallow drawers",
 "tunnelend": "the end of the platform where the rails run into a huge pile of fallen rock that blocks the tunnel; dark water covering the track bed below the platform edge",
 "poster": "the far end wall of the platform: old cream tiles, a faded vintage travel poster with no readable text, and below it a rectangle of newer, slightly different tiles where an old doorway was bricked up",
 "hidden": "a narrow old brick passage behind the wall: cold moving air, cobwebs, an iron ladder climbing up into blackness, a rusty pipe running down the wall into a hole in the floor",
 "diagram": "a clean explanatory illustration in the same art style, like a page from a survival manual",
 "flashback": "a flashback illustration in the same art style with a warm faded sepia tint",
}
LIT = "Lighting: dim warm amber ceiling light strips, dusty air, deep slate-blue shadows."
def DARK(src): return f"Lighting: TOTAL DARKNESS. The only light comes from {src}; everything else falls into deep blue-black shadow."

# ---------------- lines ----------------
# (id, speaker, tagged text)
LINES = [
 ("L01", "N", "[hushed, tense] On Day Three, at ten past four in the morning, your lighter flame bends sideways. [slower] Not toward the tunnel. Toward a solid wall."),
 ("L02", "N", "[whispering] Something behind that wall is pulling in the air. And on the tiles, at the height of your face, are five fresh handprints."),
 ("L03", "N", "[a beat, then dry] Seventy hours earlier, you were just a person holding a coffee."),
 ("L04", "N", "[calm, matter-of-fact] At twelve past six, the platform shakes. [tense] And every phone at Hollow Lane station screams at once."),
 ("L05", "N", "[urgent, reading an alert] Ground collapse warning. Move away from buildings. Find open ground."),
 ("L06", "N", "[quietly, uneasy] You're forty metres under the city, on Platform Four, in an orange cap, [dry, a little sad] holding a coffee you'll never finish."),
 ("L07", "N", "[building tension] The escalators are packed with people running up."),
 ("L08", "N", "[ominous, slower] Then the people at the top... start running back down. [grim] There is no open ground left up there."),
 ("L09", "N", "[sharp] A second shock. [tense] Dust pours from the ceiling, and the escalator shaft fills with rock."),
 ("L10", "N", "[a breath of relief] The lights stay on."),
 ("L11", "N", "[quiet, uneasy] Then you notice something. Not a sound. The end of one. [slow, ominous] The deep hum of the tunnel fans winds down... and stops."),
 ("L12", "N", "[grim, low] Down here, that is the most dangerous silence there is."),
 ("L13", "N", "[matter-of-fact] Three hours later, someone counts. Two hundred and fourteen people. Both tunnels blocked by rock."),
 ("L14", "N", "[curious] A woman in a grey work cap with a headlamp climbs onto a bench. Mara. She maintains these tunnels."),
 ("L15", "MARA", "[firm, calm] Listen to me. We are not going to run out of oxygen first."),
 ("L16", "N", "[dry] People actually look relieved."),
 ("L17", "MARA", "[serious, measured] Every breath you let out is carbon dioxide. Normal air has four hundredths of a percent. At three percent, you get headaches and you can't catch your breath. [grave] At four, it starts to kill."),
 ("L18", "N", "[quiet, tense] Two hundred people. One sealed tunnel. No fans. She does the maths on a timetable. [ominous] Four days. Maybe five."),
 ("L19", "N", "[wary] Then a man in a high-vis vest climbs onto the next bench. The station supervisor."),
 ("L20", "SUP", "[loud, confident] There's a diesel generator in the plant room. I'm getting those fans running!"),
 ("L21", "N", "[ironic] The whole platform cheers. [low, foreboding] Mara doesn't. Her face goes white."),
 ("L22", "N", "[tense] Twenty minutes later, you find out why. The generator roars to life in the side passage."),
 ("L23", "N", "[flat] The fans don't move. Their wiring died with the shaft above."),
 ("L24", "N", "[bitter] But the engine keeps running, because the supervisor won't admit it was for nothing."),
 ("L25", "N", "[serious, explaining] An engine in a sealed tunnel does two things. It eats your oxygen. And it breathes out carbon monoxide, [quiet] a gas you can't see and can't smell."),
 ("L26", "N", "[tense] The headaches start near the passage. [slower, dread] A man by the wall gets dizzy, sits down... and doesn't get up."),
 ("L27", "N", "[urgent] You and Mara push through the fumes, and you rip out the fuel line."),
 ("L28", "N", "[quiet] Silence again."),
 ("L29", "N", "[cold] The supervisor looks at you like you've stolen something from him."),
 ("L30", "N", "[ominous] That night, every bottle from the vending machines ends up behind the door of his staff room."),
 ("L31", "N", "[slow, dread] And at eleven fifty-two, the lights go out. [whispers] All of them."),
 ("L32", "N", "[hushed] In the dark, two hundred phones light up, and the battery numbers start falling like a countdown."),
 ("L33", "N", "[calm, deliberate] You switch yours off. You keep one thing lit: the watch on your wrist."),
 ("L34", "N", "[storyteller, intrigued] In 1962, a scientist spent two months in a cave with no clock. When they came to get him, he was sure he had four weeks left. [quiet] Without daylight, your brain quietly loses days."),
 ("L35", "N", "[firm] Your watch says Day One. [uneasy] Nobody else down here is sure."),
 ("L36", "N", "[soft, sad] Against the tiles sits a boy with a green backpack. Teo. Eight. His parents went up the escalator to see what was happening. They never came down."),
 ("L37", "N", "[guilty] You have no water to give him."),
 ("L38", "N", "[intrigued] But Mara walks into the staff toilets and lifts the lid off the cistern. Not the bowl. The tank. [explaining] If there's no cleaning block in it, that's the same clean water as your kitchen tap. Six litres in every one."),
 ("L39", "N", "[hushed] That night, Teo grabs your sleeve. [whispers] I heard my mum, he whispers. In the tunnel."),
 ("L40", "N", "[slow, eerie] Both tunnels are blocked. There is nobody in the tunnel. [whispers] Is there?"),
 ("L41", "N", "[quiet, tense] You take Teo's hand and walk to the end of the platform, where the rails disappear under the rock."),
 ("L42", "N", "[whispering] It isn't a voice. [a beat] It's water."),
 ("L43", "N", "[explaining, low] Deep tunnels sit below the water table. Pumps lift millions of litres out of them every day. Nobody notices, until the power dies."),
 ("L44", "N", "[grim] The pumps died with the lights. The water is already over the rails, and it's rising about a centimetre an hour."),
 ("L45", "N", "[tense] You crouch and touch it... and pull your hand back. [shocked whisper] It's warm."),
 ("L46", "N", "[thinking] Groundwater is never warm. Warm water comes from a pipe. [ominous] And a pipe has to come from somewhere."),
 ("L47", "N", "[heavy, tired] By Day Two, the air feels thick, like breathing through a scarf. Everyone has the same headache. People are panting while sitting still."),
 ("L48", "N", "[frustrated] And most of them are making it worse. They're sleeping flat on the floor."),
 ("L49", "N", "[explaining] Carbon dioxide is heavier than air. In still air, it sinks and pools at the bottom. The floor is the worst place to put your face."),
 ("L50", "N", "[gentle] You lift Teo onto a bench. You stop talking unless you have to. A calm body uses a fraction of the air that a panicking one does."),
 ("L51", "N", "[determined] Mara wants the station plans. Every forgotten door down here is on a map in the control room. [effort] She forces the door."),
 ("L52", "N", "[stunned, quiet] The map drawer is empty."),
 ("L53", "N", "[cold, suspicious] Somebody took the maps. Somebody who doesn't want anyone else to find the way out."),
 ("L54", "N", "[mysterious] If you can't read a map, you can still read the air. Air always moves toward an opening, and even a tiny draught will bend a flame."),
 ("L55", "N", "[focused] You flick your lighter and hold it very still. The flame stands straight up. [flat] Dead air."),
 ("L56", "N", "[tense, building] You walk the platform. Fifty metres. A hundred. Nothing."),
 ("L57", "N", "[sudden, hushed] Then, beside an old poster near the blocked end, the flame leans. [whispers] Toward the wall."),
 ("L58", "N", "[investigating] Behind the poster, the tiles are newer than the rest. Somebody bricked up a doorway here, a long time ago. There's a gap at the bottom just wide enough to breathe through."),
 ("L59", "N", "[slow, dread] You sweep your light across it. [whispers] Five fresh handprints. In the dust. [ominous] Somebody has gone through this wall since the collapse."),
 ("L60", "N", "[quiet, steady] Ten past four. Your watch is the only clock anyone trusts now."),
 ("L61", "N", "[urgent, low] The water is knee-deep on the tracks. In two more days it reaches the platform. [grim] The air will turn sooner."),
 ("L62", "N", "[effort, tense] You, Mara and Teo pull the loose bricks away. Behind them: a passage, cold moving air, an iron ladder climbing into black, and a pipe running down the wall."),
 ("L63", "N", "[instructive] When you're trapped, you don't scream for help. Screaming wastes air and fills your lungs with dust. You tap on a pipe. Metal carries sound a long way, and rescuers listen for it."),
 ("L64", "N", "[tense, slow] You tap three times. [a long pause] You wait."),
 ("L65", "N", "[whispers] Three taps come back."),
 ("L66", "N", "[low, dread] In the beam of Mara's headlamp, you see her face. [slow] The taps didn't come from above you. [whispers, chilling] They came from below."),
]

# ---------------- cards (shown in a pause) ----------------
# (after line id | "start", seconds, kind, title, sub)
CARDS = [
 ("L03", 1.4, "day", "DAY 0", "06:12"),
 ("L12", 1.3, "day", "+3 HOURS", "09:40"),
 ("L18", 2.6, "rule", "RULE 1", "It's not the oxygen that gets you first. It's the carbon dioxide."),
 ("L21", 1.3, "day", "11:05", "DAY 0"),
 ("L31", 1.4, "day", "DAY 1", "09:14"),
 ("L33", 2.4, "rule", "RULE 2", "Keep track of time."),
 ("L40", 1.3, "day", "23:50", "DAY 1"),
 ("L46", 1.4, "day", "DAY 2", "07:30"),
 ("L49", 2.4, "rule", "RULE 3", "Stay high. Move less. Breathe slow."),
 ("L53", 1.3, "day", "21:00", "DAY 2"),
 ("L59", 1.4, "day", "DAY 3", "04:10"),
 ("L63", 2.2, "rule", "RULE 4", "Tap. Don't shout."),
]

# ---------------- outro (after the last line) ----------------
OUTRO = [("end", 3.2, "TO BE CONTINUED...", ""), ("title", 2.6, "THE WORLD BELOW", "EPISODE 1")]

# ---------------- shots ----------------
# S(id, line, cue, cast, place, light, description, cam="push", fx=(), ref=None, use=None)
#   use = existing image file (no generation); ref = earlier shot to attach as a reference (same frame/place)
SHOTS = []
def S(id, line, cue, cast, place, light, desc, cam="push", fx=(), ref=None, use=None):
    SHOTS.append(dict(id=id, line=line, cue=cue, cast=cast, place=place, light=light, desc=desc, cam=cam, fx=list(fx), ref=ref, use=use))

FLAME = DARK("the small flame of a lighter and the glowing teal face of the hero's watch")
PHONES = DARK("dozens of phone screens glowing blue-white like stars")
HEAD = DARK("the white beam of Mara's headlamp")
WATCH = DARK("the glowing teal face of the hero's watch and one phone screen")

# COLD OPEN (Day 3, darkness)
S("S001", "L01", "", ["hero"], "poster", FLAME, "Extreme close-up of the hero's hand in the dark holding a lit lighter; the small flame bends sharply sideways to the right; his watch glows teal on the same wrist.", "pushR", ["glowWarm"])
S("S002", "L01", "not", ["hero"], "poster", FLAME, "Wide dark shot: the hero crouched beside the tiled end wall of the platform, holding out the lighter; the flame leans toward the wall; behind him the dark flooded track bed.", "push", ["glowWarm"])
S("S003", "L02", "", [], "poster", FLAME, "Close-up of the base of the bricked-up patch of tiles: a thin black gap at the bottom, fine dust drifting INTO the gap, lit by a flickering lighter flame from the side.", "push", ["glowWarm"])
S("S004", "L02", "and", ["hero"], "poster", FLAME, "Over the hero's shoulder: on the dusty cream tiles at face height, five fresh handprints pressed into the grey dust; the hero's face half-lit by the flame, eyes wide.", "pushR", ["glowWarm"])
S("S005", "L03", "", ["hero"], "platform", "Lighting: bright normal morning light, warm and calm.", "Flashback to the calm morning: medium shot of the hero relaxed on the busy lit platform, sipping coffee from a paper cup, glancing at his watch, small content smile.", "push")
# DAY 0
S("S006", "L04", "", ["hero"], "platform", LIT, "", "push", use="img1.png")
S("S007", "L04", "shakes", ["hero"], "platform", LIT, "", "hold", ["shake", "flicker", "dust"], use="img2.png")
S("S008", "L04", "and", ["hero"], "platform", LIT, "", "push", ["glowRed"], use="img3.png")
S("S009", "L05", "", [], "platform", LIT, "Over the shoulders of a row of commuters: every person staring down at a phone glowing bright red with a white warning triangle (no readable text); worried faces lit red.", "panR", ["glowRed"])
S("S010", "L05", "find", ["hero"], "platform", LIT, "", "push", ["glowRed"], use="img4.png")
S("S011", "L06", "", [], "diagram", "Lighting: cool early-morning light above ground, warm light far below.", "Dramatic vertical cross-section: a city street with buildings and traffic at the top, thick layers of earth, rock and pipes below, and far, far down a tiny lit metro platform full of people.", "tiltDown")
S("S012", "L06", "holding", ["hero"], "platform", LIT, "", "pull", ["dust"], use="img5.png")
S("S013", "L07", "", ["hero"], "escalator", LIT, "", "push", use="img6.png")
S("S014", "L08", "", ["hero"], "escalator", LIT, "", "push", ["shake", "dust"], use="img7.png")
S("S015", "L08", "there", [], "escalator", LIT, "Looking up the escalator shaft from the bottom: at the very top, where the exit should be, a solid wall of jammed rock and dust; a bent handrail sticking out; no daylight.", "tiltUp", ["dust"], ref="S014")
S("S016", "L09", "", ["hero"], "platform", LIT, "Wide shot of the platform at the second tremor: chunks of tile and thick dust pouring from the ceiling, commuters ducking and covering their heads, the hero shielding his head with one arm while his coffee spills.", "hold", ["shake", "flicker", "dust"], ref="S006")
S("S017", "L09", "dust", [], "escalator", LIT, "The bottom of the escalator shaft completely filled with broken rock and rubble spilling onto the floor, a cloud of dust rolling out, commuters backing away.", "pull", ["dust"], ref="S014")
S("S018", "L10", "", ["hero"], "sealed", LIT, "The ceiling light strips flicker but stay lit; dusty air hangs under them; people slowly lowering their arms and looking up, the hero among them.", "push", ["flicker", "dust"])
S("S019", "L11", "", ["hero"], "sealed", LIT, "Close-up of the hero's face, head tilted, listening hard, eyes looking up and to the side, dust on his cap.", "push")
S("S020", "L11", "deep", [], "sealed", LIT, "A big round ventilation grille high in the curved tiled vault, the fan blades visible behind the bars, slowing to a stop, dust settling on them.", "push", ["dust"])
S("S021", "L12", "", ["hero"], "sealed", LIT, "High wide angle over the dusty platform: hundreds of commuters standing perfectly still, all looking up at the silent vent; the hero small in the crowd, his orange cap visible.", "pull")
# 09:40 COUNT
S("S022", "L13", "", [], "sealed", LIT, "A man in a cardigan walking along the crowded platform counting people, pencil marks on the back of a paper timetable; people sitting on the floor and benches with bags.", "panR")
S("S023", "L13", "both", [], "sealed", LIT, "The round tunnel mouth at the end of the platform completely blocked by a huge pile of fallen rock and twisted rails, dust settling.", "push")
S("S024", "L14", "", ["mara"], "sealed", LIT, "Mara climbing up onto a wooden bench on the platform, the crowd around her turning to look.", "push")
S("S025", "L14", "mara", ["mara"], "sealed", LIT, "Medium close-up of Mara standing on the bench, calm and serious, headlamp off, looking out over the crowd.", "push")
S("S026", "L15", "", ["mara"], "sealed", LIT, "Mara on the bench addressing the crowd with one hand raised, people listening below her.", "pull")
S("S027", "L16", "", ["hero"], "sealed", LIT, "Faces in the crowd relaxing: a man exhaling with relief, a woman smiling at her friend; in the middle the hero frowning, not convinced.", "panR")
S("S028", "L17", "", ["mara"], "sealed", LIT, "Close-up of Mara explaining, very serious, one finger raised.", "push")
S("S029", "L17", "three", [], "sealed", LIT, "The relief fading from the crowd: a woman puts a hand over her mouth, a man looks at the people breathing around him.", "push")
S("S030", "L17", "four#1", ["mara"], "sealed", LIT, "Extreme close-up of Mara's eyes and eyebrows, grave and steady.", "push")
S("S031", "L18", "", [], "sealed", LIT, "High wide view of the packed platform sealed by rock at both ends, everyone breathing the same dusty air.", "pull")
S("S032", "L18", "she", ["mara"], "sealed", LIT, "Close-up of Mara's hand writing columns of pencil scribbles and small sums on the back of a paper timetable (scribbles, no readable words).", "push")
S("S033", "L18", "four", ["mara", "hero"], "sealed", LIT, "Over the hero's shoulder (orange cap in the foreground): Mara looks up from the timetable straight at him, grim.", "push")
S("S034", "L19", "", ["sup"], "sealed", LIT, "The supervisor climbing onto the next bench, puffing out his chest, keys jangling on his belt.", "push")
S("S035", "L20", "", ["sup"], "sealed", LIT, "The supervisor on the bench pointing confidently toward a side passage, big grin, the crowd looking where he points.", "pushR")
S("S036", "L21", "", [], "sealed", LIT, "The crowd cheering, arms raised, faces hopeful, dust in the light.", "hold")
S("S037", "L21", "mara", ["mara"], "sealed", LIT, "Close-up of Mara: her face gone pale, staring at the supervisor, not cheering.", "push")
# 11:05 GENERATOR
S("S038", "L22", "", ["sup"], "passage", LIT, "The supervisor yanking the starter cord of the yellow diesel generator in the narrow passage, a puff of grey smoke, people watching from the passage entrance.", "push")
S("S039", "L22", "generator", [], "passage", LIT, "Close-up of the generator's exhaust pipe belching grey-blue smoke into the passage.", "push", ["shake"])
S("S040", "L23", "", [], "sealed", LIT, "", "hold", ref="S020", use="S020")
S("S041", "L23", "their", [], "diagram", "Lighting: harsh torchlight in darkness.", "A thick bundle of power cables torn apart and crushed under fallen rock at the top of a vertical service shaft.", "tiltDown")
S("S042", "L24", "", ["sup"], "passage", LIT, "The supervisor standing with arms crossed next to the running generator, stubborn face, grey smoke drifting past him toward the platform.", "push")
S("S043", "L25", "", [], "diagram", LIT, "Side-view diagram of the sealed tunnel: the generator at one end, blue arrows of clean air going into it, grey arrows of exhaust fumes drifting along the ceiling and sinking over a crowd of tiny people.", "panR")
S("S044", "L25", "breathes", [], "sealed", LIT, "The crowded platform looking almost normal, but a faint transparent grey haze drifts at head height between the people.", "push")
S("S045", "L26", "", [], "sealed", LIT, "People near the passage entrance holding their heads, rubbing their temples, squinting in pain.", "push")
S("S046", "L26", "a", [], "sealed", LIT, "A man in a brown coat sliding slowly down the tiled wall to sit on the floor, eyes half closed; people next to him starting to notice.", "push")
S("S047", "L26", "doesnt", [], "sealed", LIT, "Close-up: the man unconscious against the wall, his hand limp on the floor beside his dropped bag; a woman kneeling to check his breathing.", "push")
S("S048", "L27", "", ["hero", "mara"], "passage", LIT, "The hero and Mara pushing through thick grey fumes in the passage, covering their mouths with their sleeves, Mara's headlamp beam cutting the haze.", "push", ["dust"])
S("S049", "L27", "rip", ["hero"], "passage", LIT, "Close-up of the hero's hands yanking a black rubber fuel hose off the generator, a few drops of fuel flying.", "hold", ["shake"])
S("S050", "L28", "", ["hero", "mara"], "passage", LIT, "The generator dead, the smoke thinning, the hero breathing hard holding the loose hose, Mara beside him.", "pull")
S("S051", "L29", "", ["sup", "hero"], "passage", LIT, "Close-up over the hero's shoulder: the supervisor glaring at him, jaw clenched, eyes narrow.", "push")
S("S052", "L30", "", ["sup"], "staff", LIT, "The supervisor and two helpers carrying armfuls of water bottles from the emptied vending machines toward the staff-room door.", "panR")
S("S053", "L30", "behind", [], "staff", LIT, "The grey staff-room door closing, a hand turning a key in the lock, the last glimpse of stacked water bottles inside.", "push")
S("S054", "L31", "", ["hero"], "sealed", DARK("a few weak light strips about to fail"), "The platform at night: people lying on the floor and benches, the light strips dim; the hero sitting awake against the wall checking his watch.", "push", ["flicker"])
S("S055", "L31", "all", [], "", "", "", "hold", use="BLACK")
# DAY 1 · DARK
S("S056", "L32", "", [], "sealed", PHONES, "Total darkness over the platform; dozens of phone screens glowing like stars across the crowd, faces lit blue-white from below.", "pull", ["glowBlue"])
S("S057", "L32", "battery", [], "sealed", PHONES, "Close-up of a phone screen showing only a big battery icon almost empty, glowing red, in the dark.", "push", ["glowRed"])
S("S058", "L33", "", ["hero"], "sealed", WATCH, "The hero's thumb pressing the side button; his phone screen fading to black, his face barely visible.", "push")
S("S059", "L33", "keep", ["hero"], "sealed", WATCH, "Close-up of the black watch on the hero's LEFT wrist, its teal face glowing softly and lighting his fingers in total darkness.", "push", ["glowTeal"])
S("S060", "L34", "", [], "flashback", "Lighting: one camp lamp in a deep cave.", "A 1960s scientist in a woollen jumper living alone in a deep cave camp: a small tent, a camp bed, a lamp, notebooks, no clock anywhere.", "push")
S("S061", "L34", "when", [], "flashback", "Lighting: helmet lamps in a cave.", "Rescuers with helmet lamps arriving at the cave camp; the bearded scientist looking surprised, holding up four fingers.", "push")
S("S062", "L34", "without", ["hero"], "sealed", WATCH, "The dark platform, a sleeping crowd, the hero's watch glowing as the only small light.", "pull", ["glowTeal"])
S("S063", "L35", "", ["hero"], "sealed", WATCH, "The hero looking at his glowing watch while a tired man next to him asks him something, confused.", "push", ["glowTeal"])
S("S064", "L36", "", ["teo"], "sealed", DARK("one phone screen on the floor nearby"), "Teo sitting alone against the tiled wall hugging his knees, green backpack on, in the dark.", "push")
S("S065", "L36", "his", ["teo"], "flashback", "Lighting: bright warm morning.", "Teo's mum and dad on the up escalator, waving down to him and smiling, the morning before the collapse.", "push")
S("S066", "L36", "they", ["teo"], "sealed", DARK("one phone screen"), "Close-up of Teo's face, wet eyes, staring toward the blocked escalator in the dark.", "push")
S("S067", "L37", "", ["hero", "teo"], "staff", WATCH, "The hero kneeling beside Teo, empty hands open, looking at the locked staff-room door in the dark.", "push", ["glowTeal"])
S("S068", "L38", "", ["mara"], "toilets", HEAD, "Mara pushing open the staff toilet door, her headlamp beam the only light, white tiles and toilets with ceramic tanks.", "push")
S("S069", "L38", "lifts", ["mara"], "toilets", HEAD, "Close-up of Mara's hands lifting the heavy ceramic lid off a toilet's water tank, clear water inside glinting in the headlamp beam.", "push")
S("S070", "L38", "if", [], "toilets", HEAD, "A plastic cup dipping into the clear water inside the toilet tank (not the bowl).", "push")
S("S071", "L38", "six", ["hero", "mara", "teo"], "toilets", HEAD, "Teo drinking from the plastic cup with both hands, the hero and Mara watching with small tired smiles.", "pull")
S("S072", "L39", "", ["hero", "teo"], "sealed", WATCH, "In the dark, Teo's small hand gripping the hero's navy sleeve next to the glowing watch.", "push", ["glowTeal"])
S("S073", "L39", "i", ["teo"], "sealed", WATCH, "Close-up of Teo whispering, eyes wide, lit by the teal watch glow.", "push", ["glowTeal"])
S("S074", "L40", "", [], "sealed", DARK("faint teal watch light from the side"), "", "push", ref="S023")
S("S075", "L40", "is#1", [], "sealed", DARK("almost nothing"), "Close-up of the rocks blocking the tunnel: a thin black gap between two boulders, pure blackness beyond.", "push")
# 23:50 THE TUNNEL
S("S076", "L41", "", ["hero", "teo"], "tunnelend", WATCH, "From behind: the hero and Teo walking hand in hand down the dark platform toward the rock pile, Teo holding a phone as a torch.", "push")
S("S077", "L42", "", [], "tunnelend", DARK("a phone torch"), "Close-up over the platform edge: dark water lapping over the rails below, the phone light reflecting on the ripples.", "push")
S("S078", "L43", "", [], "diagram", "Lighting: clear diagram lighting.", "Cross-section diagram: a metro tunnel deep below a blue groundwater layer, pumps lifting water up long pipes to the street above.", "tiltUp")
S("S079", "L43", "nobody", [], "diagram", DARK("a torch beam"), "A dead pump in a dark concrete pump pit, still water rising around it.", "push")
S("S080", "L44", "", ["hero", "teo"], "tunnelend", WATCH, "Wide dark shot: black water filling the track bed, the rails just under the surface, the hero and Teo standing at the platform edge.", "pull")
S("S081", "L45", "", ["hero"], "tunnelend", DARK("a phone torch on the platform"), "The hero crouching at the platform edge, reaching down to touch the dark water with his fingertips; a faint wisp of steam rising from it.", "push")
S("S082", "L45", "warm", ["hero"], "tunnelend", DARK("a phone torch"), "Close-up of the hero's face, startled, pulling his hand back, faint steam between his fingers.", "push")
S("S083", "L46", "", [], "tunnelend", DARK("a phone torch"), "Close-up of the dark water surface turning in a slow swirl, a thin wisp of steam rising.", "push")
S("S084", "L46", "and", [], "tunnelend", DARK("a phone torch"), "Along the rock pile: a broken pipe end poking out between the boulders, warm water trickling from it into the tunnel.", "push")
# DAY 2 · HEAVY AIR
S("S085", "L47", "", [], "sealed", DARK("a few phone screens"), "The dark platform: people slumped against the walls, panting, sweating, lit by a few phones.", "push")
S("S086", "L47", "everyone", [], "sealed", DARK("a phone screen"), "Close-up of a woman pressing her fingers to her temples, eyes shut in pain.", "push")
S("S087", "L48", "", [], "sealed", DARK("a few phone screens"), "High angle: dozens of people sleeping flat on the platform floor in the dark.", "pull")
S("S088", "L49", "", [], "diagram", "Lighting: clear diagram lighting.", "Side-view diagram of the platform: a heavy transparent grey layer of carbon dioxide pooling along the floor over people lying down, clearer air higher up near people sitting on benches.", "tiltDown")
S("S089", "L50", "", ["hero", "teo"], "sealed", WATCH, "The hero lifting Teo up onto a wooden bench in the dark.", "push", ["glowTeal"])
S("S090", "L50", "a#1", ["hero", "teo"], "sealed", WATCH, "The hero sitting very still on the bench, eyes half closed, breathing slowly, Teo asleep against his side.", "push", ["glowTeal"])
S("S091", "L51", "", ["mara"], "control", HEAD, "Mara with her headlamp in a dark corridor in front of a grey door with a red stripe.", "push")
S("S092", "L51", "she", ["mara", "hero"], "control", HEAD, "Mara forcing the door open with a crowbar, the hero holding a phone light for her.", "hold", ["shake"])
S("S093", "L52", "", [], "control", HEAD, "The headlamp beam on an open wide, shallow drawer of a grey plan chest: completely empty, only clean outlines in the dust where papers used to lie.", "push")
S("S094", "L53", "", ["mara", "hero"], "control", HEAD, "Mara and the hero looking at each other in the headlamp light, suspicious.", "push")
S("S095", "L53", "somebody#1", ["sup"], "staff", DARK("one small battery lamp behind wired glass"), "Through the small wired-glass window of the staff-room door: the supervisor bent over a table of unfolded papers by a little battery lamp.", "push")
# 21:00 THE DRAFT
S("S096", "L54", "", ["hero"], "sealed", WATCH, "The hero sitting in the dark turning his lighter over in his fingers, thinking.", "push")
S("S097", "L54", "even", [], "diagram", "Lighting: clear diagram lighting.", "Diagram: a candle flame bending in a gentle draught, small arrows showing the air moving toward an opening.", "push")
S("S098", "L55", "", ["hero"], "sealed", FLAME, "Close-up: the hero flicking his lighter, his face lit warm by the new flame.", "push", ["glowWarm"])
S("S099", "L55", "the", ["hero"], "sealed", FLAME, "The lighter flame standing perfectly straight up in still air.", "hold", ["glowWarm"])
S("S100", "L56", "", ["hero"], "sealed", FLAME, "Wide: the hero walking slowly along the dark platform holding the lighter out, sleeping people around his feet.", "panR", ["glowWarm"])
S("S101", "L57", "", ["hero"], "poster", FLAME, "", "push", ["glowWarm"], use="S001")  # callback to the cold open's first frame (same flame, same wall)
S("S102", "L57", "toward", ["hero"], "poster", FLAME, "", "push", ["glowWarm"], use="S002")
S("S103", "L58", "", ["hero"], "poster", FLAME, "The hero peeling back the faded poster, revealing a rectangle of newer tiles in the shape of a doorway.", "push", ["glowWarm"])
S("S104", "L58", "theres", [], "poster", FLAME, "", "push", ["glowWarm"], use="S003")
S("S105", "L59", "", ["hero"], "poster", FLAME, "The lighter light sweeping across the dusty tiles of the bricked-up doorway.", "panR", ["glowWarm"])
S("S106", "L59", "five", ["hero"], "poster", FLAME, "", "push", ["glowWarm"], use="S004")
S("S107", "L59", "somebody", [], "poster", FLAME, "Close-up at the foot of the bricked-up doorway: a torn scrap of YELLOW high-visibility fabric with a silver stripe caught on a loose brick.", "push", ["glowWarm"])
# DAY 3 · TAP
S("S108", "L60", "", ["hero", "mara", "teo"], "sealed", WATCH, "Close-up of the hero's glowing watch, with Mara's and Teo's tired faces behind it in its teal light.", "push", ["glowTeal"])
S("S109", "L61", "", [], "tunnelend", DARK("a phone torch"), "Dark water knee-deep over the track bed, rubbish floating, the platform edge just above the surface.", "push")
S("S110", "L61", "the#3", [], "sealed", DARK("a few phone screens"), "People on benches gasping for air in the dark, a child coughing into her sleeve.", "push")
S("S111", "L62", "", ["hero", "mara", "teo"], "poster", HEAD, "The hero and Mara pulling loose bricks out of the bricked-up doorway, Teo holding a phone light, dust falling.", "push", ["dust"])
S("S112", "L62", "behind", [], "hidden", HEAD, "The hidden passage revealed: an old brick passage, an iron ladder climbing up into blackness, a rusty pipe running down the wall into a hole in the floor.", "tiltUp")
S("S113", "L63", "", [], "diagram", "Lighting: clear diagram lighting.", "Diagram: a trapped person tapping a metal pipe with a stone, sound-wave rings travelling along the pipe to rescuers far away who listen with a hand to their ear.", "panR")
S("S114", "L64", "", ["hero"], "hidden", HEAD, "Close-up of the hero's hand tapping the rusty pipe with a small stone, his watch glowing teal on that wrist.", "hold", ["shake", "glowTeal"])
S("S115", "L64", "wait", ["hero", "mara", "teo"], "hidden", HEAD, "The hero, Mara and Teo frozen in the passage, holding their breath, listening, the headlamp beam on the pipe.", "push")
S("S116", "L65", "", [], "hidden", HEAD, "Extreme close-up of the rusty pipe: tiny flakes of rust jumping off with each vibration.", "push", ["shake"])
S("S117", "L66", "", ["mara"], "hidden", HEAD, "Close-up of Mara's face in the reflected light of her own headlamp: pure terror.", "push")
S("S118", "L66", "the#1", [], "hidden", HEAD, "The iron ladder climbing up into blackness: silent and empty.", "tiltUp")
S("S119", "L66", "they", [], "hidden", HEAD, "Looking straight DOWN into the hole in the floor where the rusty pipe disappears deeper underground into pure blackness.", "push")

# ---------------- sound bed cues (A(line, cue) = time just before that word) ----------------
def AMB(A, dur):
    return {"pad": 0.8, "hum_until": A("L11", "stops"),
            "rumbles": [[0.1, 2.0, 0.35], [A("L04", "shakes"), 2.6, 1.0], [A("L08", ""), 2.4, 0.7], [A("L09", ""), 3.2, 1.0], [A("L09", "dust"), 2.4, 0.6]],
            "alerts": [[A("L04", "every"), 3.2]],
            "engine": [[A("L22", "generator"), A("L27", "rip") + 0.15]],
            "water": [[A("L42", "its"), A("L46", "somewhere") + 2.5], [A("L61", ""), dur]],
            "taps": [[A("L64", "tap") + k * 0.45, 1.0, 0.0] for k in range(3)] + [[A("L65", "") + 0.5 + k * 0.45, 0.9, 0.9] for k in range(3)]}

