# Hurricane Party — Viral Moment Generator
## Systems That Collide, Not Set Pieces That Play

**King Made — Xbox / PC — E10+**
**Document type:** Systems design, viral / shareable gameplay
**Status:** Design proposal, re-anchored to canon draft 02. Every system below is a *rule*, not a scene.

---

> **Grounding note — re-anchored pass, December 12, 2026.**
> The first draft of this document was written blind: the authoring pass hit a wrong repo slug, then a GitHub rate limit, and designed against the assignment brief with every unverified mechanic flagged. This pass reads the real repo (`kingmadellc/hurricaneparty`): **canon draft 02** (`Design/HURRICANE-PARTY-Canon.md`), the **approval Plan** (`Design/Plan.md`, milestones M0–M5), the **Factory Zero** doc, and **DECISIONS D001–D004**. Every system is now grounded in what those documents actually say: Palmetto Key, the four-phase storm clock, the documented verb set, and the real cast.
>
> What changed in re-anchoring, in brief: generic NPC crowds are gone (canon has eight named locals, a rival, a radio host, and a finish crowd, and the systems now use them in their canon roles). The invented lightning freeze is cut and replaced by canon's own souvenir chapel camera. The invented news-cam "Chaser" is cut and replaced by Frankie's live call plus the deterministic replay tape, which is how canon already captures everything. Gator Logic is cut (no gators in canon) and replaced by Biscuit Logic, built on canon's actual animal star. Sticky-glue debris is replaced by tow-line tangles, which is what the Plan's tow model actually simulates. The Eye system is rebuilt on the real 9–11 minute eye and D002's progressive-closure reversal. No assumption flags remain: anything that could not be grounded in canon was cut or replaced, and the two genuinely new proposals left standing (Sail Rating numbers, the Chaos Score) are labelled as proposals and sit on the presentation side of the sim, where the Plan keeps everything that must never touch the authoritative tick.

---

## The One Idea

Scripted funny is funny **once**. The second player who sees it is watching a rerun.

A viral clip is almost never "the game did the funny thing the designers wrote." It's:

> **"You will not believe what just happened in MY game, and it will never happen exactly like that again."**

That sentence needs three ingredients, and only systems supply all three:

1. **Surprise to the player, not just the viewer.** If the player didn't know it could happen, their real reaction — the gasp, the laugh, the "CLIP IT" — *is* the content.
2. **Personal ownership.** Different haul, different gust, different terrible decision at the eye. The clip is *theirs*.
3. **A legible story in 15 seconds with no context.** Setup, escalation, punchline, reaction. Physics does this for free. Cutscenes don't fit in a vertical phone video.

Hurricane Party is unusually well-built for this, and canon says why: the storm is not a backdrop, it is a **clock with four phases and a reversal in it** (canon draft 02; D002). Outer bands, Surge, Eye, Back wall. The water that carries you inland for eleven minutes turns around and fires you back at the pier, and routes close one by one behind you. Most games have to manufacture chaos. This one starts with a 15-minute storm over Palmetto Key and just has to **stop tidying up after it.**

Canon even states the design job, in its own creative test: *"What's the wildest thing a player might try here? Give them a way to do it. Then watch what they try instead."* These systems are that sentence, mechanised:

- Make salvage **remember** what happened to it (what's tangled, what's banked, what's still out there when the books close).
- Make the locals **react to each other and to Frankie's call**, not just to the player.
- Make the phases **change the rules of objects** (floating in the Surge, sailing in the Back wall, staged and loaded in the Eye), not just the visuals.
- Make every tow, wake, and landing **allowed to keep going** one step further than feels safe.

Every system below is cheap in isolation. The clips come from the collisions *between* them.

### The shared plumbing (build once, all 8 systems use it)

All of this sits on architecture the Plan already specifies. Nothing here asks the authoritative sim to be less deterministic; the comedy layer lives where the Plan puts presentation.

| Plumbing piece | Canon / Plan anchor | Why it matters for clips |
|---|---|---|
| **Event journal** | Plan architecture: the fixed-tick world emits *ordered events + snapshots*; the bridge summary already carries cargo, style, bank, phase, landing error/assist, tow state | Systems don't need to know about each other. They read the same journal. That's how unplanned collisions get *noticed* without being scripted. |
| **Deterministic replay (the Tape)** | Plan: seed + versioned input log reproduces a run exactly; replays are re-renderable, and Kip in canon "takes your riding seriously enough to study tape" | No clip exists if the player has to have predicted it. Virality is retroactive: any moment can be re-shot afterwards, from any camera, including the chapel's fixed one. |
| **CPU flood cells + signed street flows** | Plan M2: CPU evaluates low-resolution flood cells and signed street flows; the same cells drive the visuals; D002 makes the surface CPU-authoritative for replay | Water direction is a *fact of the sim*, identical in replay. A clip of a ridiculous route can be verified, re-run, and raced. |
| **Cosmetic layer** | Plan: cosmetic displacement is capped near contact; presentation (UE, audio, camera) reads the sim, never feeds it | The floppy, funny, presentational exaggeration lives here. The hashes stay clean; the slapstick stays loud. |
| **Chaos Score (proposal)** | New, presentation-side only: a hidden meter counting distinct systems interacting within 5 seconds of each other, read off the event journal | Drives auto-highlight, the clip prompt, and Frankie's eligibility check. 3+ systems colliding = the game *knows* something clip-worthy just happened. It never writes to the sim. |

**E10+ guardrails applied throughout (from canon's "How far to push it"):** slapstick physics with cartoon recovery (a spectacular wipeout ends with a sputtering rider, a floating yard sale, and a chance to steal it all back), no injury or gore, no alcohol mechanics, no gambling (Call Your Shot stakes a slice of *style bonus* only, never principal or rescue credit, per the Plan), wildlife is comic and unharmed (Biscuit is precious cargo, never a projectile), language stays at the canon level (mostly clean; the physical comedy can cost a man his pants, his sponsorship, and the naming rights to a traffic circle), and peril is always *silly* peril — the danger is a rapidly shrinking chance to cash in, never harm.

---

## System 1 — Everything Has a Sail Rating

### The rule
Every loose object has a hidden **Sail Rating** (surface area ÷ weight). Canon hands us the cast of objects: the town's **giant inflatable flamingo** (loose since April, still on the billboard), **Nia's revolving pie sign** (currently revolving three blocks away from the diner), **Jo's foam blanks**, and the litter the Plan's one wind already drives. When wind × Sail Rating crosses an object's threshold, it doesn't just slide — it **lifts, tumbles, and becomes towable weather**: carve into its wake, **grab** (X) its line or edge for a tow you did not pay for, or get collected by it on the sled. Steering a grabbed sail is *suggesting a direction to the wind*: your carve and pump have partial authority, the phase has the rest, and the Back wall's seaward snap multiplies everything.

### Inputs it combines
The one wind (Plan: one wind drives rain, litter, and foliage) × phase (Outer bands tease, Surge floats, Back wall fires seaward) × the verb set (**carve, pump, grab, tow**, release tow to let go *late*) × Kip's airboat wake (the biggest rideable wake in town is just a sail made of water) × terrain (the gym ridge and the chapel convertible as landing zones).

### The 15-second clip
- **0–3s:** Back wall, minute 12. Flags snap seaward. The inflatable flamingo — the actual town flamingo — comes over the motel roofline, fully airborne, trailing its billboard tether.
- **3–7s:** The player, towing Kit's guitar and running late for the gym, grabs the tether on the pass. Instant free speed, wrong direction: seaward, toward the pier, away from the doors.
- **7–12s:** Pump and carve against it, sled swinging wide through the bait shop cut, guitar case windmilling on the line. Frankie, who waited for the landing that hasn't happened yet, is audibly holding his breath on AM 880.
- **12–15s:** The player releases tow at the parking lot's edge, keeps half the speed, lands the ramp line, and banks — while the flamingo sails on over the gym and lands, gently, in the lagoon. Frankie: "The town has recovered its flamingo. Nobody tell the town."

### Capture / share
Chaos Score spikes (wind + grab-tow + a phase-driven direction fight + a bank). The Tape holds the whole run, so the clip is re-rendered from the flamingo's side, not the gameplay camera. Export defaults to vertical crop with the AM 880 lower-third (see System 8).

### Cheap-to-test version
**Greybox, one afternoon, inside the M1 ten-seconds work:** a flat plane, a wind slider with a Back-wall gust button, 6 primitives (cube, big flat panel, sphere, a flamingo-shaped proxy panel, a sign disc, a plank) with different Sail Ratings, and the documented grab/tow/release bindings. No art. The test question is only: *do testers let go too late on purpose, and do they laugh when the panel wins?* If nobody voluntarily re-grabs the panel, the steering authority number is wrong, not the concept.

---

## System 2 — Flood Water Is a Road Now

### The rule
This one is barely a proposal; the Plan already builds it. Flood water has **flow direction and speed** (CPU flood cells, signed street flows), the Surge pours inland and joins the lot and canals up, and the Back wall **reverses the streets** (D002: progressive closure, routes closing one by one). Anything floating becomes a **boat with no brakes**: it takes the street's signed flow, and everything on the tow and the sled obeys canon's honest weight rule — *every extra pound changes the turn*. Walt's cash box has to stay level. June, once rescued, coaches from the sled and calls the approaches she knows. A voyage is just a tow that the water is driving.

### Inputs it combines
Flood cells + signed street flows (speed, direction, reversal at the Back wall) × tow classes and drag (Plan M3: heavier loads coast less, relative-water quadratic drag) × the cargo set (light foam blank, heavy cash box, fragile guitar, the sled in two rescue sizes) × the verb set (**carve, pump, grab, tow, bank**) × Kip (he knows the channels, goes around obstacles, and his wake is a current you can borrow).

### The 15-second clip
- **0–3s:** Surge, minute 6. The strip mall lot drains through the bait shop cut, exactly as canon maps it. The player drops into the cut towing the cash box, level, Walt watching from his floats.
- **3–7s:** The cut's flow takes the sled. Cash box riding like a parade float, perfectly level. June, picked up on the way, is coaching from the sled: outside line, where the cameras are.
- **7–12s:** Kip cuts across ahead, going for the same foam blank. His wake hits the sled side-on. The cash box tilts — holds — tilts — Biscuit, riding aft, slides exactly the width of one dog and stops against the guitar case. Everything stays aboard. Nobody can say how.
- **12–15s:** The flow delivers the whole flotilla to the shelter ramp. Bank. Walt retrieves his box, checks it like a man checking a sleeping baby, and pays the compliment of the century: "Level."

### Capture / share
"Voyage detection": if a tow rides a signed flow for 25+ metres through two or more streets with cargo aboard, the Tape offers a **map-trace replay** — a top-down line drawing the ridiculous route over Palmetto Key, with the reversal marked. Routes are inherently personal; no two thumbnails look alike.

### Cheap-to-test version
**Use the M2 greybox that already exists in the Plan:** island greybox, field curves, one street checkpoint per flow. Add three tow presets (light / heavy / fragile, the M3 drag presets) and run the bait shop cut. Paper-prototype the *level* rule first: a tray of water, a floating box, coins as cargo — if keeping the box level while the tray tilts isn't funny and tense in real life, tune cargo count before writing code.

---

## System 3 — Frankie Says It, Palmetto Key Does It (The Florida Ripple)

### The rule
Canon has no ambient NPC crowd to contagion through, and it doesn't need one: it has a **broadcast**. Frankie Vale calls the storm on AM 880 like a small-town sportscaster who just discovered a national audience, and Palmetto Key listens. The Ripple rule: **anything the player does that Frankie names on air becomes a local trend.** Kip studies tape and tries to one-up the line he saw. Len Henderson takes credit for it ("I planted that dune"). Nia scores the copies from the diner porch judges' stand, in breakfast specials. June, the only person who knows how to keep score, keeps the official count and rules on disputes — including the ongoing one about whether a person on a board counts as a motor vehicle. Escalation is built into the cast: Kip has a bigger vehicle, Len has a bigger claim, Nia has a bigger score, and Frankie has a microphone.

### Inputs it combines
Frankie's line rules (Plan M3: a line airs only when it is meaningful *now* AND novel AND relevant; he waits for the landing; silence on chains) × Kip's tape study and nearest-high-value targeting × the finish crowd at the gym (canon: the party is the crowd at the finish) × the verb set (the player's **pop, grind, grab**, and tow lines are the raw material) × the chapel camera (System 5: a copied trick that crosses the aisle gets photographed, which makes it official).

### The 15-second clip
- **0–3s:** The player pops off the half-submerged convertible and grinds the chapel arch with the guitar aboard. Frankie, on air: "He's serenading the arch. The arch is married now."
- **3–8s:** Kip, who studies tape, attempts the same line at airboat scale. The airboat cannot grind. The airboat *can* throw the biggest wake in town across the aisle — and does, riding it up the motel stairs in a line nobody has ever taken.
- **8–12s:** At the gym, Len is telling two finishers the jump was his idea because he planted the dune. Nia, from the judges' stand, holds up a score for Kip's version: a breakfast special. June writes both down. The dispute continues.
- **12–15s:** The player comes up the parking lot for the finish, and the crowd — who have now seen three versions — is doing the guitar-strum gesture as they pass. The player started a folk tradition by accident, in eleven minutes.

### Capture / share
Ripple events are logged in the event journal as a **chain**: the Tape auto-cuts a "patient zero" clip that starts on the player's original line and cuts through each copy, with Frankie's naming line as the title card. Share text is drafted from the chain ("It started with one guitar."). The player can rename before posting; the game never posts without a press.

### Cheap-to-test version
**Paper prototype, zero code:** run the cast as a tabletop exercise. One person plays a line card (a trick + a place), the Frankie player must name it in one sentence, the Kip player must describe the one-up at airboat scale, the Len player claims credit, the Nia player scores it as a breakfast special, the June player rules on it. Run ten chains. You're testing the *escalation cap*: find the copy count where it stops getting funnier (design target: three copies, then a Frankie callback). Then greybox only the trigger — a named event in the journal that Kip's existing tape-study behaviour can read.

---

## System 4 — The Tow-Tangle (Sticky Storm, Grounded)

### The rule
The first draft of this document proposed wet debris gluing itself together. Canon's sim doesn't glue; it **tows**. So: the tow line and the sled are a snag machine. Salvage and debris that cross the tow at speed can **tangle on** — a foam blank, one of Walt's blinking canal floats, the pie sign's pole, a second guitar case — and a tangle is involuntary cargo: it joins your tow class on the spot (the Plan's tow model: more mass, more drag, wider turns, less coast), it can tangle *again*, and it sheds only three canon ways: a hard impact, a full submersion, or **release tow** (B) — which also scatters your legitimate haul and breaks your style multiplier, exactly as a bail does in canon. The decision the system manufactures, ten times a run: *is the thing I just caught worth the turn it's costing me?*

### Inputs it combines
Tow classes and drag presets (Plan M3 greybox already scripts these) × the verb set (**tow, grab, carve, pump**, release tow as the eject button) × cargo fragility (a tangled guitar is a *fragile* tangle: Kit is watching) × Kip (a tangle is high-value salvage moving slowly; Kip goes for the nearest high-value find, and a tangled player is suddenly interesting to him) × phases (Surge floats tangles into you; the Eye lets you *deliberately* rig one; the Back wall tries to tear it off).

### The 15-second clip
- **0–4s:** Surge. A foam blank and two of Walt's blinking floats wash across the tow line. **TANGLE.** The sled is now towing a small blinking parade. Walt, somewhere, senses a toll going unpaid.
- **4–9s:** The parade catches the current at the stilt houses and swings wide — wider than the turn the player carved — and collects Nia's pie sign pole on the way past. The sled now has signage. It is, legally and spiritually, a float in every sense.
- **9–13s:** Kip arrives for the foam blank, reads the situation in one glance, and — because the tangle is worth more than the blank — starts herding the whole parade toward the ramp like it's his. Frankie: "Recovery Partners has recovered the parade. The parade was not lost."
- **13–15s:** Hard bump on the ramp edge. The tangle pops apart in one frame into a gentle fountain of floats. The player banks the blank. The pie sign lands upright, revolving, facing the gym. Nia scores the landing a full breakfast special.

### Capture / share
Every tangle gets a procedurally generated **name** from its parts, read from the event journal ("THE BLINKING FLOATS INCIDENT") and shown on the clip card. Names are the share hook — people post the *name* as much as the video. The Tape's freeze-frame lets players orbit the tangle's final form ("The Sculpture Gallery") and share the still.

### Cheap-to-test version
**Greybox on the M3 tow work:** the Plan already calls for scripted drag presets and tow-class tests. Add a snag trigger (debris crossing the tow line above a speed threshold joins the tow class) and a tangle counter to the bridge summary. No art. Throw debris at a towing capsule for an hour and log the largest tangle and the funniest shape. If testers don't start *deliberately rigging* tangles within ten minutes, the snag threshold is too high. Determinism note: tangles are ordinary tow events in the fixed tick, so they replay exactly; the cosmetic floppy layer (presentation-side) is where the sculpture wobbles.

---

## System 5 — The Chapel Camera Is Always Loaded (Pose or Get Posed)

### The rule
No invented lightning needed: canon already built the camera. The Pink Flamingo Motor Lodge's drive-through wedding chapel has an arch, a flooded aisle, and an **automatic souvenir camera that fires for anything crossing the aisle**. Fixed composition, ordinary physics — canon's own first experiment, and its own prediction: *"The best picture should be one the designer didn't think of."* The system is simply: the camera is a **scoring surface**. Cross the aisle clean and get a wedding portrait with a guitar. Cut across Kip's bow, ride his wake up the convertible, and Biscuit gets top billing. Miss the balcony and the camera still fires — on the guitar, finishing without you. June wants the outside line *because that's where the cameras are*; Len has been trying to get **one decent picture of Biscuit** all storm, bow tie kept dry for an hour. Every photo drops into the run album with a caption, and photos are the one collectible the whole cast is openly competing for.

### Inputs it combines
The chapel (arch, aisle, convertible ramp, honeymoon balcony — canon's set) × physics (the photo is whatever the fixed tick was doing at the crossing tick; the Tape can re-fire the shutter from the replay) × Kip (his wake is the biggest ramp in town, and he poses for the paper when he wins) × Frankie's forecast and memory (he has seen both your pictures, and he will compare them on air) × Systems 3 + 6 (a great photo starts a Ripple; a photo with Biscuit in it is Len's entire storyline resolving).

### The 15-second clip
- **0–3s:** Surge, minute 7. The player lines up the aisle with Kit's guitar aboard. Clean portrait incoming. Sensible. Bankable.
- **3–6s:** Kip's bow crosses the frame on a line for a foam blank. His wake stands up in the aisle like a ramp that wasn't there a second ago. The fast line and the ridiculous line are suddenly the same line.
- **6–10s:** The player takes the wake, puts the whole sled in the air off the convertible, Biscuit forward, ears level, bow tie dry — **the camera fires mid-flight.** The photo: a wedding portrait of a dog, a guitar, and a rider who is technically also present.
- **10–15s:** Balcony missed, guitar safe, landing in the flooded aisle in a spray that soaks everyone except the dog. Frankie, who waited for the landing: "I've seen both pictures. You look happier in the first one." There was no first one. There is now.

### Capture / share
This system **is** a capture system wearing a wedding dress: the photograph is a first-class shareable (still, framed, captioned, vertical-friendly), and the Tape auto-saves the five seconds around the shutter as video. Stills travel further than video on some platforms and cost the player zero effort — they were playing, not posing. Canon's couch mode is built in: a kid and an adult can trade the controller and compete for the worst wedding picture.

### Cheap-to-test version
**Canon's own first cheap test, quoted from the canon doc:** a greybox arch, a ramp, and a fixed replay angle. Watch whether somebody who already made the easy exit turns around for another shot. Add the rating rubric as a paper exercise (caption jokes for ten described crossings) — the caption is half the comedy, and Frankie's comparison lines are the other half.

---

## System 6 — Biscuit Logic (The Most Professional Passenger in Florida)

### The rule
Biscuit is not a hazard, a weapon, or a physics toy. Biscuit is **precious cargo with a dress code**, and the rules are all canon: (1) Biscuit rides the sled, and Len has kept the bow tie dry for an hour — so the game's softest skill is *landing gently with the dog aboard*: landing error is already a bridge telemetry field, and Biscuit is how the player learns to read it. (2) Biscuit is a morale magnet: the finish crowd reacts to the dog, Frankie gives the dog top billing, and Kip — Kip poses for the paper when he wins, but he *slows down* for the dog like everyone else with a soul and a regional sales title. (3) Biscuit is never harmed and never scared: a hard spill means Biscuit shakes off, bow tie askew, deeply unimpressed, and Len's photograph is ruined — the stakes are a dry bow tie and an old man's hour of effort, which turns out to be stakes enough. Nobody has ever played this game and rooted against the bow tie.

### Inputs it combines
The sled and tow model (Biscuit is a rescue-size passenger with a gentleness threshold, not a weight problem) × landing telemetry (error/assist, already in the bridge summary) × the chapel camera (System 5: Biscuit in the frame is the photo Len wants) × Frankie (top billing is a line-eligibility fact: a Biscuit event is almost always meaningful, novel, and relevant) × the finish crowd (the party is the crowd at the finish, and the crowd is there for the dog).

### The 15-second clip
- **0–4s:** Back wall, minute 13. Routes closing. The player takes the dune Len planted — Len is already taking credit — with Biscuit aboard and the guitar under the dog like a mattress.
- **4–9s:** Airborne over the parking lot. The guitar case shifts. Biscuit, without standing up, places one paw on the case. It stops shifting. Frankie says nothing. This is the silence rule working: some moments the call is *no call*.
- **9–13s:** The landing is the softest of the run. The crowd makes the sound crowds make for exactly one animal. Len, at the doors, gets his picture: Biscuit, bow tie dry, arriving like royalty on a sled full of other people's property.
- **13–15s:** June signs the run in. The dog gets a line in the book. The dog's line is better than yours.

### Capture / share
"Biscuit's Manifest" is a collectible album category — the share value is the *combination*: what else was on the sled, which phase, whether the bow tie survived ("Biscuit. Back wall. Carrying: one (1) fragile guitar, one (1) cash box, level. Bow tie: dry."). Auto-highlight triggers on new manifest records and on any chapel photo with Biscuit in frame.

### Cheap-to-test version
**Paper + greybox hybrid:** paper-prototype the manifest joke list first (20 sled combinations × bow tie states — if the combinations on paper aren't funny, no animation saves it). Greybox: a sled passenger with a gentleness meter read off landing error, riding the M1 scenes. One afternoon. Test whether players start landing *softer* unprompted when the passenger is a dog in a bow tie versus a crate of the same weight. The E10+ tone *is* the mechanic here: if testers try to launch the dog, the feedback is the cast's disappointment (Frankie's silence, Len's face), not a punishment screen.

---

## System 7 — The Eye Is a Held Breath (Set Up the Reversal)

### The rule
Canon's clock gives the game something almost no chaos game has: **scheduled calm with a known expiry**. The Eye (minutes 9–11) — the water stays high, the wind quits, sun hits the cloud wall, and across a dead-flat parking lot you can hear the wedding camera wind itself back up. And canon schedules the decision inside it: **before the eye, you Call Your Shot on air** — name a haul and a finish time, put a slice of your style bonus on the line, and Frankie remembers the exact words you used. So the Eye is two minutes of loaded stillness between a public promise and a public reversal. What the player does with it — bank safe at the ramp, stage a ridiculous Back-wall line, rig a deliberate tangle (System 4), line up the chapel shot (System 5) — is the run's thesis statement. Then the Back wall arrives, flags snap seaward, the streets reverse, routes close one by one (D002), and everything the player staged gets *fired back at the pier*. The storm grades the homework.

### Inputs it combines
The four-phase clock (canon table; the forecast service in Plan M2 publishes the back-wall time with percentiles, so veterans can plan to the minute) × Call Your Shot (locked before the eye; safe/measured/aggressive caps at 5/10/15% of style bonus, per the Plan) × Frankie (the eye is where his rare quiet moment lives — a blown forecast earns a thought, not a gag) × Systems 1/2/4 (everything sailing, floating, or tangled is a loaded spring when the reversal hits) × the rebuild choice (between storms, the seawall that redirects the parking lot current or the dune that gives you a clean shot at the balcony — next run's Eye is staged on last run's decision, and somebody local gets to say "I told you so").

### The 15-second clip (the release moment)
- **0–4s:** (Context, from the Tape's lead-in) Eye calm. The player has spent two minutes staging: guitar and cash box on the sled, a rigged tangle of floats as a sail, Biscuit aboard, all of it pointed down the street that carried them inland. Frankie, softly: "I said the water would stop at the diner. In my defense, that's where the diner was."
- **4–7s:** A distant rumble. Flags lift. The floats' blinking syncs up like a countdown. The bow tie ribbon flutters.
- **7–12s:** The Back wall hits. **The street fires.** The staged line doesn't collapse — it *launches*, layer by layer, sail first, sled riding the reversed current at a speed the Surge never offered, through a route that is visibly closing behind them.
- **12–15s:** Gym doors, uphill, last hundred feet. The basket is gone; the ramp is the only door left. They take it. Frankie reads back the player's exact words from the Call Your Shot. Word for word. That's the clip title.

### Capture / share
The Eye is **plannable chaos** — the one moment players can rehearse for, which creates a second clip genre: the setup video ("I have two minutes of calm and a dream"). The Tape auto-records the full Eye plus the release as a single two-act clip and offers a split share: Part 1 "The Plan," Part 2 "The Storm's Opinion." Veterans routing a run around the forecast's back-wall percentile is the game's strategy layer, and it comes free from the Plan's forecast service.

### Cheap-to-test version
**Greybox on the bridge's phase tools:** the Plan's development bridge already supports jump-to-phase via fast-forward. Put a tester at minute 9 with a tow, a sled, and loose salvage, and watch. You are testing one thing, and it is the Plan's own doubt #2 in costume: *do people stage something, or does everyone just bank?* If everyone banks, the fix is canon's own lever — move one pickup closer to the exit fork — not a tutorial, a reward, or a prompt.

---

## System 8 — Frankie Calls It, the Tape Keeps It (Capture Is a Broadcast)

### The rule
There is no generic "clip button," and no invented camera character — canon already employs both halves of the capture system. **Half one is Frankie Vale, AM 880.** His call is the clip's voice track, governed by the Plan's own line rules: he waits for the landing, a line airs only when it is meaningful now AND novel AND relevant, he goes silent on chains, and a skipped bit gets harder to hear again. When Frankie has nothing that clears the bar, the clip runs **uncalled** — water, wind, and the sound of the tow reel, which canon lists as the tight line's whole soundtrack. **Half two is the Tape.** The Plan's deterministic replay (seed + input log, immutable build and bundle) means any moment can be re-rendered after the fact from any angle — the gameplay camera, the chapel's fixed composition, Kip's side of the wake. Kip studies this tape to race you; the player pulls it to share. One button: **request the tape**. What Frankie called becomes the headline; what he didn't stays beautifully raw.

### Inputs it combines
Frankie's evaluation rules (Plan M3: recent history, opinion, urgency delay, silence, skip-adapted thresholds; forecast odds and the station's accuracy record come from the simulated weather) × the deterministic replay stack (seed, input log, state hashes — a shared clip can be *verified* and even re-run as a challenge seed) × the Chaos Score (presentation-side; it proposes, Frankie's rules dispose) × the verb set (Call Your Shot is literally a capture mechanic: it makes Frankie remember your exact words for the payoff clip) × all other systems (Frankie and the Tape are how their collisions get framed and kept).

### The 15-second clip
- **0–3s:** Off-mic, a breath. Then: "—we're back, and so is the water—" as the player's System 4 tangle-parade rounds the stilt houses, floats blinking.
- **3–8s:** Frankie narrates only what's true: "It has signage now. Folks, the sled has acquired signage." The player carves into Kip's wake behind it. "And a local rider has entered the situation. The motor vehicle dispute continues."
- **8–13s:** The tangle hits the chapel aisle at speed. The souvenir camera fires. Frankie doesn't top it. Silence, water, tow reel — then, quietly: "Len. Tell me you got that."
- **13–15s:** The clip card assembles itself: chapel photo as the thumbnail, Frankie's best line as the headline, the station's forecast accuracy in the corner like a sportscaster's record. **Tape saved prompt.**

### Capture / share
This *is* the capture/share design for the whole game, and it solves the three real problems: (1) **Framing** — the Tape re-renders from the best angle after the fact, so clips look directed without the player directing anything, and without a cameraman NPC pathing through a deterministic sim; (2) **Audio** — Frankie's call gives clips a voice track that survives muted *or* unmuted playback (captions burned in, styled as an AM 880 lower-third with the location and his accuracy record as the standing joke); (3) **Consent & friction** — one press on "request the tape," platform share sheet (Xbox network / PC), a plain uncalled version always available, no editing suite required. A shared clip can carry its seed, which makes "run my storm" a shareable challenge — distribution the game gets from its own architecture.

### Cheap-to-test version
**Replay + VO scratch:** the Plan's M3 already uses placeholder local VO for Frankie and judges tone at the milestone. Take one recorded greybox run, render it twice from the Tape — plain, and with a scratch Frankie call recorded on a phone over the footage, observing the line rules (wait for landings, say less). Show testers both. This is a pure A/B watchability test and it decides the VO budget: if the called version doesn't clearly win, ship the Tape plain and spend the money on Systems 1–7.

---

## Why Systems Beat Scripted Set Pieces — In This Game, Specifically

1. **A hurricane cannot be scripted honestly, and this one's a clock.** The fantasy is "the storm does what it wants, on a schedule nobody controls." A set piece where the same roof peels at the same trigger teaches players the storm is a ride. The four-phase clock with a reversal teaches them the storm is *weather with a deadline* — and weather is the one co-star who never runs out of new material, never needs a patch to add a scene, and trends again every hurricane season in real life, when the game's clips resurface on their own.
2. **The audience for clips is bigger than the audience for the game, and they can smell a script.** A viewer who has seen the set piece once scrolls past the fiftieth identical upload. A viewer who has seen fifty *different* tow-tangles stops on the fifty-first, because the name is new. Systems manufacture *variants*; set pieces manufacture *copies*.
3. **Cost curves point opposite directions.** A set piece costs full price and is consumed in 20 seconds, once, per player. A rule costs once and pays out for the life of the game, on every street, in every phase, including in combinations the team never tested and could never have afforded to author. Eight systems above give, conservatively, dozens of pairwise collisions and a long tail of three-way ones — that is the entire content strategy.
4. **Florida Man is a systems output, not a character.** The cultural joke the game is built on — cheerful, unbothered, wildly overconfident people treating a hurricane as a social occasion — cannot be written line by line. It *emerges* the moment Kip studies your tape and one-ups you at airboat scale, Len takes credit for a dune, Walt charges the water a toll, and the whole town competes for a photograph of a dog. Script the lines and it's a cartoon *about* Florida. Build the rules and players will generate truer Florida Man headlines than the writers' room, and put their own name on them.
5. **Failure is content here.** In a scripted game, physics breaking is a bug report. In Hurricane Party, a tangle acquiring signage, a cash box arriving *level*, a guitar finishing a wedding without its rider — that's the clip, the review quote, and the store-page GIF. Systems turn the QA long tail into the marketing department. Canon agrees: the best picture should be one the designer didn't think of.

**The discipline that makes it work:** none of these systems may ever *require* a clip to happen. No quests that say "get filmed doing X," no rewards gated on virality, no Frankie line that fires because a quota needed filling — his own rules (meaningful, novel, relevant, or silence) are the guardrail. The moment the game asks for the moment, the moment stops being found — and found, not made, is the whole product.

---

## Build Order (if only three survive the cut)

1. **System 8's plumbing without the voice** — the Tape (deterministic replay) + event journal + Chaos Score + auto-highlight. The Plan builds most of this anyway; nothing else matters if the moment can't be kept.
2. **System 1 (Sail Rating)** — the smallest rule with the largest blast radius; it feeds 2, 4, and 7, and its mascot is already on the town's billboard.
3. **System 3 (The Florida Ripple)** — the Frankie-and-cast layer that turns physics clips into *people* clips, and people are what get shared. Its trigger rides on Kip's existing tape-study behaviour.

Then 7 (The Eye), 5 (Chapel Camera — canon's own first experiment), 4 (Tow-Tangle), 2 (Flood Roads — largely the Plan's M2), 6 (Biscuit Logic) — in that order, each one multiplying the ones before it.

---

*End of proposal. All systems E10+ by construction, per canon: slapstick, cartoon recovery, an unharmed dog in a dry bow tie, no alcohol, no gore, no gambling beyond a slice of style bonus, peril that is always a shrinking chance to cash in. Bold on physics, conservative on harm — that's the rating and, not coincidentally, the comedy.*
