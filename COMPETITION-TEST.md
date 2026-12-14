# Hurricane Party — Competition Test

**Why would someone choose Hurricane Party over another major release?**
King Made · Xbox Series X|S and PC · Creative / market review · 12 December 2026

No marketing fluff in this document. Where the honest answer is "they wouldn't choose us," it says so, and it says what has to change.

---

## 1. What Hurricane Party actually is — grounded in the repo

Source: `kingmadellc/hurricaneparty` (public, default branch `main`), read in full for this review: `Design/HURRICANE-PARTY-Canon.md` (Canon draft 02, owner-approved 2026-12-12), `Design/Plan.md` (approval plan 01), `Factory/FACTORY.md`, `README.md`, `DECISIONS.md` (D001–D004), `AGENTS.md`, and `progress.md`.

**The game, in the canon's own terms:**

- **Palmetto Key**, an invented strip of Florida's Space Coast — motels, a bait shop, stilt houses, a water tower, a high-school gym on the only ridge, a launch tower across the lagoon. Tagline: *"Everyone else evacuated. You brought a board."*
- You are a local on a **homemade surf-wake hybrid board with a tow hook**. You are not fighting the hurricane. You are riding it, for money, salvage, and bragging rights.
- **One storm is one run: 15 minutes, in four acts.** Outer bands (0–3 min, water rises) → Surge (3–9 min, the sea pours inland and the town becomes rideable water) → Eye (9–11 min, dead calm, high water, time to look at what you could still try) → Back wall (11–15 min, the town reverses — streets that carried you inland now fire you back at the pier, routes closing one by one). At minute 15, the books close on anything still out there.
- **The loop is extraction, not destruction for its own sake.** Hook light, heavy, or fragile salvage — a foam blank, Walt's cash box (keep it level), Kit's fragile double-neck guitar — or put a neighbour, the Hendersons, and Biscuit the dog (bow tie, kept dry for an hour) on the rescue sled. Every extra pound changes the turn. Chain tricks to multiply what you bank. Bail, and the haul scatters and the multiplier breaks. Bank at the shelter ramp at the gym, or catch a scheduled helicopter basket.
- **Greed is a designed decision, not an accident.** Before the eye you can **Call Your Shot** on air: name a haul and a finish time, stake a slice of your style bonus (proposed caps 5/10/15%, never principal or rescue credit). Frankie Vale on AM 880 remembers the exact words you used.
- **A rival who is also a tool.** Recovery Partners — one immaculate gold-wrapped airboat, Kip at the wheel — races you for the nearest high-value find. His boat also throws **the biggest rideable wake in town**. Letting him get ahead on purpose is a strategy. When Kip wins, he delivers your guitar to the gym, poses for the paper, and tries to rent it back to its owner.
- **Frankie Vale, AM 880**, calls the storm like a small-town sportscaster who just found a national audience. The plan's rule for him is strict: a line airs only if it is meaningful *now*, novel, and relevant to *this* ride — no new host lines during flow across 50 test seeds. He waits for the landing.
- **Eight locals with specific, petty, human wants** — Jo the shaper, Paz the mechanic (first tow fitting: "the Hernia"), Walt the bait man, Nia the diner owner scoring landings with breakfast specials, Kit the music teacher, June the bus driver (who will coach you from the sled, and who disputes whether a person on a board counts as a motor vehicle), Len, and Sol the station engineer. Between storms you pick **one** lasting change — the seawall that redirects a current, the dune that gives you a clean shot at the balcony — and next run somebody local gets to say "I told you so."
- **Modes and tone:** Zen (hold a favourite flood stage all afternoon, clock and rivals off, instant ride-back after a spill), plus Chill / Normal / Intense / Crunch. **E10+ is a hard creative target**: clean language, physical comedy that "can cost a man his pants, his sponsorship and the naming rights to a traffic circle in the same afternoon." A kid and an adult trade the controller and compete for the worst wedding picture at the Pink Flamingo's drive-through chapel camera — a fixed camera that fires for *anything* crossing the aisle, including your guitar finishing without you.
- **Under the hood (Plan.md):** Unreal Engine 5.8, a proposed 120 Hz deterministic fixed-tick simulation, CPU-authoritative flood cells, seeded weather forecasts built partly from real public observations (fixed NOAA origins, daily UTC seed for ranked attempts), replay/hash verification, and a factory discipline of frozen tests, builder/reviewer separation, and owner fun-gates.

**The status, stated plainly — because every comparison below depends on it:**

- **There is no playable build yet.** The README says so in its second sentence: "Factory Zero is in progress. This branch contains a headless engineering fixture and an unverified UE 5.8 project shell."
- As of 2026-12-12 the project is in **M0 (Factory Zero)**. Canon draft 02 and the plan were owner-approved that day (D004). No gameplay work has started; the plan forbids board work until M0 passes.
- The full plan, M0–M5, is estimated at **125–203 person-days for a small experienced team** — pipeline, ten seconds of board feel, one storm, extraction, fidelity, and Xbox packaging. That is a plan for a first complete game, not a shipped one.
- Scope at plan: **one 1 km² district, one 15-minute storm, clockless Zen. Single player first.** Multiplayer (1–4 rider replication, Crew Leagues) is explicitly a *later evaluation* in M6, after release approval — it is not in the M0–M5 game.
- No price, no release date, no Game Pass deal, and no rating submission exist in the repo. Xbox work so far is a GDK PC packaging gate in M0 and console validation in M5, both still outstanding.

So this is not a comparison of four shipped products against a fifth shipped product. It is a comparison of four shipped (or dated) products against a **design with an unusually specific idea and an engineering plan to prove it**. Every "win" below is a win *the design holds if it is built as written*. Every gap list is real.

---

## 2. The competitive set

Four real releases, verified December 2026. They were picked because each one steals a different Hurricane Party buyer:

| Game | Release | Platforms | Price / access | Why it's in this test |
|---|---|---|---|---|
| **Grand Theft Auto VI** (Rockstar) | 19 Nov 2026 | PS5, Xbox Series X\|S — **no PC version announced** | $79.99 standard | The Florida game. Owns the setting, the satire, and the entire conversation. |
| **LEGO Batman: Legacy of the Dark Knight** (TT Games / Warner Bros. Games) | 22 May 2026 (moved up from 29 May) | Xbox Series X\|S, PC, PS5; Switch 2 18 Sep 2026 | $69.99 standard | The E10+ couch game. Owns Hurricane Party's exact target audience: kids and adults playing together. |
| **Goat Simulator 3 + Ticket to Dizzyworld expansion** (Coffee Stain North) | Base game Nov 2022; Dizzyworld expansion 19 Nov 2026 | Xbox, PC, PlayStation | $12.99 for the expansion (base game required) | The chaos-sandbox game. Owns "ridiculous physics, shareable clips" — Hurricane Party's stated identity. |
| **Forza Horizon 6** (Playground Games / Xbox Game Studios) | 19 May 2026 (Premium early access 15 May) | Xbox Series X\|S, PC; PS5 Jan 2027 | $69.99, **day one on Game Pass** | The Xbox/PC open-world game. Owns the platform, the subscription shelf, and "beautiful place, go fast, show off." |

Hurricane Party's intended window is not stated in the repo, so this test treats all four as the shelf it would land on in 2026–2027 — which is the honest shelf. If it ships later, the names change and the structure of the problem does not.

---

## 3. Head-to-heads

### 3.1 vs. Grand Theft Auto VI — the Florida elephant

*GTA VI: Leonida (Rockstar's Florida), Vice City, Jason and Lucia, launched 19 November 2026 on Xbox Series X|S and PS5 at $79.99, no PC at launch. It is, by any commercial measure, the biggest entertainment launch of the year.*

**What GTA VI does better — and it is almost everything measurable:**

- **Scale and budget.** A whole state, a major city, thousands of people-years. Hurricane Party's plan is one 1 km² district built by a small team in 125–203 person-days. This is not a gap that effort closes; it is a different category of object.
- **IP and gravity.** Thirteen years of anticipation. Players do not choose GTA VI the way they choose a game; it is the default purchase of the year, and everything else is bought with what's left.
- **Systems breadth.** Driving, shooting, story, side activities, an economy, a living city that exists whether or not you are doing anything in particular. Hurricane Party has one verb set — ride, tow, bank — executed inside 15 minutes.
- **Polish and spectacle per second.** Rockstar's trailers alone are a spectacle product. Hurricane Party currently has a greybox plan and a one-metre Blender marker round-trip test.
- **Cultural satire of Florida.** GTA has been doing Florida Man satire for decades and does it with a research and writing operation. Palmetto Key's comedy is smaller, warmer, and more local — which is a choice, but it is not a *win* on satire volume or bite.

**Where Hurricane Party wins — narrow, real, and only if built:**

- **The hurricane is the game, not the backdrop.** In GTA VI, weather is atmosphere. In Hurricane Party the storm *is* the level, the clock, the difficulty curve, and the plot: the same street is three different levels in 15 minutes, and the back wall literally reverses the town. Nobody else in this set — including GTA — makes you re-read a familiar place under time pressure because the water changed its mind.
- **E10+ and the couch.** GTA VI is an adult game an adult plays after the kids are in bed. Hurricane Party is designed so the 8-year-old and the parent pass the controller and argue about a wedding photo of a dog. That is a different household slot, and GTA cannot take it without ceasing to be GTA.
- **A complete, legible run in 15 minutes.** GTA VI asks for dozens of hours. Hurricane Party's whole dramatic arc — rise, greed, eye, reversal, bank or lose it — fits between dinner and dishes. For the player with 20 minutes, GTA is not a competitor at all; it's a commitment they already declined.
- **PC on day one (planned).** GTA VI launched with no PC version announced. Hurricane Party's plan is Xbox + PC (GDK) from M0. For a PC-only player who wants Florida chaos in this window, GTA VI literally is not for sale to them.
- **Failure is funny instead of punishing.** A spectacular wipeout in Palmetto Key ends with "a sputtering rider, a floating yard sale and a chance to steal it all back," and Frankie roasting you on the radio. The loop monetises embarrassment as content. GTA's failure states are reloads.

**The specific player who picks Hurricane Party over GTA VI:**

The parent on an Xbox who bought GTA VI for themselves, finished the story or stalled in chapter three, and now needs something for Saturday afternoon *with* their kid that still feels like Florida — fast, wet, stupid, and theirs. And, separately, the PC player who never got the option. Note what this player is *not*: they are not choosing Hurricane Party *instead of* GTA VI in November 2026. Almost nobody does that.

**Verdict:** Head-to-head for the same dollar in the same month, **they wouldn't choose us.** Hurricane Party does not beat GTA VI; it survives next to it by being the game GTA VI structurally cannot be — short, family-safe, PC-available, and built around one mechanic (the storm) rather than a world. Any pitch that claims otherwise is lying, and players will smell it.

---

### 3.2 vs. LEGO Batman: Legacy of the Dark Knight — the audience fight

*LEGO Batman: Legacy of the Dark Knight: open-world Gotham, Arkham-inspired combat, TT Games, launched 22 May 2026 on Xbox Series X|S, PC and PS5 at $69.99, with the Mayhem Collection DLC in September 2026. Family-rated, co-op-friendly, built on two of the strongest family IPs in existence: LEGO and Batman.*

**What LEGO Batman does better:**

- **IP, twice over.** A kid does not need to be sold Batman, and a parent does not need to be sold LEGO. Hurricane Party has to introduce Palmetto Key, June Henderson, and a dog named Biscuit from zero, with no licensed anything. That is the single most expensive problem in this entire document.
- **Proven couch co-op.** LEGO games are the default "play it with your kid" purchase because they have been reliably that for twenty years — drop-in play, forgiving failure, jokes for both ages. Hurricane Party's plan is **single player first**; its couch mode is controller-passing and a shared Zen session, which is charming and is not co-op. On the exact use case both games target, LEGO ships the real feature and Hurricane Party ships a workaround.
- **Content volume and campaign.** A full Batman career-spanning campaign, a city, collectibles, characters, DLC already delivered. Hurricane Party's plan is one district and one storm, replayed. Replayability-by-design is a real answer, but a parent comparing boxes sees "one town, 15 minutes" against "all of Batman, ever."
- **Trust.** TT Games ships finished, rated, reviewed family games on schedule. King Made, to a buyer, is an unknown name with (for Highline) a surfing game — not a family-game track record.

**Where Hurricane Party wins:**

- **Its chaos is simulated, not scripted.** LEGO's comedy is authored: the joke happens where the designers put it. Hurricane Party's best moment — the chapel camera firing as your guitar crosses the aisle without you — is an *emergent* product of physics, a fixed camera, and a bad decision the player made. The canon's creative test is explicit: "The best picture should be one the designer didn't think of." For the player (and the parent) who has already seen every scripted LEGO gag style, a game that generates *their* family's specific disaster is genuinely new.
- **Stakes inside a family game.** LEGO games famously refuse to punish: you cannot really lose. Hurricane Party lets you lose the guitar, scatter the haul, blow the Call Your Shot you bragged about on the radio, and get beaten by June on your own sled — inside an E10+ wrapper. Kids understand stakes instantly, and most family games deny them any. This is the sharpest real edge in this matchup.
- **A run is a story with a shape.** Rise, greed decision at the eye, reversal, photo finish uphill into a gym with somebody on the basketball buzzer. A LEGO level is a pleasant corridor; a Hurricane Party storm is a story the player can retell — "I dropped the cash box to make the back wall" — in one sentence.
- **Original world, no homework.** No canon to know, no films to have seen, no 80 years of continuity. Palmetto Key explains itself in one billboard about a loose inflatable flamingo.

**The specific player who picks Hurricane Party over LEGO Batman:**

The family that has already bought two or three LEGO games and can feel the formula — the parent who plays along politely rather than eagerly, and the 10-to-12-year-old who is starting to find LEGO games babyish but whose parent is not buying them GTA. Hurricane Party is pitched exactly into that ageing-out gap: still clean, no longer safe-feeling. That player exists in large numbers. They are also, today, being courted by nobody in particular.

**Verdict:** This is Hurricane Party's **most winnable real fight** — and it still loses on day one to IP and co-op. It wins the *second* family purchase of the season, not the first, and only if the emergent-chaos promise is demonstrably true in footage a parent sees before buying. If the physics moments don't clip well, there is no argument left.

---

### 3.3 vs. Goat Simulator 3 (Ticket to Dizzyworld) — the chaos fight

*Goat Simulator 3: Coffee Stain North's open-world physics sandbox (base game November 2022, still actively expanded — Multiverse of Nonsense 2024, Baadlands 2025, and the Ticket to Dizzyworld amusement-park expansion on 19 November 2026 at $12.99, base game required). Multiplayer chaos, ragdoll physics, "it's not a bug, it's a feature."*

**What Goat Simulator does better:**

- **It exists, it's cheap, and it's already in their library.** The direct chaos competitor in November 2026 costs an existing owner $12.99. Hurricane Party, unpriced in the repo, will cost more than that as a full game and asks for a new purchase decision against a game the player already owns and can expand for the price of lunch.
- **Multiplayer, shipped.** Goat Simulator 3's chaos is social — you wreck the world *with a friend*, plus mini-games. Hurricane Party's chaos is solo, with multiplayer deferred to a post-launch evaluation (M6). For the "mess around with my friends online" buyer, this matchup is over before it starts.
- **Proven shareability.** A decade of goat clips is the proof of concept for physics-comedy virality. Coffee Stain's whole brand is the thing Hurricane Party's identity statement aspires to: ridiculous, emergent, clip-driven.
- **No expectations to fail.** Goat Simulator promises nothing — no story, no stakes, no score that matters — and therefore never disappoints. Every system Hurricane Party adds (extraction, forecasts, rival AI, radio) is a system that can underdeliver.

**Where Hurricane Party wins:**

- **Chaos with a point.** Goat Simulator's honest weakness, after an hour, is "now what?" — the sandbox has no gravity well. Hurricane Party gives the same physics comedy a clock, a haul, a multiplier, a rival stealing your stuff, and a gym door closing in four minutes. The terrible idea you just had *costs or pays*, and that is why the clip has a punchline instead of just a ragdoll. This is the core design bet of the whole game, and against Goat Simulator it is a strong one.
- **Characters who react.** Pilgor's world is populated by props. Palmetto Key is populated by eight specific people with wants, a rival who studies your tape and gloats in brochures, and a radio host whose lines are gated on novelty and relevance to *your* run. When the world remembers what you did — Frankie quoting your own Call Your Shot back at you — the moment is personal in a way a goat headbutting a yoga class cannot be.
- **A place, not a playground.** Dizzyworld, San Angora and the rest are stages. Palmetto Key is a town with an economy of favours: rescue June and she coaches you; rebuild the dune and Len takes credit for your jump. Between-storm choices change the next run's water. That persistence is a reason to come back tomorrow that "new map, same goat" does not match.
- **Craft discipline underneath.** Deterministic physics, honest water and weight ("make the water, weight and landing honest enough that pulling it off feels like getting away with something") versus Goat Simulator's proudly broken ragdoll. Hurricane Party's stunts are *skill-expressible* — you can get better at the balcony jump. Goat chaos is weather; Hurricane Party chaos is a sport.

**The specific player who picks Hurricane Party over Goat Simulator 3:**

The Goat Simulator veteran — often a younger player or a streamer — who has had their ten hours of consequence-free wrecking and started asking the sandbox for a game. They don't want less chaos; they want their chaos *scored, stolen, and commentated on*. Also the clip-maker: a Frankie line triggered by *their specific failure* is more postable than the ten-thousandth identical goat ragdoll, because no one else's clip has it.

**Verdict:** Hurricane Party wins this argument **on design, and loses it on facts**: the competitor is shipped, social, and $12.99; Hurricane Party is solo and unbuilt. The design edge (stakes + characters + sport-like physics) is real and is the best one-paragraph case for the game existing at all — but it only converts once there is footage. Against a $12.99 expansion, Hurricane Party also cannot win on price, so it must never try to.

---

### 3.4 vs. Forza Horizon 6 — the platform fight

*Forza Horizon 6: Playground Games' open-world arcade racer, Japan, 550+ cars, the series' largest map, launched 19 May 2026 on Xbox Series X|S and PC at $69.99 — and day one in Game Pass Ultimate / PC Game Pass.*

**What Forza Horizon 6 does better:**

- **Game Pass, day one.** This is the most dangerous fact in this document for Hurricane Party. The Xbox/PC player browsing for "open world, go fast, beautiful place" in 2026 gets Forza Horizon 6 for $0 marginal cost with a subscription they already have. Hurricane Party has no Game Pass deal in the repo and no stated price. Competing for a *purchase* against a *subscription inclusion* on your own platform is brutal.
- **Production values and content depth.** 550 licensed cars, a photogenic Japan, years of live-service series updates (Series 8 content was still landing in November 2026). Hurricane Party's fidelity milestone (M4) is 32–52 person-days. The visual comparison, side by side on a store page, will not be close.
- **The festival fantasy is proven and social.** Online racing, car meets, creator tools (EventLab), a decade of audience. Hurricane Party's "party" is a crowd of NPCs at a gym door — by design, but a buyer comparing feature lists will read it as less.
- **It is the safe gift.** A known franchise, an E rating, spectacular on a new TV. Exactly the purchase a non-gaming gift-buyer makes confidently — a slot Hurricane Party would also like.

**Where Hurricane Party wins:**

- **Speed with a story attached.** In Horizon, speed is the product. In Hurricane Party, speed is a *decision*: the fast line and the ridiculous line sit close enough together that you change your mind mid-turn, with a cash box tied to your waist. There is no tow hook, no cargo physics, no "heavier load coasts less and turns wider" in Horizon — its cars do not carry a dog in a bow tie to a wedding photo. For the player who finds pure driving abstract after a while, Hurricane Party's movement is *about* something every second.
- **The world fights back on a timer.** Horizon's Japan is static and welcoming; the festival never ends and nothing is ever lost. Palmetto Key floods, peaks, reverses, and closes. Urgency is the entire emotional register Horizon refuses to use, and some players are hungry for it.
- **Comedy.** Horizon is earnest — beautiful, upbeat, corporate-festival earnest. Hurricane Party is a game where the diner owner scores your landing with breakfast specials. Players who bounce off Horizon's tone have nowhere in the racing genre to go; Hurricane Party is the somewhere.
- **Size honesty.** Horizon's "biggest map ever" is also a lot of driving between things. One dense 1 km² district where every street is a designed line in both directions is a defensible counter-pitch to the player who felt Horizon 5/6's maps were big and empty.

**The specific player who picks Hurricane Party over Forza Horizon 6:**

The Game Pass subscriber who already *has* Horizon 6 — played it for a month, admired Japan, and drifted — and is now in the store looking for the thing the subscription doesn't scratch: a funny, tense, 15-minutes-and-done game with characters. Hurricane Party doesn't take Horizon's player away from Horizon; it takes the evening Horizon already lost.

**Verdict:** As a *purchase decision against a free-with-subscription flagship*, **they wouldn't choose us** — unless Hurricane Party is itself in Game Pass or priced as an easy second game. This matchup is decided by distribution, not design. If King Made gets one business-development call right, it is this one.

---

## 4. The pattern across all four

Every competitor beats Hurricane Party on the same four axes: **budget, polish, IP, and multiplayer** — plus a fifth, the most basic one: **they exist**. Hurricane Party's plan is single-player, unpriced, undated, and currently a fixture and a project shell.

Hurricane Party's wins are also the same in every matchup, which is good news — it means the game has one clear identity rather than four improvised ones:

1. **The storm is the system.** A familiar town that floods, peaks, and reverses inside 15 minutes. No competitor's world changes its own rules mid-run.
2. **Chaos with stakes.** Physics comedy where the joke can cost you the haul — and a rival, a radio host, and a town that remember it.
3. **E10+ without being toothless.** The ageing-out family slot between LEGO and GTA that nobody in this set occupies.
4. **A run you can retell.** Fifteen minutes, one bad decision, one photo. Built for the couch first and the clip second — in that order.

---

## 5. The pitch

**The one-sentence pitch that closes the sale:**

> **Everyone else evacuated — Hurricane Party is the 15-minute Florida storm you ride instead of run from, towing a cash box, a fragile guitar and a dog in a bow tie past a rival airboat to the gym doors, while the town floods, reverses, and the local radio host roasts every terrible idea you actually pulled off.**

It closes the sale because every clause is a differentiator no competitor can copy without becoming a different game: the time-box (vs. GTA's hundred hours and Goat's endless drift), the cargo and its physics (vs. Forza's empty speed), the rival and the commentator (vs. everyone's silent sandbox), and the rating implied by the dog in the bow tie (vs. GTA, for the parent; vs. LEGO, for the kid who wants real stakes).

---

## 6. The honest gap list — what must change for that pitch to be true

Ordered by how completely each gap, left open, kills the pitch.

1. **There is no game yet.** The pitch describes M3 behaviour (tow, rival, banking, Frankie). The repo today is M0: a headless fixture and an unverified UE 5.8 shell, with UE/GDK/Xbox integration gates still outstanding. *Change required:* M0 must pass, then M1's gate — the plan's own rule — "Owner must explicitly call it fun before M2." Until a human has played ten seconds and laughed, every claim in this document is a hypothesis. Nothing else on this list matters if this one fails.
2. **The emergent moment must actually happen, on camera.** The entire case against LEGO Batman and Goat Simulator rests on unscripted, shareable disasters — the chapel camera, the guitar finishing alone. *Change required:* the canon's own cheap test (greybox arch, ramp, fixed replay angle) must be run early and must produce a moment a stranger wants to send to a friend. If the physics produce mess instead of *stories*, Hurricane Party is a smaller Goat Simulator with a clock, and it loses §3.3 outright.
3. **Frankie must work.** The radio host is the memory and the comedy engine, and the plan's bar is high: meaningful, novel, relevant, silent during flow, across 50 seeds. Bad procedural commentary is worse than none — it becomes the thing reviews quote against you. *Change required:* Frankie passes the M3 tone gate with the owner, or he is cut back to a small set of authored, event-specific lines. Do not ship a Clippy with a transmitter.
4. **Single-player is a structural disadvantage that must be priced and positioned, not apologised for.** Every competitor in this test is social. *Change required:* either (a) commit to the couch fantasy properly — controller-passing challenges, shared Zen, the wedding-photo contest as a first-class, marketed mode — or (b) move the M6 multiplayer evaluation forward. What cannot happen is shipping a solo game at a social game's price while hoping nobody notices.
5. **Distribution: Game Pass or a second-game price.** §3.4 is decided in a business meeting, not in design. Against a day-one Game Pass flagship on its own platform, an unknown $60–$70 solo indie does not get considered. *Change required:* pursue ID@Xbox / Game Pass placement as a top-priority workstream in parallel with development, or price honestly as the easy second purchase. The repo currently contains no pricing or platform-deal thinking at all — that absence is itself a gap.
6. **The ageing-out family slot must be provable to a parent in 30 seconds.** The LEGO matchup is winnable only if a parent instantly sees "clean, but with real stakes, and my 11-year-old won't find it babyish." *Change required:* the rating submission, the store page, and the trailer all have to sell E10+ *and* consequence in the same breath — the dog in the bow tie *and* the lost guitar. If marketing flinches toward cute, LEGO wins; if it flinches toward edgy, GTA comparisons win and parents walk.
7. **Scope honesty vs. content expectations.** One district, one storm, 15 minutes will be read as "small" next to a state, a Gotham, and a Japan — unless replay depth is visible: the daily seeded storm with real forecast skill, Call Your Shot, between-storm town changes, four difficulty pressures, Zen. *Change required:* the season structure (the other locals' requests, business returns) must be more than canon prose by ship time, or the game is a brilliant demo priced as a game.
8. **Do not launch into GTA VI's blast radius.** A November launch window puts Hurricane Party in the same month as the biggest release of the decade *and* a $12.99 chaos expansion (both landed 19 November 2026). *Change required:* pick a window where "short, funny, family-safe Florida" is the only new sentence in the store — late spring, against nothing, is worth more than any feature on this list.

**Bottom line:** Hurricane Party does not out-anything the majors at what they do. It wins, if it wins, by being the only game in the set where a hurricane is a 15-minute sport with cargo, a rival, a commentator, and a dog — playable by the whole couch, finishable before dinner, and different every time the water comes up. That is a real, ownable position. It is also, today, a design document and an engineering fixture. The competition test's honest answer is: **the player who would choose Hurricane Party exists and is underserved — and right now there is nothing for them to choose.** Build the ten seconds, film the terrible idea, and this document gets much shorter.

---

### Sources and verification notes

- Game canon, plan, factory design, decisions, and status: `kingmadellc/hurricaneparty` on GitHub (Canon draft 02; Plan 01; Factory Zero; DECISIONS D001–D004; progress log, all dated 2026-12-12). Note the repo slug is `hurricaneparty` (lowercase, no hyphen); `Hurricane-Party` and `HurricaneParty` do not resolve.
- GTA VI: Rockstar newswire and Xbox store reporting — launched 19 November 2026, PS5 / Xbox Series X|S, $79.99, no PC version announced.
- LEGO Batman: Legacy of the Dark Knight: Warner Bros. Games announcement and subsequent date move — 22 May 2026, Xbox Series X|S / PC / PS5, $69.99; Switch 2 version 18 September 2026.
- Goat Simulator 3 — Ticket to Dizzyworld: Coffee Stain announcement via Steam — expansion released 19 November 2026, $12.99, base game (2022) required, Xbox / PC / PlayStation.
- Forza Horizon 6: Forza support FAQ and Xbox announcements — 19 May 2026, Xbox Series X|S / PC, $69.99, day one on Game Pass, 550+ cars, Japan setting.
- Hurricane Party has no announced price, release date, or rating in the repo; all Hurricane Party gameplay descriptions above are the approved *design* (Canon draft 02 / Plan 01), not a shipped product.
