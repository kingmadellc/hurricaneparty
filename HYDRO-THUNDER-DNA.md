# Hurricane Party · Hydro Thunder DNA

**The game Matt remembered is Hydro Thunder. Here is what we steal, what we leave, and how we test it cheap.**

Correction up front: an earlier pass at this assignment chased the wrong game. This doc replaces it. Everything below is Hydro Thunder, verified against published sources, mapped onto the actual Hurricane Party canon (draft 02), the Plan, Factory docs, and DECISIONS D001 to D004.

## The identification, with evidence

Matt's description: an original Xbox era game, a jet boat, driving around canyons, racing, and the thing he actually wants is the feel of the boat's movement.

Hydro Thunder matches on every point that matters:

- **Midway Games, arcade, February 1999**, then a Dreamcast launch title the same year, with ports across the consoles of that era, including the original Xbox generation of living rooms Matt is remembering it from.
- **Pure inshore powerboat racing.** No story campaign, no naval combat plot, no missions. You pick a boat, you race through treacherous water, you finish first. That purity is itself a design fact we use below.
- **Canyons are real in it.** The signature easy track, Lake Powell, is a canyon run: red rock walls, a waterfall you drive through, a jump over a dam, and a finish that collides with a train crossing a 300 foot deep canyon. When Matt said canyons, he was probably seeing Lake Powell.
- **The sequel is literally an Xbox game.** Hydro Thunder Hurricane, Vector Unit, Microsoft Game Studios, Xbox 360 via Xbox Live Arcade, July 28, 2010, part of Summer of Arcade. Eight courses, including Lake Powell again, plus Paris Sewers, Tsunami Bowl, and Area 51. If Matt's memory is of playing it on an Xbox controller at home, Hurricane is the likely copy, and its handling is the refined version of the same feel.

## What Hydro Thunder actually does, mechanically

Verified mechanics, because the transfers below hang off these and not off nostalgia:

1. **Boost is a found resource, in two denominations.** Blue icons give about 4 seconds of boost fuel, red icons about 9, and red is scarcer and usually placed on the risky line or a shortcut. Boost is spent on a button, at the player's discretion. It is not a recharge timer. You earn speed by driving over the right water.
2. **The Hydro Jump.** Brake and boost at the same time and the boat leaps. Combined with the ramps scattered on every course, it reaches shortcuts and floating boost icons that are otherwise unreachable. It takes practice, and messing it up costs you the boost and the speed. Every shortcut in the game is gated behind it.
3. **The Mighty Hull.** Boost into another boat and you knock it into the air. Boosting long enough charges the state. It is the game's only combat, and it is a physics joke, not a weapon system.
4. **The feel, in the developer's own words.** Vector Unit technical director Ralf Knoesel built the water engine. Creative director Matt Small described the target feel as the boat rocking over water, where "you can carve into the slopes of the waves." Their core tuning problem, stated plainly: at very high speed a boat starts bouncing over the waves and loses the sense of digging into the water, so they tuned downforce and dampened buoyancy until the boat could run at a claimed 200 mph and still straddle the line between skipping across the surface and carving into it. Reviewers of both games keep landing on the same words: tight, responsive, drifting like it is actually floating, and the whole package "feels right."
5. **Waves are authored, not random.** Hurricane's waves are tightly scripted. GameSpot's review notes that if a big wave throws you over a ring on the first attempt, you learn to slow down and ride it on the second. Courses also fire set piece waves: a wave machine in a stadium bowl, a dinosaur stomping a wave at you on Monster Island, storm swells in the fjords.
6. **Courses are shortcut archaeology.** Waterfalls hide routes. Holes in the ice drop you into tubes. Hurricane adds routes you smash open and green powerups that lower gates or raise ramps. Victory, per the retrospective consensus, is "all about skill and shortcut knowledge."
7. **Structure.** Checkpoint timers that extend as you pass, fields of up to 16 boats in Hurricane, boats and tracks in easy, medium, hard, and bonus tiers unlocked by placing, and in Hurricane, credits that unlock boats, skins, courses, and modes. New modes: Ring Master (thread a sequence of rings, no rivals), Gauntlet (time trial through explosive barrels placed off the racing line), and Championships.

## The headline: boat feel for the electric surfboard

Matt's note is the whole assignment: he liked how the boats moved, and he thinks that movement could be cool for Hurricane Party's board. He is right, and here is the precise version of why.

Hurricane Party's board already has the right verb skeleton (Plan M1: left stick carve, RT pump, LT bite/grind, A release pop). What the Plan's test scenes measure is correctness: capture rates, hold times, heading error. What they do not yet name is the Hydro Thunder sensation, which is a **two-state relationship with the wave face**:

- **Digging in.** At working speed, the hull (board) bites the slope of the wave. Carving across a face converts the slope into speed and line control. The water is a surface you lean on.
- **Skipping.** Past a speed threshold, the board starts bouncing across the tops. You gain raw pace and lose authority. Every bounce is a small decision the water makes for you.

Hydro Thunder's genius is that the player can feel the boundary between those states and play on it. Hurricane Party's storm gives that boundary somewhere to live: the Plan already has seeded chop, signed street flows, and CPU flood cells, and canon already asks for water, weight, and landing "honest enough that pulling it off feels like getting away with something." Dig versus skip is that honesty, named.

**Transfer 1: The Two-State Board (dig and skip), with the wave face as a carve surface.**
Make the board's contact model explicitly two-state. On a wave face, carve (left stick) digs the rail in and trades slope for speed, the way the Plan's TS_Current already rewards timed pumps over coasting. Above a tunable relative-speed threshold, the board transitions to skipping: reduced carve authority, bounce rhythm set by the chop, and landing quality (Plan's existing landing error and assist) decides whether you keep the speed or pay for it. Kip's wake, already the biggest rideable wake in town, becomes the game's first wave face: riding it is carving a slope somebody else made, which is why "let him get ahead on purpose" works as strategy and not just flavor.
Impact: this is the feel of the whole game, the thing Matt reached back 25 years to point at. Cost: medium. It is tuning and state work inside the Plan's existing contact and energy model, not a new system, and M1's TS_SurfBreak and TS_Current fixtures are already the right test harness. It must land in M1, before content, because every later system prices itself against how the board feels.
Cheap probe: greybox, one straight flooded street, one seeded wave train, no cargo, no Kip. Five first time riders, two questions only: can you feel the moment the board starts skipping, and did you ever choose to slow down to get your carve back. If riders cannot feel the boundary, the states are too close and the threshold moves before anything else gets built.

**Transfer 2: The Surge Pop (Hydro Jump, translated).**
The Hydro Jump is brake plus boost equals leap, and it gates every shortcut. Hurricane Party already owns both halves under different names: bite (LT) is the brake, pop (A) is the release. Combine them into a charged move: hold bite to load the board against the water, release into pop, and the board leaves the surface with height scaled by how much face you loaded it on. Call it the Surge Pop. It is how you clear the chapel convertible instead of riding around it, how you reach the honeymoon balcony line, and how you take the shortcuts the storm opens above street level. Messing it up costs the run's rhythm exactly the way a blown Hydro Jump costs boost: you land flat, slow, and in the water you were trying to skip.
Impact: high. It turns pop from a trick button into a route key, and it gives the vertical town (stairs, balconies, the submerged convertible) a price of admission. Cost: low to medium. Both inputs exist in M1; the work is the charge state, the height curve, and landing integration with the existing assist rules.
Cheap probe: paper first, then greybox. One ramp (the convertible), one balcony, one fixed camera, canon's own first experiment. Watch whether a rider who already made the easy exit turns around to try the pop line. Canon predicts they will if the picture is worth it. If nobody turns around, the reward on the high line is wrong, not the move.

**Transfer 3: Boost as found water (two denominations, on the ridiculous line).**
Do not import a boost meter that recharges, and do not import floating icons, which would break the fiction and the art direction. Import the economy shape: speed is something you pick up by driving the right line, in two sizes. In Palmetto Key that reads as **foam lines and standing waves**. A clean foam line off a corner or a curb cut is the blue: a short, honest speed feed for carving and pumping through. A standing wave where two signed street flows collide, or the trough behind Kip's airboat, is the red: a bigger feed, placed where the water is worst, on the line Frankie would call ridiculous. Riding through either feeds a small, visible charge the player spends on the Surge Pop or on a dig-in burst out of a turn. Nothing recharges while you cruise. Flat water is slow water, and the fastest route through town is the one that keeps touching moving water.
This matters because it answers a question the current design leaves open: why would a player ever leave the safe line. Hydro Thunder's answer is that the speed lives off the safe line, in two denominations, and the big one is always somewhere rude. It also gives the reversal a second gear: in the Back wall, the flows flip, so yesterday's foam lines are somewhere else, and the red water moves. Same streets, new economy, four playable minutes.
Impact: high. It prices risk on every turn of the 15 minute clock and makes the map readable as an economy, not just geography. Cost: medium. The Plan's flood cells and signed flows already know where the water moves; the work is marking feed zones from flow data, the charge resource, and tuning the two denominations.
Cheap probe: cardboard and tokens before code. Print the district map, mark blue and red water from the Plan's flow diagram, and have a rider talk through a Surge phase run, spending tokens out loud. If the talk-through never leaves the safe line, the reds are not rude enough or not rich enough. Costs an afternoon.

**Transfer 4: Canyon rules for the flooded streets (Lake Powell, via the bait shop cut).**
Lake Powell works because canyon walls do three jobs at once: they make the line obvious, they make mistakes physical (you bounce off geography, not a penalty), and they hide things (the waterfall route). Palmetto Key already has a canyon and does not call it one: the strip mall lot drains through the bait shop cut into the stilt house neighborhood, and canon's canals join up in the Surge. Treat the cut and the canal network as the game's Lake Powell. Walls you can read at speed (shopfronts, stilt legs, the seawall), one waterfall equivalent (the drainage spillway where the lot pours into the cut, rideable through, hiding the toll free line past Walt's blinking floats), and mistakes priced in bounces and lost tow momentum, never in menus. In the Eye, the canyon goes quiet and becomes the shortcut you scout. In the Back wall, it fires you back at the pier, which is exactly what canon's clock table already promises.
Impact: medium high. It gives the district one authored thrill ride inside the open storm, the place new players remember and returning players master. Cost: low. It is a level design rule applied to geography already in canon, plus one through route behind the spillway.
Cheap probe: block the cut out in greybox with no dressing, run five riders through it three times each, and ask each one afterward to draw the shortcut from memory. If they can draw it, the canyon is teaching. If they cannot, the walls are noise.

**Transfer 5: Authored waves and one set piece per phase.**
Steal Hurricane's discipline, not its dinosaurs: waves are scripted and learnable, and each course fires a few big authored moments. Hurricane Party's storm clock is a better course than any lap. Give each phase one named wave event a player can learn and plan around. Outer bands: the first set that washes over the beach road, timed so the opening line is a choice. Surge: the motel stairs wave, the one that turns the stairs into a ramp, which canon already describes. Eye: dead flat, deliberately, the calm is the set piece. Back wall: the foam takeoff, the first seaward roller that fires the pier run. Because the Plan's simulation is deterministic and seeded, authored waves cost no determinism; they are part of the seed's choreography, and Frankie can forecast them, which feeds his accuracy record with something a player can verify with their own eyes.
Impact: medium high. Learnable water is what turns a storm from weather into a course, and it is the difference between a run you survive and a run you route. Cost: low to medium. The forecast system in M2 already publishes phase timing; the work is authoring four events and teaching Frankie their names.
Cheap probe: one authored wave in the M1 greybox, announced by a placeholder Frankie line five seconds early. Ask riders after the run when the wave hit. If they can tell you, authored water plus forecast is working as a pair.

**Transfer 6: The Mighty Hull, minus the hull (wake check).**
Hydro Thunder's only combat is a physics joke: boost through someone and they go airborne. Hurricane Party's Plan says no combat, and the Plan is right. But canon already contains the E10+ version: Kip "has to straighten out after a wake hit," and his whole character is a man whose dignity is load bearing. So: spending your charge to cross Kip's bow at speed throws a wake that costs him his line for two seconds and costs you your charge and your clean line. No contact, no damage, no sinking. The return fixture is already written in canon too: Kip uses your wake right back, studies the tape, and Frankie sells the moment to Recovery Partners. It is the Mighty Hull with the violence replaced by embarrassment, which is the game's whole moral system.
Impact: medium. It gives the rivalry a verb beyond racing, and verbs against Kip are content multipliers because Frankie narrates them. Cost: low. Kip's wake yield behavior is already specified in M3; this adds the symmetric case and a cost.
Cheap probe: scripted Kip on a fixed line in greybox, one charge, one crossing. Ask the rider what just happened. If they say "I messed him up," it works. If they say "I crashed," the read is wrong and the wake needs to be visibly the weapon, not the boats touching.

## What to reject, and why

**Top rejection: the race itself.** No laps, no checkpoint timer, no 16 boat field, no finishing position. Hydro Thunder is a race to a line against a field, and that structure is the one thing that would kill Hurricane Party on contact. The storm clock already does the timer's job with more dread and better jokes: the books close at minute 15, and the opponent is the water reversing, not a pack of boats. The moment you add positions and checkpoints, Kip stops being a character and becomes traffic, June stops being cargo and becomes a countdown, and Call Your Shot loses to a progress bar. Keep the field at one rival with a name, a sponsor, and a grudge.

Also rejected:

- **The unlock ladder gated on placing.** Hydro Thunder and Hurricane unlock boats and tracks for finishing first, second, or third. Hurricane Party's progression is the season and the town remembering (the seawall or the dune, the shop reopening). Gating geography behind placement would lock the best water away from the players who need the most time on it. Hurricane's softer version, credits that unlock cosmetics and modes by playing at all, is the acceptable cousin if anything is borrowed here. Jo signing boards is already a better cosmetics hook than a points tally.
- **Floating boost icons.** The economy transfers, the furniture does not. Blue and red canisters belong to a track with no fiction to protect. Palmetto Key's charge has to be water you can see behaving, or Frankie cannot call it and June cannot coach it.
- **No pitch control.** Hurricane famously gives you a jump button but no pitch authority in the air, and its own reviewers flagged it as the feel gap. Hurricane Party already specifies right stick rotation. Do not let the borrowed feel talk us out of the better control. The board is a board, not a boat; the rider's body is the pitch control, and Big Air's assist rules in M1 already price it.
- **Tiered boat classes as difficulty.** Easy, medium, and hard boats are an arcade cabinet's way of sorting strangers. Hurricane Party's difficulty is already Chill, Normal, Intense, and Crunch on the storm, plus Zen with the clock off. Sorting the board into classes would fight the tow system, where the load is supposed to be the handling change. Paz building tow fittings is the upgrade path; a menu of boards is not.

## Ranking

| Rank | Transfer | Player impact | Cost | First probe |
|---|---|---|---|---|
| 1 | Two state board: dig and skip | Highest, it is the feel Matt asked for | Medium, inside M1's contact model | One wave train, five riders, two questions |
| 2 | Surge Pop (bite plus pop) | High, unlocks the vertical town | Low to medium, both inputs exist | Canon's chapel greybox, watch for the turn around |
| 3 | Boost as found water, two denominations | High, prices risk on every turn | Medium, rides on Plan flow data | Cardboard map and tokens, one afternoon |
| 4 | Canyon rules for the bait shop cut | Medium high, one authored thrill ride | Low, level design rule | Greybox cut, riders draw the shortcut from memory |
| 5 | Authored wave per phase | Medium high, makes water learnable | Low to medium, M2 forecast already exists | One wave, one placeholder Frankie warning |
| 6 | Wake check on Kip | Medium, gives the rivalry a verb | Low, Kip's yield is already specified | Scripted Kip, one crossing, one question |

Sequencing note for the Plan: Transfers 1 and 2 belong in M1 next to the existing handling fixtures, and M1's fun gate ("Owner must explicitly call it fun before M2") should be judged on a build that has them. Judging the board's fun without the dig and skip states would be judging a boat game on a lake with no waves. Transfers 3 and 5 slot into M2's storm work. Transfers 4 and 6 are M3 cheap. None of this touches D002's reversal and CPU authoritative surface; authored waves and feed zones are seed data, and the cosmetic layer stays capped near contact, exactly as the Plan already rules.

## The one line version

Hydro Thunder proved a water game lives or dies on whether the player can feel the hull work the wave. Hurricane Party has the better stage, the better clock, and the better cast. Give the board Hydro Thunder's two states, its jump, and its rude red water, and leave the race behind.
