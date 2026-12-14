# HURRICANE PARTY — The First 10 Seconds

## Five radically different playable openings

**Assignment:** Design five distinct playable openings for *Hurricane Party*, King Made's Xbox / PC game, each judged on what a player sees, does, and feels in the first 10 seconds — not on menus, cinematics, or reskins.

**Sources read in full before writing a word of design:**

- `Design/HURRICANE-PARTY-Canon.md` (draft 02) — Palmetto Key, the rider, the cast, the storm clock, Recovery Partners, Frankie Vale AM 880
- `Design/Plan.md` (approval plan 01) — architecture, the M1 "Ten seconds" milestone, proposed bindings, the five frozen test scenes, the three doubts
- `Factory/FACTORY.md` — Factory Zero, evidence and review gates
- `README.md`, `AGENTS.md`, `DECISIONS.md` (D001–D004), `progress.md`, `Design/Reuse-Map.md`, `Design/Tools.md`, `Review/builder/M0.md`, `Art/ASSET_LEDGER.md`

Repo: `kingmadellc/hurricaneparty` (note: no hyphen, all lowercase — `Hurricane-Party` and `HurricaneParty` as slugs do not resolve). Read at commit `0e760fe`. There is **no playable build yet** — the repo contains a headless engineering fixture and an unverified UE 5.8 project shell (README, M0 report). Every opening below is therefore a design for the M1 greybox, not a review of shipped play.

---

## 1. What the game actually is (the canon these openings must serve)

Strip the engineering plan away and the canon describes a very specific, very sellable game:

- **You are a local who stayed.** Everyone else evacuated Palmetto Key, a strip of Florida's Space Coast where you can watch a rocket launch from the parking lot of a business that sells live shrimp, does divorces, and makes a pretty good Cuban sandwich. You brought a homemade surf-wake hybrid board, a tow hook, and a running argument with bus driver June Henderson about whether a person on a board counts as a motor vehicle.
- **The verb set is riding, not fighting.** Plan M3 is explicit: "No combat." You carve flooded streets on a board, hook salvage (light, heavy, or fragile), tow it on a sled, chain tricks to multiply what you bank, and bail — scattering the haul and breaking the multiplier — when you get greedy.
- **The storm is the level, and it runs both ways.** A 15-minute clock: outer bands (0–3 min, sets wash over the road), surge (3–9, the sea pours inland and streets become canals), the eye (9–11, dead calm, high water, sun on the cloud wall), and the back wall (11–15, currents reverse and fire you back at the pier while routes close one by one). At minute 15 the books close on whatever is still out there.
- **The finish is a party, not a flag.** Your last hundred feet are uphill through the high school parking lot to the open gym doors, a crowd, and somebody working the basketball buzzer. You bank at the shelter ramp or catch a scheduled helicopter basket.
- **The cargo is the cast.** Eight locals, each wanting one ridiculous thing back: Jo Bell's foam blanks, Paz Vega's absurdly heavy tool chest, Walt Reed's cash box (keep it level), Nia Brooks' revolving pie sign (currently revolving three blocks away), Kit Lane's fragile double-neck guitar (bought with marching band money), June Henderson's lift to the gym, Len Henderson's one decent picture of Biscuit the dog (bow tie held dry for an hour), Sol Das' spare aerial. Weight and fragility are physics: every extra pound changes the turn.
- **The rival is a business.** Recovery Partners — one immaculate gold-vinyl airboat, regional sales champion Kip at the wheel. Kip races you to the nearest high-value find, throws the biggest rideable wake in town, studies tape, and if he wins he delivers *your* guitar to the gym, poses for the paper, and hands Kit a brochure offering to rent it back to him.
- **The narrator is a radio station.** Frankie Vale, AM 880, calls the storm like a small-town sportscaster who just discovered a national audience. Frankie waits for the landing before speaking, remembers the exact words of your **Call Your Shot** (name a haul and a finish time before the eye, stake part of your style bonus), and goes quiet during flow.
- **The signature set piece is a camera, not an explosion.** The Pink Flamingo Motor Lodge's drive-through wedding chapel: an arch, a flooded aisle, an automatic souvenir camera that fires for *anything* crossing the aisle, a half-submerged convertible aimed at the honeymoon-suite balcony, and an airboat that can run you up the stairs. The canon's own creative test: "What's the wildest thing a player might try here? Give them a way to do it. Then watch what they try instead."
- **Tone and rating are locked.** E10+, "let the whole couch in on the joke," mostly clean language, physical comedy that "can cost a man his pants, his sponsorship and the naming rights to a traffic circle in the same afternoon." Danger is shown through speed, scale, and a shrinking chance to cash in — never injury. A spectacular wipeout ends with "a sputtering rider, a floating yard sale and a chance to steal it all back."

**Proposed bindings (Plan M1), which every opening below teaches from, unchanged:** left stick carve · RT pump · LT bite/grind · A release pop · right stick rotation · X grab · B release tow · Y context hook/bank · D-pad radio/shot. Full remapping, toggle holds, one-stick contextual tricks, and glyphs from the active mapping are already promised in the plan — no opening below may depend on a simultaneous hold that breaks the Adaptive-controller journey.

---

## 2. Verdict on the repo's current opening: it is the weakest thing in the plan

The plan's entire specification of the player's first moments, M1, in full:

> "Spawn moving toward a diagonal wake with the gym visible."

That is a competent *test scene*. It is a bad *opening*, and the difference matters because M1 is also the plan's fun gate — "Owner must explicitly call it fun before M2" — and its first doubt is whether four of five first-time riders can carve and pop within ten seconds with no tutorial text. Judged as an opening, the current spec fails on its own canon:

1. **It contains none of the game's identity.** No Frankie. No Kip. No cargo, no sled, no dog, no chapel, no flamingo, no rocket. A diagonal wake and a distant gym could be the first ten seconds of any surf game ever made — including King Made's own *Highline* / satellite-surf lineage in the reuse map. If a streamer clipped these ten seconds, nothing in the clip would say *Hurricane Party*.
2. **It teaches the least ownable verb first.** Carving is table stakes. The verbs that belong to this game alone are hooking weight, riding a rival's wake on purpose, and choosing the ridiculous line over the fast line. The current spawn teaches none of them.
3. **It wastes the canon's best first-ten-seconds asset.** The canon opens *in prose* with a player jumping the honeymoon-suite balcony because an airboat ran them up the stairs, then doing it again to get a dog into a wedding photo. The plan then spawns the player on flat water facing a wake. The fiction already wrote a better opening than the milestone did.
4. **It front-loads the plan's biggest known risk.** Doubt 1 is that guidance may steal credit or confuse cause ("ask what caused each miss"). A featureless diagonal-wake spawn gives a first-timer nothing to aim *at* except an abstraction, so every miss is the controls' fault. Give them a guitar, a dog, or a thief in a gold airboat and the same physics becomes legible: they know exactly what they were trying to do.
5. **It has no decision.** Canon's core design rule is "give the player a terrible idea" — put the fast line and the ridiculous line close enough together that a player changes their mind mid-turn. The current spawn offers one line and no idea, terrible or otherwise.

**What to keep from it:** the bones are right and all five openings below preserve them — spawn *already moving* (no run-up, no standing start), gym visible as the north star, one wake in reach, no tutorial text. That discipline is good. It just needs a reason, a rival, and a photograph.

**The bar each opening below had to clear:** (a) a named canon character, cargo, or landmark is in frame and in play by second 3; (b) exactly one new verb is taught, by a situation, not a prompt; (c) the player makes one real decision — fast line vs. ridiculous line, chase vs. bank, hold vs. drop — before second 10; (d) the ten seconds produce a clip, a photo, or a Frankie line that could not have come from another game; (e) it is greyboxable inside M1's existing five test scenes (TS_FlatWater, TS_Current, TS_SurfBreak, TS_GrindRail, TS_BigAir) with no new core system.

---

## Opening 1 — THE WEDDING PHOTO

*"You start this game already in somebody else's wedding album."*

**Pitch:** You spawn mid-ride, mid-aisle, in the Pink Flamingo's flooded drive-through wedding chapel, holding Kit Lane's double-neck guitar over your head — and the souvenir camera is already winding up.

**Why this one exists:** This is the canon's own first experiment ("the first experiment I'd put in front of players"), promoted from a mid-game set piece to the opening. If the chapel camera is the game's signature, the player should meet it before they meet a menu of modes.

### The first 10 seconds

| Sec | Sees | Does | Feels |
|---|---|---|---|
| 0–1 | Black for four frames, then a camera flash *is* the fade-in. You are already moving at riding speed down a flooded aisle under a wedding arch. Confetti in the rain. A double-neck guitar is in both your hands. | Nothing yet — hands on sticks, moving. The game trusts momentum. | "Wait, I'm already *in* it?" |
| 1–2 | Ahead, the aisle forks exactly as canon describes: the arch frames the clean way through; to the left, a half-submerged convertible points up at the honeymoon-suite balcony. A fat red souvenir-camera light blinks on the arch. Frankie, mid-sentence, as if you've been listening all along: *"…and our rider is coming down the aisle, which is a first for this chapel, and I've done eleven weddings here—"* | Left stick is already live. Small corrections visibly move the board. Carving teaches itself because the aisle walls punish nothing yet — they splash. | Competent. In on the joke. |
| 2–4 | The camera light goes solid. A rising mechanical whine (the canon's "camera wind itself back up," weaponised as a countdown you can *hear*). The guitar starts to slip sideways in your grip on every hard carve — fragile cargo physics, visible in the hands, not a HUD bar. | Instinctively taps **X (grab)** to steady the guitar — because it is visibly sliding, not because a prompt said so. A held grab locks it; a loose grip lets it swing and pre-load the board's turn. | Protective. This stupid guitar suddenly matters. |
| 4–6 | **The decision, unlabelled.** The clean line under the arch is lit and obvious. The convertible line is lit by the motel's pink neon, bouncing spray. Both cross the camera's frame. Kip's gold airboat wake rolls across the aisle mouth at the far end, on a timer you can read. | Picks a line — and, per canon's design rule, can change their mind halfway through the turn. Most first-timers will start for the arch and twitch toward the car. That twitch *is* the game. | The terrible idea arrives on schedule. |
| 6–8 | Whichever line: you cross the aisle. **FLASH.** The photo is taken no matter what — clean portrait, airborne sled, or a beautiful shot of the guitar finishing without you. Time does *not* stop. | If they took the convertible: **A (release pop)** off the hood is the only verb that makes the balcony, and the hood's angle teaches the timing — pop late, clip the rail; pop on the rise, fly. | One held breath. |
| 8–10 | The photo slides into the corner of the screen *while you are still riding* — not a results screen, a Polaroid pinned over live play, stamped with whatever actually happened. Frankie reacts to the photo, not the plan: on a clean run, *"…a lovely portrait. The guitar has never looked happier."* On a bail, the canon line: *"I've seen both pictures. You look happier in the first one."* Ahead: the aisle dumps you into the flooded beach road, the gym on its ridge at the end of it, buzzer audible, faint. | Keeps riding. There is no seam, no "level complete," no place to stop. | "I need a better photo." |

### The hook

**Second 6: the flash.** Not a cutscene flash — a photograph the game takes *of you*, mid-whatever-you-just-did, whose composition is fixed and whose content is pure physics. The exact "what IS this game" moment is the half-second after it, when the player realises the photo is permanent, it's terrible, and the camera can be re-triggered. Canon predicts this behaviour in its creative test — watch whether someone who made the easy exit turns around for another shot. This opening is engineered so that turning around is the first voluntary act of the game.

### Verb taught without a prompt

**X grab (fragile cargo handling), then A release pop.** The grab is taught by a visibly slipping guitar — a prop problem, not a UI problem. The pop is taught by geometry: a convertible hood only converts to a balcony if you leave it at the right moment. No text appears in the first 10 seconds. (M1's frozen TS_BigAir cases govern the assist envelope — Chill/Zen recovery aid below 104°, no aid at 104°, held grabs fail — so a first-timer can *almost* make the balcony and still get a great photo of not making it.)

### Why they are still playing at minute one

Because they own a bad photograph and a grudge against a camera. The aisle exits straight onto the beach road in outer-bands conditions with Jo's foam blank floating light and obvious dead ahead — the first free choice of cargo — and Frankie names the photo they just took when they pass the chapel again. The loop (ride → risk → photo → haul → bank at the gym) has already completed once, in miniature, in ten seconds. Minute one is just the player demanding a rematch from a machine that takes wedding souvenirs.

### Risk / cost

**The most expensive opening on this list to greybox well.** It needs the chapel interior, the arch, the convertible-as-ramp, the balcony, and a fixed-composition photo capture with a readable stamp — the full greybox arch/ramp/fixed-angle test canon proposes, plus the photo system arriving in M1 instead of later. If the photo reads badly (too dark, rider too small, guitar not legible), the whole opening collapses into a confusing corridor. Mitigation: canon already scopes the cheap version — greybox arch, one ramp, one fixed replay angle — and the go/no-go is observable in one session: does the player turn around? **E10+ check: clean.** A drive-through wedding chapel played for slapstick, a guitar as cargo, no officiant, no ceremony mocked, no alcohol, no romance mechanics. The joke is the photograph, never a marriage.

---

## Opening 2 — KIP STEALS THE GUITAR

*"The tutorial is a theft. The wake is the weapon. The thief provides both."*

**Pitch:** You spawn in the trough behind Recovery Partners' gold airboat, close enough to read the vinyl wrap, as Kip lifts Kit's guitar off a flooded porch in front of you — and Frankie's ad read tells you exactly whose fault your best jump is about to be.

**Why this one exists:** Every other opening introduces a system. This one introduces an *enemy who is not an enemy* — canon's best character idea — and makes the game's most original mechanic (deliberately letting the rival get ahead so you can ride his wake) the first thing the player ever does.

### The first 10 seconds

| Sec | Sees | Does | Feels |
|---|---|---|---|
| 0–1 | Water level, at speed, in churn. Gold vinyl fills the top of the frame: the stern of Kip's airboat, RECOVERY PARTNERS lettered across it, slogan underneath — *"If it floats, we'll find the owner eventually."* You are in his wake whether you like it or not. | Left stick live in the trough. The wake's V pushes you toward its edges; staying in the pocket is a felt thing, haptics first (Plan: main motors distinguish "a rounded wake hit"). | Thrown in. Slightly aggrieved. |
| 1–3 | The airboat eases toward a flooded porch on the right. On the porch, above the waterline, unmistakable: a double-neck guitar on a stand, and Kit Lane on the roof above it waving both arms — at Kip, then at you. Kip's deckhand arm (Kip does not slow down; Kip is a professional) swings out and takes the guitar aboard. | Nothing to press. The theft is allowed to happen. This restraint is deliberate: the player must *want* the guitar before they're handed a verb. | "Hey. HEY. That's not yours." |
| 3–4 | Frankie, delighted, over the boat's own PA-quality radio: Kip's paid spot, the canon line, delivered *before* it is true: *"That incredible jump was made possible by Recovery Partners. For once, that's actually true."* The airboat straightens and accelerates down the canal. The wake gets big — the biggest rideable wake in town, per canon. | Chases, because there's nothing else in the world for one second. The canal walls make carving safe; speed is the boat's gift, not the player's problem. | Set up. And they know it. |
| 4–6 | The canal bends. Kip, who "knows the channels, goes around obstacles and has to straighten out after a wake hit," cuts the corner across a submerged strip-mall lot. Two lines open: follow his water (fast, rough, behind him) or cut the lot yourself across shallows dotted with blinking floats — Walt Reed's toll markers — where something light and bright is already floating free: Jo's foam blank, knocked loose by his wash. | **The decision:** stay on Kip (the guitar, the grudge) or peel for the blank (the sure thing, the bankable thing). This is canon's greed dial — heavy/fragile vs. light/safe — presented as a chase, not a menu. | Greed, in both directions at once. |
| 6–8 | If they stayed: the wake crests where the canal crosses the beach road, and the road's set washes *across* it — two waters stack into one obvious, glittering ramp of water with nothing solid in it. If they peeled: the blank is right there, and the tow hook on the board's tail starts visibly swinging toward it as they pass close. | On the wake line, the pop (A) off the stacked crest is pure invitation — the water itself is shaped like an instruction. On the blank line, **Y (context hook)** as they pass: the hook is already reaching; the press just agrees with it. | Either way: "I did that." |
| 8–10 | Wake line: airborne, over the beach road, over a motel sign, with the gym ridge dead ahead and Kip — this is the point — *looking up at you*. He raises one hand. It might be a salute. It is definitely going in his next ad. Blank line: the blank clips onto the sled with a hollow foam *thonk*, the board's turn instantly goes lazier (light cargo, honest physics), and Kip's wake, arriving from the side, offers a free boost toward the gym if you let him pass you. | Lands it or bails — a bail here is canon-perfect: sputtering rider, floating yard sale, and the guitar still on that boat. | The rivalry is personal now. It took nine seconds. |

### The hook

**Second 3: the theft, and Frankie selling you the solution before you've had the problem.** "What IS this game" lands when the player realises the ad read was a *tutorial*: the rival's wake really is the fastest water in town, the game *wants* you to exploit the man who just robbed your neighbour, and Kip — per canon — is the only person on the island who takes your riding seriously enough to study tape. A villain you use, who uses you back, in the first ten seconds.

### Verb taught without a prompt

**Wake-riding (carve in a moving trough — TS_SurfBreak / TS_Current in M1 terms), then Y context hook or A pop, player's choice.** No new input is introduced until second 6 at the earliest, and both candidate verbs are taught by an object already reaching toward the player (the swinging tow hook, the stacked crest). The deeper lesson is systemic, not mechanical: *Kip ahead of you is a resource.* That is the single most valuable thing a first ten seconds can teach in this game, because it inverts every racing instinct the player brought in with them.

### Why they are still playing at minute one

Unfinished business with a name and a gold boat. The guitar is visible, aboard, and moving away on a route the player now partially knows; Kip's AI (nearest high-value find, repaths, yields to a wake hit) guarantees he'll cross their line again within the minute, and canon hands the player the counter-play in advance: let him get ahead on purpose and see if he figures out why. Minute one is a heist the player is planning, not a level they're finishing.

### Risk / cost

**Highest AI-dependency of the five.** The opening is a scripted theft riding on Kip's real systems — pathing around obstacles, straightening after a wake hit, wake generation big enough to ride — and M3 (where tow, rescue, and rival actually live in the plan) is two milestones after M1. A dumb opening-day Kip (snagged on a porch, wake too weak, theft mistimed) makes the game's best idea look broken in its first impression. Mitigation: the first 10 seconds can be a hand-authored Kip spline with the real wake sim underneath, handing off to systemic Kip at second 10 — but that hand-off must be invisible, and it must be disclosed in the M1 evidence as scripted, per the factory's rule against presenting staged play as systemic. **E10+ check: clean.** Kip is a competitor and an opportunist, not a criminal in any legal sense the game states — Recovery Partners' whole joke is that salvage rights here are a petty municipal feud. No combat, no ramming solution is offered or rewarded; you beat him by riding better, and if he wins he returns the guitar and tries to rent it back, which is funnier and safer than any fight.

---

## Opening 3 — BISCUIT ON THE ROOF

*"The first cargo in this game is a dog in a bow tie, and he is heavier than he looks."*

**Pitch:** You spawn nearly stationary, holding a tow rope, at the bottom of a flooded street — while above you, on a stilt-house roof, Len Henderson is holding Biscuit's bow tie dry, June Henderson is shouting directions from a rooftop across the street, and the rescue sled is floating empty between you and both of them.

**Why this one exists:** Four of these five openings sell speed. This one sells *weight* — the game's actual economy. Canon is unambiguous that the haul is the game ("every extra pound changes the turn"), and that the first storm's cargo set includes "two rescue sizes" alongside the foam blank, cash box, and guitar. Nobody has ever clipped a carve. Everybody clips a dog rescue that goes slightly wrong and completely right.

### The first 10 seconds

| Sec | Sees | Does | Feels |
|---|---|---|---|
| 0–1 | The only opening that starts slow — deliberately. Knee-deep surge moving past the camera. You are standing in the street in front of a stilt house, board under one arm, tow rope in hand, rescue sled bumping against your shins. The gym ridge is visible over the rooftops. It looks *far*. Frankie, low and warm: *"Len Henderson has been holding that dog's bow tie dry for one hour. One. Hour."* | Left stick tips you onto the board. The sled's rope goes taut. Standing start breaks the M1 spawn convention on purpose — the contrast is the lesson: this game is about what you pull. | Stillness before a storm. Tenderness, weaponised. |
| 1–3 | On the roof: Len, holding a bow tie over his head like a tiny umbrella for a dog who is sitting in six inches of roof water, thrilled about all of it. The roof's gutter line is a grind rail waiting to happen. Across the street, a second rooftop: June Henderson, in bus-driver uniform, megaphone she does not need: *"Outside line! Take the outside line, there are cameras—"* She is coaching a rescue like it's a bus route. | Carves out into the street current. The empty sled swings wide on every turn — tow physics announcing themselves in the hands (RT rumble cadence follows drag, per the plan's haptic design) before any cargo makes them matter. | Smiling already. This is a neighbourhood, not a level. |
| 3–5 | The street current (outer bands, sets washing over the road) lines you up — if you let it — with the low edge of Len's roof, where a solar panel leans into a perfect, stupid ramp. Len sees your line and starts moving Biscuit toward the edge, one handful of scruff at a time. Biscuit cooperates in the way a launched sandbag cooperates. | **LT (bite)** as the board meets the gutter rail — the rail, the sound, and the LT trigger's own texture change teach "bite" as a physical word. Grinding the gutter, at dog height, toward a dog. | Concentration, through laughter. |
| 5–7 | Gutter's end. Len, with the timing of a man who has rehearsed this in his head for an hour, *places* Biscuit — bow tie first — into the air exactly where the sled is about to be. Time does not slow. The physics are honest. The sled arrives where the player's line put it, or it doesn't. | One carve correction, maybe a pop (A) to lift the sled's nose. **No button is labelled "catch the dog."** The sled is the verb. If Biscuit lands in it: a bow-tie-preserving splash, a *thonk*, and the board instantly, comically, changes its mind about turning — a family-plus-dog load is a real tow class in the M3 test matrix. | Genuine suspense. Over a dog. In a bow tie. |
| 7–10 | June, from her roof, abandons the rescue entirely: *"Oh, forget me, take him to the gym, he needs his picture—"* — and canon clicks into place: Len wants one decent picture of Biscuit, June wants the outside line where the cameras are, and the chapel (with its automatic camera) is *on the way to the gym*. Frankie, quietly, the eye-line style before the eye: *"Folks, the bow tie is dry."* Ahead, the street drops toward the strip, the water speeds up, and the sled — with a passenger who is now standing up in it, surfing it, better than you — pulls like a sail full of opinions. | Rides, heavier, slower to turn, faster in a straight line than feels legal. The first decision arrives immediately: the long safe line to the gym ramp, or the chapel line, where a dog in a bow tie could blow past an airboat in a wedding photograph. | They are not putting this controller down. There is a dog depending on them, and a photo depending on the dog. |

### The hook

**Second 5–7: the catch that is not a quick-time event.** The "what IS this game" moment is the realisation that the rescue was *physics* — that Biscuit's landing was determined by the line the player chose three seconds earlier, that it could have gone into the canal, and that the game would have let it (Biscuit paddles, unharmed and delighted, to the sled — see the rating note below) and carried on. Rescue as riding, not as a cutscene with a button prompt wearing a trench coat.

### Verb taught without a prompt

**LT bite/grind on the gutter rail, in service of tow/sled placement** — the game's least intuitive binding, taught by the one rail in the game a player would *choose* to grind: it leads to the dog. Underneath it, the real lesson is the tow itself: an empty sled's swing, then a loaded sled's drag, learned in the hands within ten seconds, which is exactly Plan doubt 2 ("does a heavier tow kill flow before it creates greed?") asked in its kindest possible form — light sled, then dog, greed later.

### Why they are still playing at minute one

A passenger changes everything. Biscuit on the sled is a living multiplier the player can *see* — June coaching from the sled is a canon behaviour once she's aboard in later runs, and this opening pre-teaches why you'd ever accept that weight. The player now has two intertwined errands (gym for safety, chapel for Len's picture) and a dog standing up in the sled behind them. Minute one is not "next level." It's a delivery they personally care about, in a game where caring about cargo is the entire scoring system.

### Risk / cost

**Tone risk, and it is the serious one on this list: an animal in moving floodwater.** Get one frame wrong — Biscuit submerged, struggling, yelping, or punished — and the clip that travels is not the one you wanted, and the E10+ "comic mischief" framing is gone. The mitigations must be hard rules, written into the card, not vibes: (1) Biscuit is never in distress — he is delighted at all times, an excellent swimmer, and self-rescues to the sled by paddling if the catch is missed, with a shake-off and the bow tie intact; (2) no fail state attaches to him — a missed catch costs time and style, never the dog; (3) his animation set contains no fear or pain states, full stop; (4) Frankie's line on a miss is about the *photo*, never the dog's safety. Cost note: this is also the most animation-expensive opening (Len's hand-off, Biscuit's sled behaviour, June's rooftop coaching) for the least mechanical coverage — it teaches one verb where Opening 1 teaches two. **E10+ check: passes only under the four rules above.** Flag them as gating, not optional.

---

## Opening 4 — THE FLAMINGO GETS LOOSE (AGAIN)

*"The town's entire tourism budget just blew past you at forty miles an hour. Ride it."*

**Pitch:** You spawn on a *dry* parking lot, on foot speed, board barely moving — because the storm hasn't reached you yet. Then a rocket launches, the surge arrives early in a single visible wall of water down the beach road, and the giant inflatable flamingo the town spent its entire tourism budget on comes bouncing over the motel roofs, loose since April, directly at you.

**Why this one exists:** Canon buries its two biggest spectacle assets in background colour — the Space Coast rocket launch ("watch a rocket go up from the parking lot") and the escaped inflatable flamingo ("It got loose in April. They still pay for the billboard."). This opening takes both off the skyline and puts them in the physics. It is also the only opening that starts *before* the water — which means it is the only one that can teach the game's foundational truth: in Palmetto Key, the flood is not the hazard. The flood is the engine.

### The first 10 seconds

| Sec | Sees | Does | Feels |
|---|---|---|---|
| 0–2 | Stillness, and a lie. A sunlit, *dry* beach-road parking lot outside Jo's surf shop. Your board is on asphalt. It scrapes. A countdown is playing, tinny, from the shrimp-and-divorce shop's window TV, and every local in frame is looking *up*, not at the sea. On the horizon across the lagoon: the launch tower. Frankie, almost reverent: *"T-minus ten. The town of Palmetto Key will now observe its two official religions simultaneously—"* | Pushes with left stick. The board rolls, pathetically, on dry ground. RT does nothing yet. The player is being taught a *lack* — no water, no ride — so the arrival has something to fix. | Confusion. A deliberate, two-second "…is this broken?" |
| 2–4 | **Ignition.** The rocket goes up — full spectacle, sound arriving late like real sound does — and in the same breath the outer band arrives *early*: a knee-high wall of white water comes down the beach road carrying the entire contents of the street (litter, a traffic cone, one very calm kayak) and every local stops watching the rocket and starts watching *that*. Jo Bell, from her shop door, pointing at the foam blanks rack as the water reaches it: *"Not the good ones— NOT THE—"* | The water hits the board and the game *changes state* under the player's hands — scrape becomes glide, RT (pump) suddenly answers. **The pump is taught by its own absence and return.** Timed pumps beat coasting (M1 TS_Current's frozen check) and the player discovers it in the first stroke because coasting, here, means the flamingo catches you. | The floor becomes a river. Delight at the sheer cheek of the timing. |
| 4–6 | **The flamingo.** Over the Pink Flamingo Motor Lodge roof it comes — building-sized, inflatable, pink enough to qualify as a lighting change — bouncing once off the motel sign (which now reads PINK LAMIN O), shedding a tether line, and coming down the flooded road behind the surge front like a weather system with a face. It is not chasing you. It is *weather*. It obeys wind and bounce and nothing else, which is worse. | Carves — and here's the design: the flamingo's bulk is *pushing water ahead of itself*. Its bow wave is a moving, rideable, completely unearned speed boost travelling down the main road toward the gym ridge. The fast line is to stay in front of it. The ridiculous line is obvious to anyone who has ever seen a bouncy castle and a ramp in the same thought. | "No. No way. …Yes way?" |
| 6–8 | The road kinks at the bait shop cut. Walt Reed is standing on his own roof with a landing net and a toll sign, utterly prepared for this. The flamingo takes the kink wide, rides up the cut's banked edge — and for about a second and a half, a forty-foot inflatable bird is *airborne and tilted*, presenting its back as a ramp, at exactly the speed the player is already travelling, on exactly the player's line. Nobody designed this, in fiction. In fact, the factory's job is to make it reproducible in greybox: a bouncy, low-friction, high-restitution surface on a scripted-then-simulated path. | **A (pop)** onto it, or swerve and take the bow wave and the safe line. If they go: the surface *gives* — the board sinks, the bird complains audibly (vinyl stress, a slow honk like a squeezed pool toy), and the rebound adds to the pop. This is TS_BigAir with a trampoline for a landing error budget. | The biggest laugh-or-die decision in the game, at second 7 of the game. |
| 8–10 | Whether they rode the bird or its wave: the flamingo comes down in the strip-mall lot, *dams the lot drain with its entire body*, and — canon systems, visible consequence — the lot and canals join up *early* and in the wrong place, flooding a shortcut that is not supposed to exist yet and floating Paz Vega's tool chest (the heavy one, the Hernia's reason for existing) off a loading dock and into play, minutes early, in full view. Frankie, over the rocket's fading rumble: *"—and the flamingo has made landfall. Again. Folks, the billboard is paid through March."* | Keeps riding, faster than any opening on this list, toward a heavy chest they already know they shouldn't try to tow this early. They will try. | Scale. This game is *bigger* than the street it started on. |

### The hook

**Second 4: the state change.** A game that starts with its core verb *switched off*, then floods its own first street on a rocket launch's cue, is making a promise no trailer copy can: everything here is simulated, everything can arrive early, and the town's worst idea (the flamingo) is a physics object. The exact "what IS this game" beat is the bird presenting its back as a ramp — the player understands, in one image, that in this game the set dressing is rideable and the disasters are vehicles.

### Verb taught without a prompt

**RT pump** — the one verb none of the other four openings leads with, and the hardest to teach with a prompt because pumping is rhythm, not a press. Teaching it by *deprivation and return* (dry scrape → water → glide, with a building-sized reason to gain speed *now*) makes the first successful pump strokes self-evidently the player's own doing. This directly serves M1's frozen TS_Current check — "timed pumps beat coasting, held input cannot accumulate impulses" — by giving first-timers a reason to discover timing instead of holding.

### Why they are still playing at minute one

Because the map just changed in front of them and it was *the flamingo's fault*, which teaches the storm-clock fantasy better than any forecast graphic: this island re-floods, re-routes, and re-prices its cargo continuously, and minute one's job is chasing a tool chest that shouldn't be reachable yet through a shortcut that shouldn't exist yet, while a rocket climbs over the lagoon. It is also the most trailer-shaped opening here — if the game's Steam/Xbox page needs one 10-second GIF, this is the cheapest one to capture because the spectacle is systemic, not cutscene: it will happen slightly differently every take.

### Risk / cost

**Scope and determinism risk — the highest technical cost of the five.** A giant soft-body-ish inflatable with readable bounce, a board-interaction surface, and a map-altering dam event is a *feature*, not a set piece, and it collides head-on with the plan's determinism contract (fixed-point authoritative physics, identical tick hashes across replays, CPU-authoritative surface). A bouncy restitution surface is precisely the kind of contact that produces cross-platform divergence and replay mismatches — the plan's risk register already lists tick divergence as a named trigger. Mitigations: make the flamingo's *path* authored and deterministic for the first 10 seconds (kinematic on a fixed curve, simulated in appearance only), make its board interaction a simple analytic spring in the fixed-point layer rather than emergent soft-body contact, and let the fully simulated loose flamingo exist only in Zen until it earns its way into ranked storms. If the factory cannot hold hash-parity on the spring, this opening ships as Opening 4's *wave only* (ride the bow wave, never land on the bird) — still strong, honestly less legendary. **E10+ check: clean, with one flag.** A rocket launch must stay a backdrop celebration, never a failure or a debris event — no falling stages, no launch accidents, no jokes about either. The flamingo endangers nobody; it inconveniences drainage. Keep it that way.

---

## Opening 5 — FIFTEEN MINUTES FROM NOW

*"The game starts at the end of the storm. You're rich, you're heavy, and the town just turned around."*

**Pitch:** You spawn in the eye — dead calm, sun on the cloud wall, water high and glassy — already towing the best haul of your life: Walt's cash box, Kit's guitar, and June Henderson on the sled, one hundred feet from the open gym doors and the crowd. Then the back wall arrives, the flags snap seaward, and the street that carried you here starts firing you back at the pier. Bank it all, or turn around?

**Why this one exists:** Every other opening starts a run at the beginning. This one starts at the *decision the whole game is about* — canon's eye is a designed pause ("give the player time to feel how far they've come and see exactly how much trouble they could still get into") and its back wall is the plan's most distinctive structural idea, important enough to have its own decision-ledger entry (D002: back-wall arrival as the start of progressive closure, because "immediate closure removes the reversal ride"). A new player who has *felt* the reversal in their first ten seconds understands the next 15 minutes before they've played them. This is the *in medias res* opening, and it doubles as the game's own trailer for itself: after the sequence resolves, the run rewinds — "14 minutes earlier" — and the real first storm begins with the player already knowing what they're riding toward.

### The first 10 seconds

| Sec | Sees | Does | Feels |
|---|---|---|---|
| 0–2 | Silence, almost total — the plan's own rule is that the eye earns quiet. Glassy high water across the high school parking lot. Sun striking the cloud wall. Your sled is *loaded*: cash box (riding level, as Walt insists), guitar across it, and June Henderson sitting on the whole enterprise like a parade float, holding Biscuit. The gym doors are open a hundred feet ahead, uphill. Somebody is working the basketball buzzer in welcome. A crowd. Your style multiplier is visibly enormous and visibly fragile. No tutorial has ever trusted a player with this much, this fast. | Left stick, gentle. The tow is *heavy* — the board answers late, coasts long, and the sled's momentum pushes you through turns (M3's tow test matrix, felt in two seconds). Doing nothing much is a skill here and the calm lets you learn it. | Unearned triumph. Suspicion. Both correct. |
| 2–4 | Frankie, soft, no jokes, the rare eye opening the radio rules reserve for exactly this: *"You've got everything. You've got everyone. Gym's right there. …Listeners, the sky is doing the thing again."* On screen, the only words the game will show in any of these openings, diegetic, on the gym's own scoreboard through the open doors: **CALL YOUR SHOT?** — and beside the doors, the shelter ramp: bank now, all of it, safe. | The player understands the geometry without a word of instruction: ramp = done, rich, over. Doors = the party. Either is ten seconds away. | The weight of a finished run they didn't earn and desperately don't want to fumble. |
| 4–6 | **The wall.** It does not fade in. The flags over the gym snap seaward in one frame. The foam on the lot's edge *lifts off*. The cloud wall's shadow comes down the street like a dropped curtain, the wind arrives as a sound before it's a force, and the current under the board — the water that has been politely still — reverses. The sled, heavy as it is, starts to *pull you backwards*, toward the pier, toward the whole island laid out behind you, where (visible now, because you're facing it) the chapel camera is winding back up, Kip's gold airboat is turning in the canal, and a revolving pie sign is revolving, unclaimed, in open water. Frankie, at full sportscaster, finally: *"BACK WALL, PALMETTO KEY, AND OUR RIDER IS FACING THE WRONG WAY WITH EVERYTHING THEY OWN—"* | The player's hands make the decision before their head does. **LT (bite)** to fight the reversal and grind the last hundred feet uphill against it toward the ramp — or release, swing the whole heavy rig around, and *ride the reversal* back into town with the biggest multiplier in the game and four minutes of closing routes. | The entire game, as a gut punch: *safety is right there.* |
| 6–8 | If they bite: the grind uphill is *work* — LT texture screaming, sled dragging, crowd getting louder, June coaching ("Outside line! I know every approach to this gym—") and the multiplier ticking down with every second the wall takes from them. If they turn: instant, terrifying, glorious acceleration — the reversed street is a loaded spring, the heavy sled becomes a battering ram of momentum, and every piece of unclaimed cargo in town is suddenly *downhill*. | Holds or releases. **B (release tow)** is sitting under their thumb the whole time and the game makes sure they know what it means without naming it: June, cheerfully, at the worst moment: *"You can drop us at the ramp, honey, we won't take it personal—"* Dropping the haul at the ramp banks it. Dropping it *anywhere else* is a bail. | Greed, given a face, a voice, and a dog. |
| 8–10 | Either way, it resolves *fast* and *loud*: banked at the ramp, the buzzer goes off like a game-winner and the crowd surges and Frankie calls the haul by name, item by item, like a box score — or the player is *gone*, seaward, at a speed none of the other openings ever reaches, with the whole island and its closing routes unspooling ahead of them and the books set to close at minute 15 on whatever's still out there. Then, at second 10, the rewind: spray becomes a page-turn, Frankie's voice runs briefly backwards, and a title burns in over the *start* of the storm — outer bands, empty sled, Jo's shop, morning — **"FOURTEEN MINUTES EARLIER."** | Nothing. Their hands stay on the sticks as control hands back seamlessly into the real run's first seconds — moving, gym visible, one wake in reach (the plan's M1 spawn, now fully motivated). | "Oh. *That's* what I'm riding into. Again. From the top — and this time I'm earning it." |

### The hook

**Second 4–6: the reversal, felt in the tow rope.** Plenty of games start you at the climax. None start you at a climax that is *a weather direction* — where the villain arriving is the street itself turning around under a load you can feel in the controller. The "what IS this game" moment is the sled pulling you backward while the finish line glows in front of you, and understanding instantly, in your hands, that this game's real antagonist is the sentence *"I can make that if I drop the cash box."*

### Verb taught without a prompt

**LT bite (against a reversing current), with B release tow taught as a temptation rather than an instruction.** Bite is the plan's most abstract binding ("bite/grind") and the hardest to motivate on flat water — here it has the clearest motivation in the game: the world is pulling you the wrong way and biting is how you refuse. The heavier lesson is systemic and unique to this design: banking, bailing, and the multiplier are all taught as *physical situations* in ten seconds, with no economy UI, no currency name, and no financial language (which also honours the plan's risk-register note to strip financial framing for younger players in Zen).

### Why they are still playing at minute one

Because the rewind makes the entire first run a *rematch with a known ending*. The player has seen the eye, the crowd, the loaded sled, and the wall — every system the next 14 minutes will introduce (cargo classes, June as a passenger, Call Your Shot, progressive closure, the closing books) now lands as recognition instead of exposition. Games with 15-minute runs live or die on whether a first-timer understands what a *good* run looks like; this opening shows them a great one, takes it away, and says: earn it. Minute one is not onboarding any more. It's a comeback.

### Risk / cost

**Comprehension risk — the mirror image of its strength.** Front-loading the full cargo stack, a passenger, a multiplier, a banking choice, a reversal, *and* a rewind is the most information any opening here asks a first-timer to hold, and the plan's M1 diagnostic (can four of five riders say what caused each miss, unaided?) could fail here for the opposite reason to the current spawn: not too little meaning, too much. There is also a spoiler cost — the eye and back wall are the run's natural act-three reveals, and this opening spends them in the first ten seconds of a player's *life* with the game; the tenth run's eye will never feel like the first run's did, because the first run's was a cutscene they steered. Mitigations: keep the sequence *short, quiet, and mechanically simple* (one verb, one decision, no tricks scored, haul granted rather than earned so nothing about it enters the season save — it is a prologue run with its own extraction ID, and the factory's idempotent-transaction rule means it must never double-bank), and A/B it against Opening 2 in the M1 playtest using the plan's own questions — what caused each miss, which moment would you share — before committing. **E10+ check: clean.** The danger is framed exactly as canon requires: speed, scale, and a shrinking chance to cash in. Nobody is in peril; June is having the time of her life; the worst outcome is lost cargo and a funnier radio call.

---

## 3. Head-to-head

| | 1 · Wedding Photo | 2 · Kip Steals the Guitar | 3 · Biscuit on the Roof | 4 · Flamingo Gets Loose | 5 · Fifteen Minutes From Now |
|---|---|---|---|---|---|
| **First image** | A flash in a flooded wedding aisle | A gold airboat stern, at water level | A dog in a bow tie, on a roof | A dry parking lot and a rocket | A loaded sled, a crowd, a calm sky |
| **First verb** | X grab (fragile cargo) | Carve in a rival's wake | LT bite (gutter grind) | RT pump (taught by absence) | LT bite (against the reversal) |
| **First decision** | Arch or convertible? | Chase Kip or peel for the blank? | Safe line to gym or chapel line for the photo? | Ride the bird or ride its wave? | Bank it all or ride the back wall? |
| **First canon character** | Kit (by cargo), Frankie | Kip, Kit, Frankie | Biscuit, Len, June, Frankie | Jo, Walt, Frankie | June, Biscuit, Walt, Kit, Frankie |
| **The shareable artifact** | A literal photograph, stamped, in-game | Kip looking up at you from his own wake | A catch (or a paddling dog) | A 10-sec systemic spectacle GIF | A buzzer bank or a seaward launch — plus the rewind |
| **M1 test scenes used** | TS_BigAir, TS_GrindRail | TS_SurfBreak, TS_Current | TS_GrindRail, TS_Current | TS_Current, TS_BigAir | TS_Current, TS_GrindRail |
| **New systems needed in M1** | Photo capture + stamp | Scripted Kip + real wake | NPC hand-off + dog behaviour | Flamingo spring contact + dam event | Prologue state + rewind hand-off |
| **Biggest risk** | Photo reads badly | Rival AI lands in M3, not M1 | Animal-in-peril framing | Determinism / hash parity | Information overload; spoils act three |
| **Emotional register** | Vanity | Grudge | Tenderness | Awe / disbelief | Greed under pressure |

**They are genuinely different games for ten seconds** — a photo studio, a heist, a rescue, a disaster movie, and a heist run in reverse — that all empty into the same beach road, the same storm clock, and the same gym on the ridge. That is the point: the opening is the one place *Hurricane Party* can afford to be five games, because the fifteenth minute is always the same party.

## 4. Recommendation

**Ship Opening 2 (Kip Steals the Guitar) as the game's opening, and build Opening 1 (The Wedding Photo) as the first destination it points at.**

Reasons, in order of weight:

1. **It teaches the game's one uncopyable idea first.** Wake-riding a rival who benefits from being exploited is in no other game on the shelf. Carving, popping, and grinding are in all of them. If a player's first ten seconds could be mistaken for another title's, the opening has failed at its only job.
2. **It is the cheapest of the five to greybox honestly.** It needs flat water, a current, a surf break, and a boat on a spline with a real wake — three of M1's five frozen scenes and no new capture, soft-body, or prologue-state system. Openings 1, 4, and 5 each smuggle a later milestone's system into M1; Opening 2 mostly smuggles a *character*, and characters are cheaper than systems.
3. **It gives M1's fun gate the sharpest possible test.** The plan's doubt 1 asks whether first-timers can carve and pop in ten seconds and say what caused each miss. Chasing a thief, a player always knows what they were trying to do — so a miss indicts the controls cleanly, which is exactly the diagnostic the factory wants, with none of the current spawn's ambiguity.
4. **It sets up Opening 1 for free.** Kip flees *past* the Pink Flamingo. The chapel is on his line to the canal. A player who spent ten seconds learning to ride his wake arrives at the aisle with the skill the balcony needs and a reason to use it — and the wedding photo becomes minute two's hook instead of minute zero's, where it has room to breathe.

**Runner-up, and the one to prototype in parallel if M1 capacity allows: Opening 5.** It is the boldest structure here and the best *second* opinion on what the game is — if playtesters who start with Opening 5 describe the game back as "it's about deciding when to stop" while Opening 2 players say "it's about the boat guy," the studio will have learned, cheaply, which promise its marketing should make. Do not ship both as selectable openings at launch: a first ten seconds is an identity, not a settings option. (Selectable *re-openings* for Zen mode, once a player has finished a storm, are a different and much better idea — Zen already promises the clock and rivals off, and replaying the flamingo or the back-wall start clocklessly is a reward the season can hand out.)

**Do not ship the plan's current spawn as the opening.** Keep it exactly where it belongs — as TS_FlatWater's test fixture and as the hand-off state at second 10 of Opening 5's rewind, where "moving toward a diagonal wake with the gym visible" becomes a promise the player has already seen kept.

## 5. E10+ compliance sweep (all five)

The canon's own guardrails were treated as hard constraints throughout: invented island, businesses, people, and storms; danger shown through speed, scale, and a shrinking chance to cash in; wipeouts end in a sputtering rider and a floating yard sale; mostly clean language; no combat (Plan M3).

- **No opening introduces** alcohol, tobacco, gambling mechanics, real currency, injury, blood, peril to a child, or a romance system. Call Your Shot stakes only a slice of *style bonus* (Plan M3's own cap: 5/10/15% of style bonus, never principal or rescue credit) and Opening 5 deliberately teaches it with no financial language at all.
- **Opening 3 is the only one with a live rating risk** (animal in floodwater) and it is gated on the four hard rules in its risk note: Biscuit is always delighted, always a capable swimmer, never a fail state, and never animated in distress. Without all four, cut Opening 3 rather than soften it.
- **Opening 4 carries a taste flag, not a rating flag:** the rocket launch must remain a celebration backdrop. No launch failure, no falling debris, no jokes at the expense of a real space programme — Palmetto Key is invented and the launch is generic.
- **Frankie's lines quoted or written here stay inside canon's register** — vanity, dubious business deals, petty municipal feuds, and one man losing his pants, his sponsorship, and the naming rights to a traffic circle. Nothing in any opening requires a line stronger than what draft 02 already prints.
- **Accessibility, per the plan, is not optional garnish:** every opening above uses exactly one new verb in its first 10 seconds, none requires a simultaneous hold, all survive haptics-off and subtitles-at-max, and each one's critical information (camera whine, wake shape, current reversal, sled drag) is carried on at least two channels — shape, sound, and motion, as canon requires for reading threats at speed.

## 6. What each opening needs from the factory (so this stays a plan, not a pitch)

Per `Factory/FACTORY.md`, each opening is one card: hypothesis, canon version, one primary metric, a predicted outcome frozen before implementation, and a human gate — feel and voice stay owner-judged even on data-only edits.

| Opening | Frozen prediction to register before building | Primary metric |
|---|---|---|
| 1 · Wedding Photo | ≥3 of 5 first-time riders voluntarily re-cross the aisle for a second photo within 60 s (canon's own creative test) | Voluntary re-cross rate |
| 2 · Kip Steals the Guitar | ≥4 of 5 first-time riders stay on Kip's wake past second 6 without any prompt, and can say why | Unprompted wake-hold rate + stated reason |
| 3 · Biscuit on the Roof | ≥4 of 5 first-time riders attempt the gutter line rather than the street line on their first approach | Gutter-line attempt rate |
| 4 · Flamingo | ≥3 of 5 first-time riders attempt the bird's back when it presents; tick-hash parity holds across 10 replays | Attempt rate, gated on hash parity |
| 5 · Fifteen Minutes From Now | First-timers split no worse than 80/20 between banking and turning on their first eye (Plan doubt 2's greed test, moved to second 6) | Bank/turn split |

Any opening that misses its frozen prediction gets re-planned, not re-tuned in place — that is the factory's rule, and it is a good one. Stop on failure. Owner calls fun before M2.

---

*Written against canon draft 02 and approval plan 01, repo `kingmadellc/hurricaneparty` at `0e760fe`, 2026-12-12. No repo files were changed. All five openings are proposals for owner review under decision gate D001/D004 — none is canon until the owner says so.*
