# HURRICANE PARTY · Creative Review 01

**Reviewer:** Kess, creative director / independent design partner
**Subject:** kingmadellc/hurricaneparty at 0e760fee (2026-12-12)
**Material read in full:** Design/HURRICANE-PARTY-Canon.md (draft 02), Design/Plan.md (approval plan 01), Design/Reuse-Map.md, Design/Tools.md, Factory/FACTORY.md, Factory/cards/M0-001 to M0-003, Factory/budgets.json, Factory/telemetry.v0.json, Factory/scenario.json, Art/ASSET_LEDGER.md, DECISIONS.md (D001 to D004), AGENTS.md, progress.md, README.md, Review/builder (M0, Planning, Lessons, Calibration), Review/reviewer (M0-001, Planning, Recheck), Factory/roles (sampled; they are boilerplate stubs whose substance is the table in FACTORY.md).
**Not read line by line:** the Factory Python fixture code (run.py, runner.py, evaluate.py, baseline.py, tests), Tools/probe.cpp, Tools/blender_export.py, and the Source/ C++ shell. Those are engineering fixture code with no design content; FloodProbe.h and HurricaneParty.cpp are stubs. If any design intent hides in them, it is not documented anywhere, which is itself a finding.

---

## Verdict up front

The canon is the best thing in this repo by a wide margin, and it is not close. Draft 02 (DECISIONS D003, D004) is funny, specific, and playable on the page. "Give the player a terrible idea" is a real design pillar. The chapel camera, Kip, Frankie Vale, and the eye of the storm are keepers.

The plan wrapped around that canon is a different story. Plan 01 spends 20 to 32 person-days (M0) building an ML-lab-grade verification factory before anyone is allowed to touch a board, budgets 125 to 203 person-days total, and contains exactly one sentence where fun is allowed to veto anything: "Owner must explicitly call it fun before M2." One sentence, no fallback, no second opinion, no definition of what happens if the answer is no.

So the honest summary: **the game design is ahead of the production design, and the production design is quietly strangling the game design.** The factory exists to make claims reproducible. Comedy is not reproducible. The parts of this game that will make it famous (a dog in a bow tie beating an airboat, a wedding photo of a guitar finishing alone) are precisely the parts the factory cannot measure, and the plan's own Reuse-Map admits it: "Fun, comfort and demand: require human judgment." Then the plan schedules almost no human judgment.

What follows is section by section, then a ranked list of what to change, cheapest tests first.

---

## 1. Core gameplay loop

**What the loop is (Canon, "The local economy"; Plan M3):** ride a homemade surf-wake board through a flooding town on a 15-minute storm clock (outer bands, surge, eye, back wall), hook salvage (light, heavy, fragile), tow it on a sled, chain tricks to multiply what you bank, extract at the shelter ramp or a scheduled helicopter basket before the books close at minute 15. Bail and the haul scatters, the multiplier breaks, and you race Kip to recover your own stuff.

**What's tight:**

- The storm clock is the game. Four phases, and the back wall literally reverses the town's currents so the level plays backwards under time pressure (DECISIONS D002, progressive closure instead of instant closure, is the right call). That is a genuinely original structure. Nobody else has "the map flips and fires you back at the pier."
- Greed is physical. Every extra pound changes the turn (quadratic drag, effective mass, Plan M3). "I can make that if I drop the cash box" is a decision you feel in your hands, not a menu. This is the loop's best idea.
- The eye. A real stretch of quiet at minute 9 to 11 where the wind quits and you can see how much trouble you could still get into. Most chaos games never shut up. This one breathes, and the breath is where Call Your Shot lives.

**What's slack:**

- **Banking is too binary, and binary punishment reads as theft, not comedy.** Crash: haul scatters AND multiplier breaks AND Kip starts taking your things. That is three punishments for one mistake, stacked at the exact moment the player is most frustrated. The canon says "a spectacular wipeout ends with a sputtering rider, a floating yard sale and a chance to steal it all back," which is the right instinct, but the plan's M3 language is pure loss: "crash resets it, unbanked cargo expires." Fix: partial credit with comedy. Banked style decays instead of zeroing. Scattered cargo gets a 20-second "yard sale" grace period where only you can grab it before Kip is allowed to touch it, so the recovery race starts as a scramble, not a mugging. Test this before any tuning pass; it changes how every crash in the game feels.
- **The cargo taxonomy is three adjectives deep.** Light foam blank, heavy cash box, fragile guitar. That is a fine first storm (Canon says so itself) and a starvation diet for a season. There is no volatile cargo (a propane tank that must not be slammed, E10+ safe as a "soda keg" that fizzes), no living cargo with opinions (Biscuit is a passenger, not cargo, and that distinction is wasted, see section 3), no cargo that changes the water (an inflatable flamingo that acts as a sail), no cargo that other systems want (Frankie's transmitter, which he will pay style to recover mid-run). Cargo is the content pipeline of this game and it currently has three entries.
- **Tricks are a multiplier, not a language.** Plan M1 has carve, pump, bite/grind, pop, rotation, grab. Fine inputs. But tricks only multiply banked value; they never solve problems. In Tony Hawk, tricks are score. In this game they should also be tools: a grind that sheds tow weight for two seconds, a grab that stabilizes fragile cargo, a spin that shakes off debris. If tricks are only arithmetic, players will find the one safe rotation and spam it for 15 minutes.
- **The first 60 seconds are unplanned as an experience.** M1 spawns you "moving toward a diagonal wake with the gym visible." That is a test scene, not an opening. The canon's opening is jumping the honeymoon balcony because an airboat ran you up the stairs. The plan's opening is a handling fixture. The first time a player touches this game should be the canon's version, scripted as a playable cold open, even in greybox.

**What's missing entirely:**

- No failure state that is fun to watch. You bail, you scatter, you re-race. There is no equivalent of a photo finish loss, no "Kip banks your guitar and you watch him pose with it" as a designed outcome with its own rewards (it is in the canon as a joke; make it a system: losing to Kip unlocks his brochure, which is a real item, see section 4).
- No player agency over the storm itself. You read the forecast; you never bet on changing anything, seed anything, or pick which district floods first. The daily seed picks for you. One choice per run ("pick the seawall or the dune," between storms) is the entire strategic layer outside the ride. Thin. See section 6.

---

## 2. World building

**Does Palmetto Key earn its keep? Mostly yes in the canon, mostly no in the plan.**

The canon's Space Coast specificity is excellent and rare: watching a rocket go up from the parking lot of a business that sells live shrimp, does divorces, and has a pretty good Cuban sandwich. That one sentence does more world building than most games' entire lore bibles. The town spent its tourism budget on a giant inflatable flamingo, it got loose in April, they still pay for the billboard. That is Florida writing with the bark on.

But look at what the plan actually builds: "one 1 km² district" of beach road, motels, a surf shop, a strip mall, stilt houses, a water tower, a gym on a ridge. Strip the names off and that is any coastal town in any game. The plan's geography (Canon, "The island runs both ways") is a drainage diagram: pier, road, lot drains through bait shop, canal, ridge. Functional, readable, and generic. The specificity lives in the writing and dies in the level list.

**Three specific misses:**

1. **There is a rocket launch pad across the lagoon and no launch in the game.** The launch tower "marks west" in the canon and then does nothing. A launch during the eye, when the wind quits and the sun hits the cloud wall, is the single most obvious set piece this setting owns: the whole town stops, Frankie goes quiet for once, the water goes flat and reflects it, and your Call Your Shot window closes as the rumble arrives. It costs one scripted event and a skybox swap in greybox to test whether players remember it. If they do not talk about the launch afterward, cut it. They will talk about it.
2. **The loose inflatable flamingo is a mascot looking for a job.** A giant inflatable flamingo that got loose in April should be in the water in June: a drifting, rideable, sail-like landmark that moves with the currents, shows up in the back wall as a boss-grade obstacle, and can be hooked and towed for the single dumbest extraction in the game. Right now it is backstory. Backstory does not clip.
3. **Real NOAA data is a liability dressed as a feature.** Plan M2 builds an elaborate pipeline: fixed NOAA origins, 32,000-byte caps, stale-data rejection, forecast cones with 10th to 90th percentiles, Brier scores against frozen climatology, 72 to 88% coverage requirements on 200 unseen storms. That is a weather service, not a game system. Players will never know or care whether Frankie's forecast was calibrated. What players will remember is Frankie being confidently, specifically wrong ("I said the water would stop at the diner. In my defense, that's where the diner was"). The forecast should be a comedy and decision system (three readable scenarios, one of which Frankie is emotionally invested in), not a meteorology exam. Keep the real observations if they are cheap, but demote the calibration gates from milestone acceptance criteria to a nice-to-have. Nobody ever bought a game because its prediction intervals were honest.

**Also absent:** any art direction document. Plan M4 references Art/Reference/ for 4K still comparisons; that folder does not exist in the repo. Art/ contains one ledger with one row (a one-metre Blender marker, "excluded from shipping"). For a game whose entire pitch is visual spectacle, there is currently no visual target at all. Four lighting keys are promised in M4, which is 32 to 52 person-days in. That is too late to discover the game looks like a drainage simulator.

---

## 3. Memorable characters

The cast table (Canon, "Eight people with excellent reasons to call the station") is well written. It is also, structurally, eight quest dispensers with one joke each. Only three characters have loops:

- **June Henderson** is the best character in the game and the canon knows it: scorekeeper, bus driver, coach from the sled, party to a running legal dispute about whether a person on a board counts as a motor vehicle. She wants the outside line "where the cameras are." She is the only resident who plays the game with you. More June. June should be the season's spine, not one of eight.
- **Kip (Recovery Partners)** is a great rival design: he studies your tape, he is the only person who takes your riding seriously, his wake is a tool you can exploit, and "the joke gets better when Kip wins." That last line is the most sophisticated design instinct in the repo. Protect it.
- **Frankie Vale (AM 880)** is the voice of the game and the riskiest system in it (see section 4). His four sample lines are all good. "Half the island owes Frankie money. The other half is on hold" is a character in two sentences.

**Wallpaper:** Jo, Paz, Walt, Nia, Kit, Len, Sol. Each has a want, a cargo, and a one-line return ("Reopens the shop." "Builds tow fittings. Calls the first one the Hernia."). After their first storm, the canon offers "the rest of the requests and business returns give the season somewhere to go," which is a hope, not a design. There is no relationship system, no character who changes, no one who can be disappointed in you, and the Reuse-Map explicitly cut Sycamore's "households remember help" down to almost nothing because "full household simulation exceeds one choice." Fair scope call, wrong conclusion: you do not need simulation, you need memory. Three flags per character (helped, snubbed, showed off in front of) and two lines each per flag is a weekend of writing and makes the town feel alive across a season.

**Biscuit is the breakout star and the design treats him as luggage.** A dog in a bow tie, whose owner has been holding the bow tie dry for an hour, who can get "top billing" in the wedding photo, is the most merchandisable, cosplayable, clip-friendly asset in this entire project. Biscuit should have: his own trick (he leans into turns; a well-timed lean is a real mechanic), his own photo scoring (the chapel camera already loves him), and a season arc (Len wants one decent picture; the final storm's photo is the game's emotional ending). If any character gets a plush toy, it is Biscuit. Design him like it.

**The player character is a blank.** "You're a local with a homemade surf-wake hybrid, a tow hook and a running argument with June Henderson." That is a premise, not a person. No name, no look, no customization plan anywhere in the repo. For a game about vanity ("You want everybody at the gym to see you come in"), the absence of any rider identity, outfit, or board cosmetics system is a hole. Jo "signs every board on the bottom so the fans can read it" is a cosmetics hook sitting unused.

---

## 4. Emergent comedy, and the merchant problem

**First, the blunt part: there is no merchant in this game.** No shop, no vendor, no prices, no haggling, no buying or selling. The "local economy" in the canon is salvage weights and a multiplier. Walt "charges boats a toll" as background flavor. For a game set in a town of small businesses, built on comedy about dubious commerce (Recovery Partners' gold vinyl wrap, Kip buying the station's entire ad inventory, a bait shop that also does divorces), the absence of anyone who sells you anything is the single biggest missed opportunity in the repo. Merchant comedy is not a garnish for this game; the setting is begging for it.

**Proposed: the Storm Market.** Between storms, three vendors, three comedic engines:

- **Jo's Surf Shop (the honest merchant).** Sells boards, tow fittings, and wax with straight prices and genuine pride. Her comedy is sincerity in a town of hustlers. She signs every board. Boards from Jo are the cosmetic progression (section 6).
- **Kip's Recovery Partners Buy-Back Desk (the villain merchant).** Kip will buy your unbanked salvage at a insulting discount, sell you back your own lost guitar at a markup, and rent you the brochure. Every price he quotes is a joke with a number in it, and his prices react to the rivalry: beat him three storms running and his buy-back rate gets worse out of spite, which Frankie reports on air. This turns Kip from a race opponent into an economic one, and every transaction is a comedy beat that costs one dialogue table.
- **Frankie's Ad Inventory Fire Sale (the chaos merchant).** Frankie sells sponsorship: pay style points to put your name on the water tower, the gym sign, or Kip's own airboat (he bought the ad inventory; he can resell the space on Kip's boat and Kip cannot stop him, which Kip mentions, bitterly, on the record). Sponsorships are visible in replays and photos. This is the shareability economy: players will pay to deface the rival's boat, and every clip with that boat in it becomes advertising for the game.

**Where the laughs already come from (and their risk):** Frankie's reactive commentary system (Plan M3) is well specified: meaningful AND novel AND relevant, silence during flow, suppression reasons logged, "zero new host lines during flow across 50 seeds." That discipline is correct and it will still fail in the specific way all commentary systems fail: repetition by hour three. The plan's defense is a novelty gate. The real defense is volume and specificity, and volume is a writing budget line that appears nowhere in Plan 01's estimates. M3 gives Frankie zero dedicated writing days; he is inside "6 to 10 host and Zen" shared with banking and rebuild work. **The funniest system in the game has no writer on the schedule.** Fix that before M3, or Frankie ships as 40 lines and a suppression log.

**The determinism tension nobody has named:** the plan's crown jewel is a 120 Hz fixed-point deterministic simulation with per-tick state hashes (Plan, Architecture). Determinism is chosen for replay integrity and factory verification. But spectacular slapstick physics, the ragdoll tumble, the cargo that bounces off a roof into a pool into the sled, is what clips. A quantized, tie-broken, integer-timer world can be funny on purpose; it struggles to be funny by accident. The plan already separates simulation from presentation (read-only bridge, UE presentation layer). Exploit that split deliberately: keep the authoritative core deterministic, and give the presentation layer a licensed chaos budget: non-authoritative debris, floppy secondary motion, cargo bounce exaggeration, and camera shake that never feed back into state. Comedy layer on, hashes intact. If nobody designs that layer, the factory will optimize it away, because to the factory it looks like noise. It is not noise. It is the product.

**Other concrete comedy systems to prototype cheaply:**

- **The Wedding Photo Album.** The chapel camera fires for anything crossing the aisle. Make every photo a kept artifact: scored, captioned by Frankie, saved to an album, shareable. Photos are the game's natural social object and they cost a fixed camera and a frame overlay.
- **Frankie's Accuracy Record as a running gag with teeth.** The station's forecast record is displayed in the shelter between storms, and it is terrible, and Frankie has an excuse for every entry. When his forecast is right, he is insufferable for exactly one storm. This is the NOAA pipeline's only player-facing use worth keeping.
- **Municipal feud escalation.** The motor vehicle dispute (you vs. June vs. the town) should escalate across the season: a hearing, a sign, a traffic circle naming rights. The canon already jokes about "the naming rights to a traffic circle." Make it a season-long runner with a payoff.

---

## 5. Viral gameplay moments

Designed moments, each described as the 15-second clip. All E10+ safe. All buildable from systems already in the canon or plan unless noted.

1. **"Top Billing."** You cut across Kip's bow, his wake launches the whole sled through the chapel arch, and the souvenir camera fires: Biscuit, bow tie perfect, mid-air, centered in the wedding arch, you upside down in the corner of the frame. Photo auto-captioned by Frankie. This is the canon's own set piece; it is the game's box shot and its first trailer beat.
2. **"The Guitar Finishes Alone."** You miss the balcony, the fragile guitar lands clean on the far side, and the camera fires as it crosses the aisle without you. Already in the canon as a joke. Ship it as a scored outcome class ("Solo Finish") so players hunt it on purpose.
3. **"Eye of the Launch."** The wind dies at minute 9. Across the flat water, a rocket lifts off. Frankie stops mid-sentence. For five seconds the only sound is the rumble arriving late. Then your Call Your Shot window opens. Awe clips share as well as comedy clips, and this one is unmistakably this game and no other.
4. **"Flamingo Down."** The town's loose giant inflatable flamingo, now a drifting sail, catches the back-wall wind and comes down the main street at speed. You hook it. Towing a 20-foot flamingo through the reversed town while it pulls you sideways is a physics clip that writes its own caption.
5. **"June by a Nose."** You Call Your Shot, name the haul and the time, and June, riding your own sled as a passenger, beats your declared time because her coaching line was better than your riding. Frankie: "June Henderson by a nose. The motor vehicle dispute continues." Player-created stakes, NPC punchline.
6. **"Kip Delivers Your Guitar."** You lose the guitar to Kip. He banks it at the gym, poses for the paper, and hands Kit a glossy brochure offering to rent it back. The loss cutscene is 10 seconds and players will post it more than their wins, because it happened to them.
7. **"Worst Wedding Picture."** Zen mode, clock off, a kid and an adult trading the controller (the canon's own couch pitch) competing to produce the worst chapel photo: most cargo, worst composition, dog facing backwards. A scoring rubric for badness (tilt, obstruction, missing rider) turns a toy into a party game.
8. **"Drop the Cash Box."** Back wall, 40 seconds left, Walt's cash box on the sled, the exit fork ahead, Frankie doing the math out loud. You either drop it live on camera or eat the wipeout at the ramp in front of the whole gym crowd. The clip is the decision, not the crash.
9. **"Basket Basket."** The scheduled helicopter basket is leaving in 10 seconds and you are 200 metres out with a full sled. A last-second hook toss that lands cargo in the basket as it lifts is this game's buzzer beater, and the gym crowd plus the basketball buzzer (canon) are already there to sell it.
10. **"Sponsored by You."** Kip rounds the corner in his gold airboat with your name, bought from Frankie, plastered across the hull. He has not noticed yet. Frankie notices. (Depends on the Storm Market, section 4.)

Moments 1, 2, 6, 8, and 9 need no new systems, only scoring, captions, and a kept photo or replay. That is deliberate: the cheapest virality in this design is recognizing and framing what the physics already does.

---

## 6. Progression: why a player comes back on day 30

Current answer, from the repo: a daily seed (Plan M2), forecast mastery, Call Your Shot stakes capped at 5/10/15% of style bonus, difficulty settings (Chill, Normal, Intense, Crunch), Zen, and one mutually exclusive rebuild choice per storm ("pick the seawall that redirects the parking lot current or the dune that gives you a clean shot at the balcony," Plan M3: "Persist one mutually exclusive rebuild").

That is a day-7 answer. By day 30 a player has seen every cargo, heard Frankie's rotation twice over, and made the seawall-or-dune choice enough times that it is a coin flip. The season has "somewhere to go" (Canon) the way a hallway has somewhere to go.

**What's missing, in order of damage:**

- **No town to grow.** One rebuild per storm, binary, is the entire meta-game, in a game whose fantasy is "this ridiculous town is mine." The rebuild should be a visible town: the pie sign returns to Nia's diner and her porch becomes a judges' stand; Paz's tow fittings change what you can hook; the dune Len plants grows across the season and he takes more credit each time. Each return should be visible from the water on the next run. Players come back to see their town.
- **No board or rider identity.** No quiver, no cosmetics, no outfits, nothing to earn that other players can see in a photo. Jo's signed boards are the seed of it. A board signed by Jo, then re-signed after your first balcony clear, is a trophy with a story. Day 30 players are playing for identity, not points.
- **No rival arc.** Kip studies tape and then nothing changes. A season of Kip should escalate: he learns your favorite line (the plan's rival "selects nearest reachable high-value cargo, repaths, yields to a wake" is one behavior forever), he gets a second boat, he hires Frankie's ad time against you. The rivalry is the narrative engine and it is currently a single gear.
- **No collection.** The photo album (section 4) doubles as the collection system: every resident in a chapel photo, every cargo delivered, Biscuit in a bow tie at every flood stage. Collections are cheap, legible, day-30 fuel.
- **Forecast mastery is real but invisible.** If the daily seed and forecast reading are the skill ceiling, show the skill: a season forecast record for the player next to Frankie's terrible one. Beating Frankie's accuracy across a season is a brag with a face on it.

Call Your Shot is the best progression idea in the repo and it is under-built: capped at 15% of style bonus only, "never principal," with a quarter-Kelly recommendation in Plan M3. Two problems. First, the cap makes the bet toothless; the drama of calling your shot is proportional to what you can lose. Second, and this needs saying plainly: **a Kelly criterion does not belong in an E10+ game.** It is gambling mathematics imported from the prediction-market projects in the Reuse-Map (openclaw-prediction-stack, prediction-market-analyst), and even framed as style points it teaches staking behavior to a 10-year-old audience and invites platform and ratings scrutiny the game does not need. Keep Call Your Shot, kill the Kelly framing entirely, and restructure the stake as reputation: call it and Frankie broadcasts it; make it and the town remembers; miss and you owe the town a favor (a forced cargo run next storm, chosen by whoever you wronged). Reputation stakes are funnier, safer, and more Florida than fractional betting.

---

## 7. Multiplayer potential

The plan's position: "Single player first" (Plan 01), multiplayer deferred to M6 as "later evaluate 1–4 rider replication, PlayFab groups and commissioner-issued Crew League invites." That deferral is defensible. Shipping no multiplayer thinking at all is not, because two of the best modes are nearly free and one architectural fact cuts in your favor.

**The asset nobody has priced: the simulation is deterministic.** Seed plus input log reproduces a run exactly (Plan, Architecture). That is lockstep-friendly, replay-friendly, and ghost-friendly. The factory built a multiplayer asset while trying to build a testing asset.

**Modes ranked by fit-to-cost:**

1. **Asynchronous photo and line competitions (cheapest, do first).** Same daily seed, same storm: compete on chapel photo score, worst wedding picture, fastest guitar solo finish. Deterministic replays make verification trivial and cheating hard. No netcode. This is also the Crew League's natural form; the league-slack-games reuse note (commissioner invitations) fits here, not in real-time play.
2. **Couch pass-and-play (already in the canon, undesigned in the plan).** "A kid and an adult can trade the controller and compete for the worst wedding picture." That sentence is a mode. Formalize it: alternating storms, shared town, Frankie keeps a family leaderboard and is biased. Zero networking, high household value, exactly the E10+ couch pitch the canon wants.
3. **Couch co-op sled (one new verb).** Two riders, one board team: player one drives, player two works the hook and the lean (and Biscuit). The sled already exists as a system; a second input mapping is the whole cost. Co-op extraction with a shared multiplier is the mode streamers will pick because failure is shared and funnier.
4. **Real-time versus (defer, but design the seam now).** 2 to 4 riders, one storm, Kip as a shared menace. The tick-addressed command architecture ("accept tick-addressed commands for future server authority") already anticipates it. Do not build it in the slice; do not let M1 to M3 make decisions that foreclose it, and write the mode's one-page design now while it is cheap.

**What to avoid:** elimination modes and battle-royale framing. The Reuse-Map already rejected deadline's "maze and elimination" for disrupting free riding. Correct. This game's multiplayer soul is shared spectacle, not last-man-standing.

---

## 8. Commercial hook

**One-sentence pitch (use this, it is better than anything in the repo, because the repo does not have one):**

> Everyone else evacuated. You brought a board. Race a hurricane through a flooding Florida town, tow your neighbors' most ridiculous possessions to safety, and try to look good doing it, because the whole town is watching and the radio guy is keeping score.

The canon's tagline, "Everyone else evacuated. You brought a board," is the marketing. It should be on the box, the store page, and the trailer's first frame. It currently appears once, in a design doc.

**The box art moment:** the chapel shot. Rider and sled mid-air through the wedding arch, guitar tumbling, Biscuit in a bow tie dead center and perfectly composed, airboat wake below, the gym crowd in the distance, a rocket on the pad across the lagoon. Every system in the game is in that frame: physics, rival, cargo, dog, town, spectacle. If the cover is anything else, it is wrong.

**Why this sells, honestly:**

- The genre slot is open. Tony Hawk is nostalgia, SSX is dormant, and nobody owns "physics comedy extraction." The closest cultural reference points (Goat Simulator's chaos, Human Fall Flat's slapstick, PowerWash Simulator's oddly specific job satisfaction) all proved that specific, funny, physical games travel.
- Florida is a meme engine with a built-in audience, and the canon writes it with affection instead of contempt, which is the difference between going viral in Florida and getting ratioed by it.
- E10+ with adult-readable humor (vanity, dubious business deals, petty municipal feuds, per the canon's own "How far to push it") is the Pixar slot: kids play it, parents quote it, both post it.
- Game Pass fit: a 15-minute storm is a perfect trial-and-stay unit, and the daily seed gives the service its "one more run" hook.

**The honesty paragraph.** The brief says AAA ambition. The plan says 125 to 203 person-days for a small experienced team, one district, one storm, single player. Those two statements cannot both describe the same product. This is a superb AA indie with a AAA-grade premise, and it will be hurt, in reviews and in pitch rooms, by claiming otherwise. The commercial move is to own the scope: one perfect town, one perfect storm, endlessly replayable, priced and pitched like the focused comedy-physics game it is. Ambition should live in the density of the simulation and the writing, not in the label.

**Also missing commercially:** no monetization model anywhere in the repo (premium? Game Pass day one? cosmetics?), no soundtrack or music plan beyond MetaSound layering and a karaoke joke (a Florida game with no music identity is leaving culture on the table; Kit Lane and his double-neck guitar are a soundtrack hook waiting to be used), and no streamer or creator strategy despite a design that is obviously built for clips.

---

## 9. Ranked recommendations

Ranked by expected player impact divided by implementation cost. Every item names its cheap test. "Cost" assumes the plan's own person-day scale.

### Tier 1 · High impact, low cost (do these before M2)

**R1. Rebalance the factory-to-fun ratio, formally.**
Impact: existential. Cost: one decision.
M0 is 20 to 32 person-days of pipeline before M1's ten seconds of board feel, and the only fun gate in 125 to 203 person-days is one sentence at the end of M1. Add a standing rule: every milestone closes with an owner fun verdict AND a five-player naive session, and a failed fun verdict has the same stop authority as a failed hash check. Cheap test: none needed; it is a governance change. The risk it kills is building a perfect factory for a game nobody wants to ride.

**R2. Write the merchant layer (the Storm Market) into canon draft 03.**
Impact: very high (new comedy engine, new progression sink, new clip source). Cost: writing only at this stage; three dialogue tables and a price table when built.
Jo (honest), Kip's Buy-Back Desk (villain), Frankie's Ad Fire Sale (chaos). See section 4. Cheap test: paper prototype. Run the buy-back desk as a tabletop negotiation in a playtest debrief, Kip played by a facilitator with the price table. If players do not laugh and do not haggle, the writing is wrong, not the idea.

**R3. Kill the Kelly criterion and all betting language; rebuild Call Your Shot on reputation stakes.**
Impact: high (ratings safety plus better drama). Cost: one plan edit, one design session.
Quarter-Kelly in an E10+ game (Plan M3) is a ratings and platform risk imported from prediction-market reuse projects, and the Plan's own risk register already worries about "financial language." Replace stake math with reputation consequences: Frankie broadcasts the call, the town remembers, a miss creates a favor owed. Cheap test: wording pass on the M3 section plus one parent-and-kid comprehension check ("what did you just bet?") to confirm no gambling read.

**R4. Make the chapel photo a kept, scored, shareable artifact, with an album.**
Impact: high (the game's social object and collection backbone). Cost: low; the camera, fixed composition, and scoring hooks are already pitched in the canon, and M1 already builds scenes.
Cheap test: the canon's own greybox: arch, ramp, fixed replay angle. Watch whether a player who made the easy exit turns around for another shot. That test is already written in the canon. Run it first, before the full M1 scene suite, because its result should shape M1's priorities.

**R5. Add the cosmetic chaos layer to the architecture, in writing, now.**
Impact: high (this is where accidental comedy lives). Cost: one architecture paragraph in Plan 01 plus a presentation-layer budget line.
Deterministic core stays authoritative; debris, floppy secondary motion, and bounce exaggeration live in presentation and never touch state. Cheap test: in the M1 greybox, add one non-authoritative floppy cargo (a pool noodle on a rope) and ask playtesters which run was funnier, identical inputs, chaos on or off.

**R6. Promote Biscuit to co-star, with a mechanic.**
Impact: high (mascot, merch, clips). Cost: low; one lean input mapped to an existing axis, photo scoring weight, a three-beat season arc in writing.
Cheap test: in any sled greybox session, give the passenger a lean that affects the turn and watch whether players start timing leans without being told it scores.

**R7. Put a writer on Frankie, as a named schedule line in M3.**
Impact: high (the voice of the game). Cost: real but small; a part-time comedy writer for M3 beats a full-time engineer-week spent tuning suppression thresholds for 40 lines.
Cheap test: table read. Fifty Frankie lines against recorded greybox runs, owner plus two outside listeners, count laughs and repeats. Lines that do not land get cut before VO budget exists.

### Tier 2 · High impact, medium cost (design now, build in M2/M3)

**R8. The eye-of-the-storm rocket launch.**
Impact: high (signature set piece, awe clips, store-page screenshot). Cost: medium; one scripted event, skybox and audio pass, no new systems.
Cheap test: greybox trigger at eye onset with a placeholder column of light and a delayed rumble; ask session players afterward to describe the run. If the launch is not in their first three memories, cut it.

**R9. The loose flamingo as a roaming physics landmark and towable sail.**
Impact: high (visual identity, emergent routes, back-wall boss energy). Cost: medium; one hero physics prop with sail behavior on existing tow and current systems.
Cheap test: one inflatable-shaped capsule with exaggerated wind response in the M2 island greybox; measure how often players detour for it unprompted.

**R10. Town-that-grows progression: visible returns, three-flag character memory, Jo's signed board quiver.**
Impact: high (the day-30 answer). Cost: medium; flag system plus incremental art states on existing buildings, spread across M3 and M4.
Cheap test: paper season map. Lay out six storms of returns on a printed town map, ask testers to point at what they would come back for. If they point at numbers instead of places, the fantasy is wrong.

**R11. Kip's season arc: he learns your favorite line.**
Impact: medium-high (rival depth, replay variety). Cost: medium; rival policy variants keyed to player route history, which the deterministic replay system already records.
Cheap test: in M3 rival testing, hand-tune one Kip variant that prefers the player's most-used channel and ask returning players if he felt smarter.

**R12. Formalize couch modes: pass-and-play photo contests and co-op sled.**
Impact: medium-high (household reach, streamer value). Cost: medium-low; second input mapping and a scoring rubric, no netcode.
Cheap test: worst-wedding-picture contest run manually on greybox captures with a printed rubric, two players alternating. If the room does not shout, the rubric is wrong.

### Tier 3 · Worth doing, later or cheaper than they look

**R13. Demote NOAA calibration from acceptance gate to flavor.**
Impact: medium (frees M2 days for the island). Cost: negative; it saves time.
Keep real observations feeding Frankie's confidence; cut the 200-storm coverage requirements from milestone gates. The player-facing forecast becomes three readable scenarios. Cheap test: show five players a percentile cone and a three-scenario card; ask each what they would do differently. Keep whichever changes behavior.

**R14. An art target before M4: four stills, one per storm phase.**
Impact: medium (prevents the drainage-simulator look). Cost: low; concept and lighting work pulled forward from M4's own budget.
Cheap test: the stills themselves, reviewed against the canon's tone by the owner plus one outsider. If the surge still does not read as a party, the palette is wrong, not the geometry.

**R15. Async Crew League on daily seeds and photo scores.**
Impact: medium (retention, community). Cost: low-medium; leaderboards on deterministic replays, invites per the league-slack-games reuse note. Defer real-time multiplayer; write its one-page design during M3 so M1 to M3 choices do not foreclose it.
Cheap test: a manual league. Ten players, one week, scores posted in a chat, commissioner-run. If nobody posts a photo by day three, the league fantasy is wrong.

**R16. A music identity: Kit Lane's guitar as the sound of the all-clear, and a licensed-or-original Florida soundtrack plan.**
Impact: medium (culture, trailers, streams). Cost: low at plan stage.
The repo's audio plan is MetaSound layers and haptics cues, all functional, none cultural. Cheap test: cut the first greybox capture to three candidate tracks and ask which one players hum afterward.

### Explicitly do not do

- **Do not add combat or a second rival faction.** M3's "No combat" is correct. Kip is funnier than any enemy.
- **Do not chase the AAA label in pitch material.** See section 8. It invites comparisons the scope cannot win and undersells the density the scope can.
- **Do not let the factory's holdout apparatus grow.** A sealed-eval custodian with canary leak audits (FACTORY.md) is a reasonable pattern for a trading system and an extravagant one for a comedy game at M0. Keep the replay discipline, which is genuinely valuable, and cap the ceremony. Every factory role beyond builder, reviewer, and gatekeeper should have to justify itself against a fun metric each milestone.
- **Do not ship Frankie with a placeholder voice past M3.** The plan allows "placeholder local VO" through M3 testing. Tone is the product here; a flat Frankie in testing teaches the team the wrong lessons about which lines work.

---

## E10+ watchlist (hard constraint checks)

- **Call Your Shot staking language and the quarter-Kelly recommendation (Plan M3):** the one genuine ratings risk in the repo. Fix per R3. The Plan's risk register already flags financial language for child readability; extend that flag from wording to mechanism.
- **Hurricane framing:** the canon's rules are right and must stay hard: invented island, everyone evacuated, no injuries, danger shown through "speed, scale and a rapidly shrinking chance to cash in." Keep real storm names, real disaster footage references, and real Florida tragedies out of marketing entirely. The comedy is that nobody is in danger; the second that wobbles, the tone collapses.
- **Frankie's debts and Kip's business practices:** fine as written (vanity and dubious deals are the canon's stated adult layer). Keep alcohol out of the party framing; the current draft does, and "party" in the title makes this worth one explicit canon line so nobody drifts it later.
- **Real NOAA data:** attribution and no-endorsement are handled in Tools.md. Keep the "no logo or endorsement" rule in any store copy.

---

## What is not in the repo (gaps, stated plainly)

- No merchant, shop, or player-facing economy design of any kind.
- No art direction: Art/Reference/ is referenced by Plan M4 and does not exist; the asset ledger has one non-shipping marker.
- No player character identity, customization, or cosmetics design.
- No monetization or business model document.
- No soundtrack or music identity plan.
- No multiplayer design beyond one deferred M6 sentence, despite the canon's couch pitch.
- No narrative structure past the first storm; the "season" is invoked in Canon and Plan but never outlined.
- Canon draft 01 (the shelter-crew premise replaced per DECISIONS D003) is not in the repo, so the scale of the draft 02 improvement cannot be assessed from the record, only from D003's description.
- No writer, VO, or localization allocation anywhere in the 125 to 203 person-day estimate.
- The Factory Python fixture code, probe, and tests were inventoried but not read line by line for this review; they contain no documented design content.

---

## Closing note to the owner

Draft 02's own creative test is the right one, and it should be printed over the factory door: "What's the wildest thing a player might try here? Give them a way to do it. Then watch what they try instead."

The factory, as designed, is very good at watching hashes. This review's whole argument is that the studio now needs to get equally good at watching faces. The chapel camera test, the flamingo, the launch, the buy-back desk: every one of them is cheap, and every one of them answers the only question that decides whether this game matters, which is not "did the ticks match" but "did the player turn around and go back for another shot."

You decide what's fun. My job is to make sure the fun has somewhere to live when the factory is done measuring. Right now the canon is carrying the plan. Feed the canon.
