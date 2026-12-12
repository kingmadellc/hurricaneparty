# HURRICANE PARTY · approval plan 01

**Hold before M0.** First prove the pipeline, then spend ten seconds on a board before spending months on the town. Target one 1 km² district, one 15-minute storm and clockless Zen. Single player first. See [canon](HURRICANE-PARTY-Canon.md), [factory](../Factory/FACTORY.md) and [tool register](Tools.md).

## Architecture

```text
authoring → schema checks → immutable content bundle + flags + daily snapshot
                                      ↓
GameInput → mapped commands → fixed tick world ← seed + versioned input replay
                               │     │     │
             fields → contact → ride → tow → rivals → extraction → season save
                               │
                    ordered events + snapshots
                ┌──────────────┼─────────────────┐
          read-only bridge   presentation      forecast + radio
          bots / hashes      UE / audio / pad   public observations only
```

One C++ world per run owns clocks, actors by stable ID, RNG substreams and event journal. No global mutable state. Accept tick-addressed commands for future server authority. Blueprints wire content and expose validated tuning. Version curves, current grids, board parameters, tow classes, rival costs, radio rules, reward tables and difficulty in schema-checked data assets. Validate ranges, units, migration and flag-off parity at cook. Persist season changes as idempotent transactions keyed by run and extraction ID.

Proposed 120 Hz simulation, two ticks per 60 Hz frame. Quantized commands, integer tick timers, fixed-point authoritative field/physics math, deterministic iteration and tie breaks. Preserve overdue ticks and flag overruns. Never sample wall time, animation, GPU readback or live network in simulation. Seed plus input log references immutable build, bundle, settings, initial save and weather by hash. Compare canonical state each tick, retain first differing field. Run cold across processes, then Windows and console. Keep any cross-platform mismatch red.

CPU evaluates low-resolution flood cells from district curves, seeded chop, tide displacement and signed street flows. Upload the same cells to UE Water for GPU interpolation and visual detail. Cap cosmetic displacement near contact. Compare sampled rendered heights to CPU at marked buoys, proposed tolerance 5 cm. One wind drives rain, litter and foliage. Roof masks block rain. Board IK follows contact. Motion Matching handles on-foot animation. Layer MetaSounds from speed and phase, duck beneath urgent cues. Nanite, Lumen, Virtual Shadow Maps and TSR start on PC. Scale reflection cost, cloud samples and debris on S before changing contact readability.

Development-only local bridge exposes reset, step N, input injection, jump-to-phase via fast-forward, snapshot and one-line text summary. Include tick, seed, input, pose, velocity relative to current, contact ID/normal, landing error/assist, cargo, style, bank, phase, timers, camera, occlusion and state hash. Headless supplies camera intent only. Strip control endpoint from retail. Run headless partitions independently, rendered replays under the media lock.

## Verification contract

All numbers below are proposed acceptance conditions. Freeze before work. Apply the [factory gates](../Factory/FACTORY.md) to each card and milestone. Close each with a builder report, independent response, original uncut clip, profiler trace and numbers, open controller questions, scorecard, prediction ledger, lessons and one measured factory improvement. Stop on any failure. A platform without a trace stays unverified.

For each available target run three cold launches and three warm runs of the same busiest 60 seconds, plus a full storm from M3. Record build, settings, display, device, driver and seed. Inspect every frame against 16.6 ms work budget at 60 Hz, report p50/p95/p99/max and missed presents. No normal frame above 33 ms, no shader hitch. Budget overlapping game/render/GPU at 6/7/14 ms, water plus weather ≤4 GPU ms on X. Record per-pass GPU, draw calls, triangles, peak memory, streaming stalls and PSO misses. Cook PSO cache and retest cold. No average-only pass. Film 30 instrumented presses at ≥240 fps with a synchronized input indicator. Require each visible response under 50 ms. Repeat on target controllers and display modes.

## Milestones and work estimates

Person-days for a small experienced team, including verification. Excludes procurement, owner review waits, ratings, certification and external enrollment. Total M0–M5 **125–203 person-days**. Re-estimate after M0 against measured cycle time.

### M0 · Factory Zero · 20–32

- 5–8 days for Windows UE 5.8 blank C++ project, LFS rules, coding standards, protected runner design, GDK PC build and version checks. Owner sign-in only. Record installed Xbox CLI help via `xbox --skill` before any other CLI use. Save version-specific skill privately. Demonstrate one documented read-only JSON query.
- 7–11 for card registry, work leases, agent boundaries, headless CI, open/hidden evals, evidence store, telemetry v0, scorecard, budget enforcement, stop switch and retro. Exercise failure and isolation cases in the factory design.
- 4–7 for deterministic capsule, bridge, seeded scenario and data-only gravity proof. Require zero compiler warnings, identical tick hashes across ten replays and matching headless/rendered simulation, correct rejection of one corrupted input. Independent reviewer must approve factory and reuse map. Prove one complete predicted, measured and reviewed merge on the fixture.
- 4–6 for UE MCP connection, Blender export/import and ledger, GPU rising flood test. Round-trip a one-metre marker with ≤1 mm scale error and correct pivot, normals, collision and LOD. Capsule follows rise and current against reference samples within 5 cm and holds the frame contract. Require PC Xbox app package in CI. Stop before board work until all pass.

### M1 · Ten seconds · 15–25

6–10 days contact and energy, 5–8 tricks and scenes, 4–7 camera, haptics and play. Spawn moving toward a diagonal wake with the gym visible. Proposed bindings: left stick carve, RT pump, LT bite/grind, A release pop, right stick rotation, X grab, B release tow, Y context hook/bank, D-pad radio/shot. Auto-align camera and offer one-stick contextual tricks, toggle holds and full remapping including menus. Display glyphs from active mapping.

| Scene | Frozen candidate checks |
|---|---|
| TS_FlatWater | After each ±15° correction reach within 2° of target and stay for 100 ms within 500 ms. After 2 s saturated input, reverse next tick without stored steering. |
| TS_Current | Mirror tests at −2, 0 and +2 m/s. Check relative speed within 1% in translated reference frame. Timed pumps beat coasting, held input cannot accumulate impulses. |
| TS_SurfBreak | 6 seeds × 3 flows × 2 entry sides = 36/36 capture, hold ≥1 s and return without accidental air. Offset each above reach for 36/36 no-contact negatives. Guidance may change heading only. |
| TS_GrindRail | 12/12 contact entries hold and exit on command. 12 near misses never latch. Resting-stick drift cannot relaunch. A missed transfer breaks the chain once. |
| TS_BigAir | Chill and Zen recover 24 released imperfect cases below 104° with ≤70° aid and no Perfect. At 104° no aid. Normal proposal below 75° with ≤35° aid, harder modes no more. Held grabs fail. 12 neutral Perfect entries beat matched assists in speed and points. |

At grounded impact propose v-out² = v-in² + k × downward-speed², capped by board speed limit with k from .08 assisted to .25 precise. Apply once, never midair. Verify against analytic fixtures and zero-drop control. Deliver 60 seconds continuous unedited play and frame evidence. **Owner must explicitly call it fun before M2.**

#### Three doubts and cheap decisions

1. Does guidance steal credit? Counterbalance assistance on/off over five first-time riders without tutorial text. Aim for four carving and popping in ten seconds, then ask what caused each miss. If control is unclear, rotate the first wake toward the spawn and shorten guidance.
2. Does a heavier tow kill flow before it creates greed? Use scripted drag presets and two cardboard payout routes during greybox sessions. Repeat six eye choices per rider with shifted odds. If everyone always banks or always pushes, move one pickup closer to the exit fork before adding rewards.
3. Can a player read reversal amid voice and vibration? Flip the test current behind a foam marker, alternate silence and one placeholder line, hide HUD. Ask five riders to call direction and distinguish load from rail. Seek four correct without prompting. If unclear, silence the approach, extend the foam lead and separate pulses.

These are small diagnostic sessions, no market inference. Also ask whether the same street feels different, Frankie noticed something specific and which moment they would share. For a flat street move a single reversed shortcut into view. For generic speech require one prior event. For a weak clip align one landing with the skyline. Retest before content growth.

### M2 · Storm · 18–28

8–12 days island greybox and field curves, 6–10 forecasts and observations, 4–6 reversal readability and profiling. Exercise direct phase entry and sequential play on every street checkpoint. Equal hashes and water samples across replays. Assert opposing signed currents either side of calm, coherent wind cues, dry roof zones and peak surge frame pass.

Generate hidden truth from a seeded latent track. Forecast service samples 256 independent continuations conditional only on observations revealed so far. At start and each transition publish a track cone, district surge and back-wall time with 10th–90th percentiles. Once resolved show actuals. Freeze event definitions before testing. For 200 unseen storms per issuance, require 72–88% coverage for nominal 80% intervals and track corridor, Brier no worse than frozen climatology for the binary ramp-flood event. Report reliability by probability bin with counts, intervals and unresolved cases. Score once per forecast horizon, cluster uncertainty by storm. Never invent a radio accuracy streak.

Daily UTC seed freezes one signed snapshot for all ranked attempts. Fixed official NOAA HTTPS origins only, reject redirects, 32,000-byte decoded cap, 2 s timeout, finite range/unit/schema checks, reject future times, wave age >120 min or wind >90 min. Serve sanitized same-origin JSON. Any bad component selects authored outer bands. Inject stale, missing, oversized and malformed fixtures. No live updates mid-run. Separate fallback leaderboard by bundle hash. Weather quantities only.

### M3 · Extraction · 24–38

8–12 days tow, rescue and rival, 6–10 banking and rebuild, 6–10 host and Zen, 4–6 tuning. Test light foam blank, heavy cash box, fragile guitar, single sled and family plus dog. Relative-water quadratic drag and increased effective mass change turning. Verify heavier loads coast less and fragile damage is deterministic. One boat selects nearest reachable high-value cargo, repaths around obstacles and yields to a wake. Test ties and blocked paths. No combat.

Bank once at ramp or timed basket. Chain style applies to every delivered item, crash resets it, unbanked cargo expires. Before eye choose target haul and time. Lock both and display maximum loss. Proposed safe/measured/aggressive caps 5/10/15% of style bonus only, never principal or rescue credit. Recommend at most quarter Kelly using estimated success and displayed payoff, floor zero. Resolve equality as success. Test early, exact, late, disconnect and duplicate transactions. Persist one mutually exclusive rebuild and verify changed route next run.

Frankie evaluates recent history, opinion, urgency delay, silence on chains, rare eye openings and skip-adapted thresholds. Require meaningful now AND novel AND relevant. Log suppression reasons. Zero new host lines during flow across 50 seeds. Critical warnings use independent nonverbal cues. Test repeated skips, stale events, callbacks and quiet gaps. Use placeholder local VO. Owner judges tone and eye choice.

Run 50 seeded full journeys without intervention or soft locks, including timeout policy and both exits. Require terminal state by deadline plus 5 s and at least one success per exit. Run Zen 30 minutes with zero threats, forced ends or clock, test signed daily variants, remapping, shake, blur, subtitle sizes, shape-coded threats and haptics off. Demonstrate one bounded non-feel tuning experiment. Owner plays a complete run.

### M4 · Fidelity · 32–52

12–20 days deliberate hero meshes, rider and residents, 12–20 district and effects, 8–12 sound, profiling and comparison. Approve four lighting keys before dressing. Version masters through LFS. Script Tools/blender_export.py with axis, UV density, collision, bakes and LOD checks. PCG scatters litter and vegetation reproducibly. Board, rig, rider, shelter and boat get manual passes. Every ledger row records source, license scope, human/AI-assisted/generated class, transformations, reviewer and hash.

Match camera and exposure for four 4K still pairs against Art/Reference/. Inspect moving rain, chop, obstacle foam, wet reflections, spray angle, rider silhouette, tow occlusion and rim-lit eye. Require complete ledger and cold/warm perf rerun. Check mixes on speakers and headset with owner. No art acceptance by image metric alone.

### M5 · Xbox · 16–28

5–8 days package and second PC via wdRemote, 7–12 console profiling and compatibility, 4–8 readiness. Check install, launch and identical replay on second Windows PC and authorized X and S separately. Exercise disconnect/reconnect, suspend/resume, account change, safe area, persistent accessibility options, Adaptive and Elite layouts. Validate all six journey contracts, sandbox and test identities. Prepare private Playtest checklist only. Stop before accounts, uploads or publication.

### M6 · Continuous · 2–4 days per weekly cycle

After consent and release approval, replay one injected player defect through intake to a failing test and reviewed fix. Compare flag variants on bots before approved cohorts. Report weekly trends and owner ratings, reject gains that widen holdout gap. Later evaluate 1–4 rider replication, PlayFab groups and commissioner-issued Crew League invites separately.

## Risk register

| Trigger | Owner and response |
|---|---|
| UE 5.8, GDK, MCP or package mismatch | Build lead blocks M0 and pins compatible versions. Propose Unity 6 HDRP only on demonstrated milestone blocker with owner approval. |
| Restricted console access or unsupported retail activation | Owner confirms ID@Xbox entitlements and hardware before scheduling. Keep PC evidence separate. |
| Tick divergence or visible floating | Simulation lead bisects first tick, verifies quantization and clamps cosmetic detail. |
| Surge GPU overrun on S | Rendering lead profiles passes, reduces reflections, cloud steps and particle overdraw, tests lightweight lighting if available. |
| Repeated bot gains but falling human ratings | Factory Engineer freezes tuning, compares route coverage and requests independent play. |
| Unsafe storm framing or scoring confusion | Design lead tests child-readable Zen icons with adult, removes financial language and keeps safe handoffs visible. |
| Missing license, privacy clearance or source | Producer quarantines asset or input and requests owner review. No public binaries or player data. |

## Repository decisions

The following source decisions are part of this plan and mirrored in [the reuse map](Reuse-Map.md).

| Project and revision | Evidence sampled → take | Leave and why |
|---|---|---|
| satellite-surf 9d919cce | Design v18 Flow Feel, v12 Linked Lines, Feel and Film, Automated Playtest Plan, Location Research and nine surf systems below → contact, assisted recovery, evidence discipline and dune geography | Unity runtime, touch mapping, real location and magazine progression conflict with controller extraction |
| ShredOrDead 14ec5dd6 | README → link tricks over changing terrain and let greed expose the rider to pursuit | Creature and snow rules would duplicate storm pressure |
| deadline 3d9179bc | README → daily seed and five named pressure settings | Maze and elimination disrupt free riding |
| Scraps 7565edd5 | README → take a find home to convert it into a lasting improvement | Survival meters obscure the extraction clock |
| scraps-source 96d6e511 | README and Tools/blender_common.py → version masters, script exports, validate collector rewards at bank | Unity importer assumptions break Unreal units and axes |
| Sycamore 72734c06 | README → households remember help and reopen routes | Full household simulation exceeds one choice |
| common-road 93bc6136 | AGENTS and README → canon first, storyboard continuity, serialized media jobs and institutional comedy | Separate setting and characters protect distinct IP |
| Highline-conditions d88af3ea | README → fixed origins, JSON cap, component timestamps and last-valid publication | Stale weather cannot describe today's daily ride |
| openclaw-prediction-stack ac9fc3f8 | README → compare estimates to resolved outcomes | No trading or live market dependencies in a family game |
| prediction-market-analyst 75f47604 | README → probability bands and capped fractional exposure | No money, payment API or purchasable advantage |
| rout 5c737cdd | README and personality/engine.py → calibration history, memory and silence before speech | No personal assistant context or cloud inference needed |
| xpulse inside openclaw-prediction-stack | xpulse/SKILL.md → check event value, novelty and relevance | No social search or account matching needed for authored events |
| claude-plugins 3c346b73 | evalloop optimization-loop skill → repeat baseline, bound search, stop on plateau | No optimizer access to the evaluator or taste decisions |
| autonomous-optimizer | Standalone source unresolved, brief proposes per-trial backups | No independent reuse claim until owner provides location |
| project-rescue-sandbox 293c89f1 | performance-contracts, performance-evidence, playtest-intake and playtest-retention modules → operator-defined journeys, evidence binding and retention holds | No uploaded executable checks, assessment billing or production customer data |
| auraauthenticity b1dc0b81 | README → source and review chain for each derivative | An external authenticity service cannot establish console rights |
| league-slack-games a911e152 | README → commissioner invitations for later weekly groups | No Slack dependency or multiplayer in slice |
| hardware-pm-mcp 9192bf5d | README → use analyze-style comparisons with target user and evidence | No runtime research server for a controller feature |
| hardware-pm-analyst 2fd679d4 | README → separate local checks from live validation | Paid service calls add no device evidence |
| math-drill 8e420f5e | index.html → separate adult settings and deliberate confirmation | No timed reading or school scoring during a ride |
| MindQuests | Owner identifies Claude origin. Brief only → icon-first shared Zen session | No inferred implementation or borrowed assets without export |
| kess-puck d2357696 | README → separate author, checker and jointly accepted records | Hardware-specific runbooks do not apply |
