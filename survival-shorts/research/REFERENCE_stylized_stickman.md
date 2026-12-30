# Reference analysis: "How to Create Stickman Animation with AI 100% FREE" (Jacksons AI)
Source: youtube.com/watch?v=nv8Hv6BFAWM · 19:04 tutorial · 1920x1080 @ 30 fps. The finished example video plays at
1:00–2:13 (60 s, 16:9). Analysed 2026-11-27 for study only: transcript, chapters, 150 frames at 2 fps, cut detection.

## 1. How it is made (the actual pipeline)
| Step | Tool | Detail |
|---|---|---|
| Ideas, script, prompts | ChatGPT with a "master prompt" (rule book) + "model PDF" (style examples) | 10 ideas → pick → format (16:9, 60 s, 8 s clips = 7×8 s + 1×4 s) → script → approve |
| Character sheets | Google Flow, Nano Banana 2.1 image model, 16:9, 4 variations | Sheet 1: front / side / face. Sheet 2: back view + working pose, made with sheet 1 as reference |
| Visual flow | User dictates the scene ideas (or ChatGPT designs them) | A **multi-shot flow**: every 8 s clip is split into 2–3 shots (wide → close-up …) |
| Video clips | Google Flow, video → "Ingredients" with both sheets as references, model "Omni Flash", 720p, 8 s, 1 variation | Number each clip immediately; regenerate clips with distortions (2 variations) |
| Thumbnails | Flow image mode, character as reference | Big text plus the character |
| Voice | ElevenLabs v4, generated **clip by clip** to control emotion and pacing | |
| Edit | CapCut | Line voice up with the clips (trim, speed up a little); clip SFX lowered; music under the voice, fade in 1.5 s / out ~2.9 s; export 4K, higher bitrate |

**It is not 3D and not hand-animated: it is AI image-to-video (Google Flow) in a 2D illustration style.**

## 2. Character ("stylized stickman", a hybrid of stick figure and real person)
- **Head:** a big, smooth, matte **dark charcoal circle** (~#3b3e44), no hair, no ears, no nose.
- **Face:**
  - Two dark oval eyes, each with a tiny white catchlight dot.
  - Thin, very expressive eyebrows.
  - A small simple mouth line or open shape.
  - No outline gap: the face is drawn on the head.
- **Body:** real human proportions hidden under clothes, not noodle limbs. The head is about 1/5 of the height; there is a slim neck.
- **Outfit, always identical:**
  - Teal hoodie (~#3fa595) with drawstrings and a small gold zipper pull or pendant at the collar; ribbed cuffs and hem.
  - Black track pants with a white side stripe.
  - Yellow-orange sneakers.
  - Dark charcoal **gloved hands with four fingers**.
- **Linework:** confident black ink outlines with variable stroke weight. Flat colour with one soft cel-shadow tone, and a slight paper grain.
- **Consistency:** two reference sheets (front, side, face, back, working pose) go into every clip, so the character never drifts.

## 3. Art style and backgrounds
- "Neo-urban flat-colour editorial illustration", like a premium modern graphic novel.
- **Muted palette:** teal, slate blue, warm amber, off-white, dusty violet, wood browns.
- **Detailed lived-in sets:** a student desk with papers, a dark bedroom at night, a library, a home office, a cubicle, an open kitchen and living room, a park with a bench, a sunset office.
- **Lighting carries the mood:**
  - The night room is deep blue with a warm desk-lamp pool.
  - Day scenes are soft and diffuse, with window light throwing diagonal shadow shafts.
  - The sunset scene is warm amber against blue shadow.
- Soft ambient occlusion and a **drop shadow under the character** that grounds them. A light vignette, and a subtle grain or old-film tint in some shots.
- **Diegetic text instead of captions:** signs on the desk ("EMAILS 15 MIN", "ASSIGNMENT 20 MIN"), planner labels ("BLUE / YELLOW / GREEN"), screen titles ("ASSIGNMENT").
- **2D motion-graphic overlays** in the scene: speech bubbles, envelopes and documents circling the head with arrows, notification pop-ups beside the phone, "ring" lines from a timer.

## 4. Movement (what makes it feel alive)
- **Small, real-time, purposeful actions, not cartoon exaggeration:**
  - typing, glancing at the phone and back
  - picking up and putting down the phone, scrolling with a thumb
  - writing in a notebook, sticking coloured labels on a planner
  - reaching for papers, holding up a checklist
  - closing a laptop, leaning back and stretching
  - walking across the room in side view with a natural gait and arm swing
  - sitting down on a bench, resting the hands on the knees
- **Emotion through the face:** brows plus eye shape change (frown → irritation → tired → relief → small smile), blinks and head tilts, all timed to the narration.
- **The world reacts:** the phone glows and buzzes, notification icons fly in, the timer rings, light changes.
- **Physically plausible:** hands touch what they use and objects stay put. Feet stay planted, and people sit on chairs and benches rather than through them. This is shot-by-shot AI output, so the creator regenerates any clip with "distortions".

## 5. Camera and editing
- **Mostly locked-off (tripod) shots** with an occasional very slow push-in. No handheld shake.
- **Shot grammar, repeated:**
  1. Wide establishing shot: the character small in a detailed room, eye level, three-quarter angle.
  2. Medium shot: waist up at the desk.
  3. Over-the-shoulder insert on the hands and screen or phone.
  4. Top-down insert of the hands on the planner.
  5. Face close-up for the emotional beat.
- **Cut rhythm (measured on 1:00–2:13):** 23 shots in 73 s. Mean shot length **3.2 s**, median 3.0 s, range 0.5–5.3 s.
- Each 8 s generated clip holds 2–3 shots (the "multi-shot flow"). Cuts land on actions or on a new sentence.
- **Continuity:**
  - The same location carries across consecutive shots.
  - The location changes when the topic changes (bedroom → library → home office → kitchen → park → office).
  - Screen direction is kept.

## 6. Script structure (60 s explainer, ~150 words)
1. **Hook (a myth stated as fact):** "Multitasking isn't making you faster."
2. **Concrete everyday scene:** messages + email + assignment = "three distractions instead of productivity".
3. **Mechanism:** "Every time you jump… you have to remember where you stopped."
4. **The trap line:** "And that's the trap. You're doing four things, but finishing none."
5. **Twist image:** "Your desk looks incredibly busy. Your to-do list hasn't moved an inch."
6. **"Here's the fix."** Specific steps with numbers: 15 min emails, a 20 min timer, the phone out of reach.
7. **Objection plus answer:** "But what if something urgent appears? Fine. Check at the next planned break."
8. **Callback close:** "Stop switching tasks. Start finishing them. That's how you work faster."

Voice: a natural human ElevenLabs narrator, calm and slightly wry; music low underneath.

## 7. What this means for "The World Below"
To get **exactly** this look and movement, use the same kind of pipeline: AI image to video (Google Flow) with locked character sheets, multi-shot prompts per 8 s clip, a voice per clip, then an edit. Our side would provide:
- the script (done: SCRIPT_7min.md)
- the master style anchor and the character sheet prompts (hero: white face with hair, orange cap, watch)
- a multi-shot prompt for every clip, with our physical and continuity rules written in
- clip-by-clip QA, voice, music and SFX, and the final assembly in Remotion

A 7 min episode is about 53 clips of 8 s.
