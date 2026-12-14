# HURRICANE PARTY · Fun Audit

**Audit type:** Independent design audit — the "no missions, no rewards" test
**Subject:** `kingmadellc/hurricaneparty` (note: the actual slug is all-lowercase, no hyphen), main branch, reviewed 2026-12-12
**Material read in full:** `Design/HURRICANE-PARTY-Canon.md` (draft 02), `Design/Plan.md` (approval plan 01, milestones M0–M6), `Design/Reuse-Map.md`, `Design/Tools.md`, `Factory/FACTORY.md`, `Factory/cards/M0-001.json`–`M0-003.json`, `Factory/budgets.json`, `Factory/scenario.json`, `Factory/telemetry.v0.json`, `Art/ASSET_LEDGER.md`, `DECISIONS.md` (D001–D004), `AGENTS.md`, `README.md`, `progress.md`, `Review/builder/` and `Review/reviewer/` (M0, Planning, Lessons, Recheck, Calibration), `Source/HurricaneParty/FloodProbe.h` and the UE 5.8 project shell, plus the repo's own `CREATIVE-REVIEW.md`.
**Evidence status, stated once and applicable to everything below:** There is no game to play. `README.md` says so itself: "Factory Zero is in progress. This branch contains a headless engineering fixture and an unverified UE 5.8 project shell. There is no playable build yet." The only implemented simulation is `FloodProbe.h` — a 120 Hz point-mass falling toward a rising water line. Every verdict in this audit is therefore a verdict on **documented design**, not on felt play. Where the design is unproven rather than bad, this audit says unproven. Where it is bad on paper, no amount of polish downstream will save it, and this audit says that too.

---

## 1. The method: strip it, then look at what's standing

The audit removes, by fiat:

- The eight residents' requests in the Canon ("Eight people with excellent reasons to call the station") — i.e. the quests. No Jo asking for foam blanks, no Walt and his cash box, no Kit and his guitar, no June calling from a rooftop.
- Banking and everything banking buys: the haul value, the trick multiplier that applies to it, extraction credit, rescue credit.
- **Call Your Shot** (Plan M3) and its stake.
- Style bonus, chain bonuses, score of any kind.
- The between-storm rebuild choice (seawall vs. dune), daily-seed ranked attempts, leaderboards, difficulty-as-content (Chill / Normal / Intense / Crunch), and any unlock, because — notably — the design barely documents unlocks at all.
- Frankie's lines *as a reward for doing things* (he may still talk; the question is whether you'd ride if he were the only payoff).

What is allowed to remain: the board, the water, the town of Palmetto Key, the 15-minute storm clock and its four phases (Canon: Outer bands 0–3, Surge 3–9, Eye 9–11, Back wall 11–15), the tow hook and sled, Kip and his airboat, the physics, the camera, and the player's own curiosity.

This is not a trick test. Every great action game passes it. Tony Hawk passes it in an empty warehouse with no goals. *SSX* passes it on one slope. *Goat Simulator* is almost nothing *but* this test. The question is whether Hurricane Party is a toy you would pick up, or a job you are given reasons to finish.

**Short answer: it is currently a job with an excellent toy buried inside it — and the toy is not the part the plan is building first, measuring, or protecting.**

---

## 2. What is left: three time horizons

### 2.1 The first 5 minutes — *promising, and entirely hypothetical*

Stripped bare, minute zero to five offers:

- **Carve, pump, pop, grind.** Plan M1's proposed bindings: left stick carve, RT pump, LT bite/grind, A release pop, right stick rotation, X grab, B release tow, Y context hook/bank. That is a real skate/surf vocabulary, inherited from the `satellite-surf` work catalogued in `Design/Reuse-Map.md` (SurfHandling, SurfSimulation, SurfWave, SurfRailSpray, SurfWipeoutFX). Wake capture has a genuinely interesting test spec (TS_SurfBreak: 36/36 capture, hold ≥1 s, return without accidental air).
- **A town visibly drowning in real time.** Outer bands: "Sets wash over the road… The convertible's hood just peeks out." Watching a familiar street become a watercourse is a strong first-five-minutes hook, and it needs no quest marker to work.
- **One great set piece, if it is ever built as an opening.** The Canon's Pink Flamingo Motor Lodge: flooded wedding chapel, arch, half-submerged convertible as a ramp to the honeymoon balcony, an automatic souvenir camera that "fires for **anything** crossing the aisle." That is a toy. A player with no objective will still ride at that arch twice.

But here is the blunt part: **none of that is the documented first five minutes.** Plan M1's actual opening is "Spawn moving toward a diagonal wake with the gym visible" — a handling fixture (TS_FlatWater, TS_Current, TS_SurfBreak, TS_GrindRail, TS_BigAir), not an experience. The Canon's cold open — "The first time you jump the balcony of the honeymoon suite at the Pink Flamingo Motor Lodge, it's because an airboat ran you up the stairs" — appears nowhere in the milestone plan as a playable sequence. And the single fun safeguard in 125–203 person-days of plan is one sentence at the end of M1: "**Owner must explicitly call it fun before M2.**" One person, one veto, no definition, no fallback, no naive-player requirement at that gate (the five-rider diagnostic sessions in M1's "Three doubts" are about assistance clarity, tow greed and reversal readability — all comprehension tests, none of them "did a stranger smile").

**Verdict on minute 0–5: the ingredients for a fun first five minutes exist in the Canon and are absent from the plan's build order.** As documented to be *built*, the first five minutes are a physics exam with good haptics research (`Design/Tools.md`'s controller comparison is genuinely thoughtful). Exams are not fun stripped of rewards; they are not fun *with* rewards either.

### 2.2 The fifth hour — *this is where the design dies*

Hour five is roughly twenty storms. Strip the rewards and here is what a player has actually been *doing* for five hours:

- Riding the same 1 km² district (Plan: "Target one 1 km² district, one 15-minute storm") through the same four-phase clock, in the same direction, then back again when D002's progressive closure reverses the currents.
- Interacting with exactly three cargo archetypes, because Plan M3's entire tow test set is "light foam blank, heavy cash box, fragile guitar, single sled and family plus dog." Three weights with adjectives. There is no fourth thing to discover the board can do to the world.
- Performing tricks that, per Plan M3, exist to do exactly one thing: "Chain style applies to every delivered item." Remove delivered items and a rotation, a grab and a grind are **arithmetic with no object**. Nothing in the documented design lets a trick open a route, steady a load, shed weight, splash a spectator, scare a bird, ring a bell, or change anything in the world. A verb that only multiplies a number you have just deleted is not a verb.
- Being chased by exactly one rival behaviour forever: Plan M3 specifies Kip's boat "selects nearest reachable high-value cargo, repaths around obstacles and yields to a wake." One policy. By hour five the player has solved Kip the way you solve a Roomba.
- Listening to Frankie Vale (AM 880) run out. Plan M3's commentary gate — a line must be "meaningful now AND novel AND relevant," with suppression reasons logged and "zero new host lines during flow across 50 seeds" — is an elegant machine for *withholding* lines. It is not a machine for *having enough* lines. No writing allocation appears anywhere in the 125–203 person-day estimate. The funniest system in the game is budgeted as a filter, not as content.

What survives at hour five is real but narrow: the back-wall reversal still recontextualises streets you know ("Streets that carried you inland now fire you back at the pier" is the single best structural idea in the Canon), and Zen mode — "keep a favorite flood stage all afternoon, with the clock and rivals off and an instant ride back after a spill" — is an honest admission that the toy underneath might be the product. But Zen as documented is a *mode toggle on the same content*, not a sandbox with its own toys. An afternoon in Zen with three cargo types, one rival switched off, and no interactive props is an afternoon in a very pretty bathtub.

**Verdict on hour five: without quests and banking, hour five is hour one with the novelty spent.** The design's variety budget is spent almost entirely on things this audit was told to delete — requests, cargo values, shot-calling, rebuild choices — which means the variety was never in the riding.

### 2.3 A second playthrough — *there isn't one, and the design knows it*

Strip the rewards and ask what a second run-through of "the season" even means. The honest answer from the repo:

- The Canon invokes a season ("the rest of the requests and business returns give the season somewhere to go") but no document outlines one. No storm two. No arc.
- The only persistent, run-over-run change documented anywhere is Plan M3's "Persist one mutually exclusive rebuild" — pick the seawall **or** the dune. One binary bit of town state. That is the entire long-term memory of the world, and the Reuse-Map shows this was a deliberate cut: `Sycamore`'s "households remember help and reopen routes" was sampled and rejected because "full household simulation exceeds one choice." The conclusion drawn was *therefore remember almost nothing*. That is the wrong lesson from a correct scope observation.
- The daily seed (Plan M2, from `deadline` via the Reuse-Map) varies weather, and the forecast system varies what you *believe* about the weather. Weather variation on an identical map with identical verbs is a difficulty shuffle, not a second playthrough.
- There is no documented player expression to vary a run with: no rider identity, no board variants with different feel, no cosmetics (Jo "signs every board on the bottom so the fans can read it" — a cosmetics hook the design plants and never picks up), no alternate character, no self-imposed-challenge tooling beyond Call Your Shot, which this audit deleted and which in any case stakes only a capped slice of style bonus.

**Verdict on playthrough two: a second playthrough is a re-run, not a re-play.** Everything that would differ is extrinsic. Intrinsically — new lines to discover, new techniques to master, a town that remembers you, a rival who has adapted to you — the second storm is the first storm wearing a different forecast cone.

---

## 3. Verdicts by pillar

| Pillar | Verdict | One-line reason |
|---|---|---|
| Core loop | **FAIL (as a loop); PASS (as a clock)** | The storm clock is original and strong; the loop hung on it is extraction bookkeeping. |
| Movement / traversal | **CONDITIONAL PASS — the best pillar, still unbuilt** | Wake, current and reversal give water a grammar; between landmarks, water is featureless. |
| Physics / play | **FAIL as documented** | Spectacle is promised in prose and specified nowhere as a system. |
| NPC / world life | **FAIL** | Eight dispensers, one rival policy, one radio filter. The town does not live; it waits. |
| Characters / humour | **PASS on the page, UNPROVEN in play** | The writing is the best thing in the repo; almost none of it is systemic. |
| Progression | **FAIL — and this audit is the proof** | Nearly 100% extrinsic. Delete it and the game thins to a handling demo. |
| Multiplayer | **NOT DESIGNED** | One deferred sentence in M6 and one unbuilt couch joke in the Canon. |

### 3.1 Core loop — FAIL as a loop, PASS as a clock

The documented loop (Canon "The local economy"; Plan M3) is: hook salvage → tow it (mass and quadratic drag change the turn) → chain tricks to multiply → bank at the shelter ramp or a scheduled helicopter basket → repeat until minute 15. Greed-as-physics is a genuinely good idea: "I can make that if I drop the cash box" is a decision felt in the hands.

But notice what the loop's *pleasures* are, once rewards are stripped: all of them are in the **clock**, not the loop. The four phases, the eye's quiet ("Give the player time to feel how far they've come"), and D002's progressive closure turning the town around are temporal design, and they are excellent. The loop itself — acquire, transport, deposit — is a delivery job. Delivery jobs are exactly the genre that needs missions and rewards to survive, because transporting an object from A to B is not inherently pleasurable unless the transport itself keeps inventing problems. This design's transport invents exactly one problem (weight) plus one thief (Kip). That is not enough problems for fifteen minutes, let alone fifteen hours.

### 3.2 Movement / traversal — CONDITIONAL PASS

This is the pillar with real bones. Riding *relative to moving water* — Plan M1's TS_Current tests at −2, 0 and +2 m/s, pumps that beat coasting, held input that cannot accumulate impulses — is a distinct feel hypothesis, not a Tony Hawk reskin. Wake-surfing Kip's airboat ("Let him get ahead on purpose") turns the rival into terrain. Grind, pop and the reversal give the map a second reading on the way back.

Two conditions, both serious:

1. **It is entirely unbuilt and unproven.** M1 is 15–25 person-days of future work guarded by one owner's opinion. The Reuse-Map's riding trace (SurfHandling / SurfSimulation / SurfWave) is evidence the *team's prior project* understood feel; it is not evidence this game has it.
2. **Water is homogeneous; streets are not.** On land, traversal games get free variety from curbs, rails, roofs, traffic. On a flooded street grid, the surface between the named set pieces (chapel, pier, gym, bait-shop cut) is a flat plane with a current vector. The Canon's geography — "a two-lane beach road threads between the motels and Jo's surf shop. The strip mall lot drains through the bait shop cut" — is a drainage diagram. Functional, readable, and at risk of riding like one. Nothing in the plan gives the *in-between* water texture: no debris fields to slalom, no submerged-car rooftops at one flood stage that become islands at another, no boat traffic, no wildlife, no doors to burst through. Traversal fun lives in the in-between. The plan budgets zero for it.

### 3.3 Physics / play — FAIL as documented

The Canon's tone target is "spectacular physics" and its best paragraph is a physics promise: "Make the water, weight and landing honest enough that pulling it off feels like getting away with something." Now find the physics *play* systems in Plan.md. You will find: contact and energy (M1), a landing formula (`v-out² = v-in² + k × downward-speed²`, capped, applied once, never midair), tow drag and effective mass (M3), low-resolution CPU flood cells with cosmetic GPU displacement "cap[ped] near contact" (Architecture), and a 5 cm tolerance between rendered and simulated water height at marked buoys.

That is a **simulation-accuracy programme**, not a play programme. There is no documented system for: breakables, loose props, collisions that are fun rather than merely correct, cargo that bounces, rolls, sails, fizzes or misbehaves, ragdoll/wipeout play, debris, chain-reaction slapstick, or riding anything that isn't the board. The one loose prop in the entire Canon — the giant inflatable flamingo that "got loose in April" — is written as *backstory*. The one interactive prop set — the convertible ramp, the chapel arch, the souvenir camera — is one location.

Worse, the architecture actively selects against accidental comedy. A 120 Hz, fixed-point, deterministic, tie-broken simulation with per-tick state hashes (Plan, Architecture) is chosen for replay integrity and factory verification (`Factory/FACTORY.md`'s whole purpose: "make a claim reproducible from a card, a build and a replay"). Determinism can be funny *on purpose*. It is very poor at being funny *by accident* — and accident is where physics games get their clips. The plan contains no presentation-layer chaos budget (non-authoritative debris, floppy secondary motion, exaggerated cargo bounce that never feeds back into state). If nobody designs that layer, the factory will optimise it away, because to a hash-checker it is indistinguishable from noise. It is not noise. For this game, it is the product.

### 3.4 NPC / world life — FAIL

The town's population, as a simulation, is:

- Eight residents who want an item and grant a one-line return ("Reopens the shop." "Builds tow fittings. Calls the first one the Hernia."). Delete their requests — this audit did — and they have no behaviour left at all. They are not documented standing anywhere, doing anything, reacting to water, to Kip, to each other, or to you, outside a request and a sled ride.
- Passengers. June Henderson coaching from the sled is the one genuinely alive idea here ("She's the only person who knows how to keep score" and she wants "the outside line, where the cameras are"), and Biscuit the dog — who is, as pure design potential, the most clip-friendly asset in the project. Both are documented as *cargo with dialogue*, not as actors with behaviour.
- One rival with one policy (see §2.2).
- One radio host whose system is a relevance filter.

No ambient life is specified anywhere: no neighbours on roofs, no one else on the water, no animals, no traffic before the flood, no crowd behaviour at the gym beyond "Somebody's working the basketball buzzer" (a sound cue in the Canon's prose, not a system), no town that does anything during the eye except be quiet. Palmetto Key as written is a place. Palmetto Key as specified is a set.

### 3.5 Characters / humour — PASS on the page, UNPROVEN in play

Credit where due, plainly: draft 02 (per DECISIONS D003/D004, replacing draft 01's "shelter-crew premise") is funny in a way most game documents are not. Frankie Vale's four sample lines all land ("I said the water would stop at the diner. In my defense, that's where the diner was."). Kip — "the only person on the island who takes your riding seriously enough to study tape," of whom "the joke gets better when Kip wins" — is a sophisticated rival concept. The shrimp/divorce/Cuban-sandwich business and the tourism-budget flamingo are specific, affectionate Florida writing, exactly on the "irreverent Florida chaos" target and cleanly inside E10+ ("Give adults vanity, dubious business deals and petty municipal feuds. Give kids a dog in a bow tie blowing past an airboat.").

The problem is *where the humour lives*: in authored lines, triggered by authored situations, delivered by a commentary system whose specification is mostly about *not talking*. Scripted humour is consumed, not generated. It is funniest the first time and inert the tenth, and this design has no second humour engine — no systemic comedy from NPC behaviour, prices, physics mishaps being *recognised and framed* by the game (the chapel photo is the lone exception, and it is described in the Canon as "a pitch for playtesting," not a built system), or player-to-player absurdity. Strip the quests and most of the cast's jokes go with them, because the jokes are attached to requests. What remains is Frankie, rationed by his own novelty gate.

### 3.6 Progression — FAIL, and this audit is the proof

An audit that deletes progression and finds the game thin has not been unfair to the game; it has measured how much of the game *was* progression. Here the answer is: nearly all of the documented long game. Banking, multiplier, Call Your Shot, rebuild choice, daily seed, difficulty tiers. Underneath them there is no documented mastery curve (no technique that takes hours to learn — the M1 assistance model is explicitly tuned so four of five first-time riders are "carving and popping in ten seconds"), no expression system, no collection, no rival escalation, no town growth.

One further blunt note, because it belongs in a fun audit and not only a ratings one: Plan M3's Call Your Shot specifies stake caps of "5/10/15% of style bonus" and recommends "at most quarter Kelly using estimated success and displayed payoff." A Kelly criterion is gambling mathematics, imported — the Reuse-Map shows exactly from where (`openclaw-prediction-stack`, `prediction-market-analyst`: "probability bands and capped fractional exposure"). In an E10+ game it is simultaneously a compliance smell and a *fun* smell: it frames the game's best dramatic device (publicly calling your shot, with Frankie broadcasting your exact words) as portfolio management. The drama of a called shot is reputational and social, not fractional. The mechanic deserves better math: none.

### 3.7 Multiplayer — NOT DESIGNED

Plan.md's position is one line — "Single player first" — and one deferral in M6: "Later evaluate 1–4 rider replication, PlayFab groups and commissioner-issued Crew League invites separately." The Canon's couch pitch ("A kid and an adult can trade the controller and compete for the worst wedding picture") is a mode described in one sentence and designed in zero. So: no verdict on quality is possible; the finding is absence. It matters for *this* audit because multiplayer is the classic place where reward-free fun hides — people are content — and this design has not yet claimed that refuge. Ironically its deterministic seed-plus-input-log architecture is unusually well suited to cheap asynchronous competition (ghost lines, same-seed photo contests), and nobody has written that down as a design, only as a testing by-product.

---

## 4. The three weakest spots, named plainly

### Weakest spot #1 — The verbs are transport verbs, and the tricks are fake verbs

Carve, pump, pop, grind, rotate, grab, hook, bank. Of these, only carve/pump/pop/grind change how you *move*. Hook and bank are logistics. Rotate and grab, as specified, change only a multiplier. **There is no verb for playing with the world**: nothing to push, splash, ring, knock loose, ride up, burst through, or show off *with* (as opposed to show off *for points*). Without a quest marker telling you where the next requested object is, the player has no reason to be anywhere in particular — the map offers destinations, not activities. This is the core failure the whole audit turns on: **the game answers "where should I go?" with quests and "why should I do anything fancy?" with arithmetic. Remove both answers and it has none of its own.**

### Weakest spot #2 — The spectacular physics is prose, not systems

The pitch is emergent Florida chaos; the specification is a deterministic contact model, a tow-drag curve and a landing formula, wrapped in a verification factory (`Factory/FACTORY.md`, budgets in `Factory/budgets.json`: 8 CPU-hours and 5 iterations per card lineage) whose success criteria are hash equality and frame budgets. There are no loose props, no breakables, no misbehaving cargo, no chaos layer, and exactly three cargo weights. **As documented, the funniest possible run of Hurricane Party is a clean one** — and a game whose funniest run is a clean one is a racing game wearing a party game's title.

### Weakest spot #3 — The town is a backdrop and the game has no memory, so nothing compounds

Eight quest-givers with no behaviour, one rival with one policy, one host with a suppression filter, one binary rebuild as the world's entire persistent state, no season outline, no player identity. Fun in long games compounds through *recognition*: the town noticing you, the rival adapting to you, your own past runs visible in the world. This design recognises the player in exactly one place — Frankie "remembers the exact words you used" when you called your shot — and that one place proves the team knows the trick. It is used once. **Hour five fails not because the riding gets worse but because nothing in Palmetto Key has noticed the first four hours happened.**

---

## 5. Fixes, ranked by expected player impact vs. implementation cost

Every fix is E10+ safe. Every fix names a cheap test that can kill it before it costs real money. Ranking is impact ÷ cost, highest first. Costs are in the plan's own person-day currency.

### Fix 1 — Make tricks *tools*, not multipliers *(fixes Weakest #1; highest impact, low cost)*

Give each existing trick a physical job, using inputs already in Plan M1:

- **Grab = steady.** Holding a grab while towing damps sled swing and protects fragile cargo. Showing off and being careful become the same gesture — very Florida, very this game.
- **Spin = shake-off.** A rotation sheds clinging debris and breaks a tow-line tangle; it also throws spray in an arc (see Fix 3).
- **Grind = shed and spark.** Grinding a rail or seawall edge briefly unweights the sled (tow drag drops while grinding), so the greedy line and the skilful line become the same line.
- **Pop = clear.** Pop is already the jump; let it clear floating debris fields instead of only leaving wakes.

No new inputs, no new animations beyond what M1 already scopes, no rewards required: each trick now *solves a problem the water sets you*, which means it is fun with the scoreboard unplugged.
**Cheap test:** greybox, one street, one debris field, one fragile load. A/B the build with trick-jobs on and off, five first-time riders, no score displayed in either. Ask one question: "Show me something cool you figured out." If the on-group doesn't produce more unprompted tricks, the jobs are wrong, not the idea — iterate the mapping, not the budget.

### Fix 2 — Ship the chapel camera as a *system*, and scatter its logic across the town *(fixes Weakest #1 and #2; high impact, low cost)*

The Canon already designed the best reward-free toy in the game and then filed it as a pitch: a fixed camera that photographs *anything* crossing the chapel aisle. Promote it: keep every photo, let Frankie caption it, and put three or four more "witnesses" around the district — the diner porch judges' stand (Nia "Scores landings with breakfast specials" — already in the Canon), the gym crowd, a launch-pad viewing stand. Photos are not progression; they are *evidence you were ridiculous*, which players generate for themselves with no quest telling them to. This converts "do a trick" from arithmetic into theatre, and it gives Zen mode and pass-the-controller play an instant, self-directed game: worst wedding picture wins.
**Cheap test:** the Canon's own, verbatim: "a greybox arch, a ramp and a fixed replay angle. Watch whether somebody who already made the easy exit turns around for another shot." Run it before the full M1 scene suite, not after — its result should set M1's priorities.

### Fix 3 — A licensed chaos layer in the presentation/physics fringe *(fixes Weakest #2; high impact, medium-low cost)*

Keep the authoritative 120 Hz core exactly as Plan.md specifies — replay integrity is a real asset (see §3.7). Add, in writing, a layer that is explicitly *allowed to be silly and never feeds back into state*: floating loose props (pool noodles, beach balls, coolers, lawn chairs, one very large inflatable flamingo) with exaggerated, non-authoritative bounce and floppy secondary motion; wipeouts that scatter cargo in readable, grabbable arcs; spray that can soak a bystander, a camera lens, or Frankie's booth window. Half of Florida chaos is *stuff in the water*. Right now the water is empty.
**Cheap test:** one greybox street, twenty floppy props, identical scripted inputs, chaos layer on/off, back to back. Show both clips to ten people who have never heard of the game and ask which one they'd send to a friend. This is a one-afternoon test with a binary answer.

### Fix 4 — Give the in-between water a texture: flood-stage terrain *(fixes Weakest #1; high impact, medium cost)*

Exploit the rising water as a level-design engine instead of a timer visual. At Surge, submerged car roofs, motel balconies, the bait-shop cut and the strip-mall lot should form a *different* park than at Outer bands — ramps that exist for ninety seconds, rails that submerge, a shortcut that is only a shortcut at one water level. The Canon's phase table already gestures at this ("The motel stairs turn into a ramp. The lot and canals join up"); the fix is to make it a *requirement with a checklist per phase per street*, owned by M2's island greybox work, instead of an emergent hope.
**Cheap test:** paper/greybox route audit. For one street, draw the fastest line and the funniest line at each of the four phases. If any phase has only one line and it's the fastest one, that street fails and gets one prop moved. Cost: a whiteboard and an argument.

### Fix 5 — Three flags of memory for every resident; a season arc for Kip *(fixes Weakest #3; high impact, medium cost)*

Not simulation — *memory*, the thing the Reuse-Map cut too deep when it rejected `Sycamore`. Per resident: three flags (helped / snubbed / showed-off-in-front-of) and two reactive lines per flag, plus one visible town change when helped (pie sign back up, dune planted and *growing*, tow fitting on your hook). For Kip: three season policies, not one — early Kip takes nearest cargo; mid-season Kip prefers *your* most-used channel (the deterministic replay log already records it); late Kip feints. And rebuild Call Your Shot on reputation instead of Kelly stakes: Frankie broadcasts it, the town remembers it, a miss means you owe somebody a favour. Funnier, safer at E10+, and it makes the world notice the player, which is the whole fix.
**Cheap test:** paper season. Lay six storms on a printed town map with the flags and Kip policies marked; give it to three testers who played a greybox storm and ask, "What would you come back for?" If they point at places and people, it works. If they point at numbers, it doesn't — and you'll know before writing a line of code.

### Fix 6 — Design the free modes now, while they're free *(fixes Weakest #3 and the multiplayer gap; medium impact, very low cost)*

Write the one-pagers during M1, build them when cheap: (a) **Zen as a toybox**, not a toggle — flood stage locked, props (Fix 3) in, witnesses (Fix 2) live, instant reset already specified; (b) **couch pass-and-play** photo contests on the Canon's own "worst wedding picture" premise; (c) **async same-seed line/photo challenges** on the deterministic replay system. None needs netcode. All three are places where fun survives with missions and rewards deleted, which is precisely the property this audit found missing.
**Cheap test:** run (b) manually on greybox captures with a printed scoring rubric and two players alternating. If the room doesn't shout at a bad photo, the rubric is wrong. Cost: one afternoon, one printer.

### Fix 7 — Re-gate M1 on strangers, not only the owner *(process fix; medium impact, near-zero cost)*

Plan M1's fun gate is one sentence and one person. Add: M1 does not pass until five first-time players, given no objective, no cargo and no score, *choose to keep riding after minute three* and can each name a moment they'd show someone. That is the stripped test, run on the actual build, at the one moment in the schedule when failing it is still cheap. The factory already knows how to freeze criteria before implementation (`Factory/FACTORY.md`, step 1); freeze this one too.
**Cheap test:** this *is* the test. Its cost is five people, one greybox, and the willingness to hear "no" at day 40 instead of day 400.

---

## 6. What this audit did *not* find wrong

Bluntness cuts both ways; these are load-bearing and should be protected from the fixes above:

- **The storm clock and D002's progressive closure / reversal.** The best structural idea in the design. Do not let any fix flatten it.
- **The eye.** Two minutes of quiet in a chaos game is taste. Keep it, and resist filling it with tasks — under this audit's method the eye is one of the few stretches that is fun *because* nothing is being asked of you.
- **Greed as physics.** Weight changing the turn is the one place the loop touches the toy. Fixes 1 and 4 exist to give it more company, not to replace it.
- **Kip, conceptually.** A rival whose wake is a gift and whose victories are funnier than yours is rare design maturity. He needs more policies (Fix 5), not a replacement, and certainly not combat — Plan M3's "No combat" is correct.
- **The writing voice.** Draft 02's Canon is the asset. The risk to it is not quality; it is that the production plan schedules almost no one to extend it (no writing line in 125–203 person-days) and a factory that can only measure what repeats.

---

## 7. Overall verdict

**Strip the quests, the banking and the shot-calling from Hurricane Party as documented, and what remains is an excellent fifteen-minute weather system and a promising handling model in an empty town — a game that is currently fun to *read about* for five hours and, on the evidence of its own plan, fun to *play* for about five minutes, with the gap between those two numbers scheduled to be discovered by one person's opinion at the end of M1.**

The fix is not more content, more cargo or a bigger multiplier. It is to promote the toy — tricks that do things, water full of stuff, cameras that witness, a town that remembers — from Canon prose to built, gated, first-class systems, in M1 and M2 rather than as seasoning after M3. The Canon's own creative test should be the audit's closing line, because the design already wrote its own standard and the plan has not yet met it:

> "What's the wildest thing a player might try here? Give them a way to do it. Then watch what they try instead."

Right now, for most of Palmetto Key, there is nothing wild to try. Build the wild first. The quests will still be there when you get back — and, tellingly, the game will need them less.

---

## Appendix · Grounding index

| Claim in this audit | Source in repo |
|---|---|
| No playable build; headless fixture + unverified UE 5.8 shell | `README.md`; `Review/builder/M0.md` |
| Verb bindings (carve/pump/bite/pop/rotation/grab/hook/bank) | `Design/Plan.md`, M1 |
| Test scenes TS_FlatWater / TS_Current / TS_SurfBreak / TS_GrindRail / TS_BigAir; landing formula; assistance model | `Design/Plan.md`, M1 |
| "Owner must explicitly call it fun before M2" — the plan's only fun gate | `Design/Plan.md`, M1 |
| Four-phase clock; eye; Call Your Shot; Zen; eight residents; Kip; Frankie; chapel camera; flamingo backstory | `Design/HURRICANE-PARTY-Canon.md`, draft 02 |
| Progressive closure / reversal instead of instant closure | `DECISIONS.md`, D002 (status: proposed, pending owner decision at time of ledger entry; plan approval in D004) |
| Wilder fun-first voice replacing draft 01's shelter-crew premise | `DECISIONS.md`, D003, D004 |
| Cargo test set limited to foam blank / cash box / guitar / sled / family + dog; Kip's single policy; trick chain applies to delivered items; quarter-Kelly stake caps 5/10/15% | `Design/Plan.md`, M3 |
| One binary mutually exclusive rebuild as the only persisted town change | `Design/Plan.md`, M3 |
| Deterministic 120 Hz fixed-point sim, per-tick hashes, low-res CPU flood cells, cosmetic displacement capped near contact | `Design/Plan.md`, Architecture |
| Factory purpose, budgets, card gates | `Factory/FACTORY.md`; `Factory/budgets.json`; `Factory/cards/M0-001.json`–`M0-003.json` |
| Multiplayer deferred to a later evaluation of 1–4 rider replication / PlayFab / Crew League | `Design/Plan.md`, M6 |
| `Sycamore` household memory sampled and cut; prediction-market reuse behind Call Your Shot's math; `satellite-surf` riding systems | `Design/Reuse-Map.md` |
| Only implemented simulation is a falling point probe | `Source/HurricaneParty/FloodProbe.h` |
