# Hurricane Party — E-Powered Inflatables Racing Mode Plan

> **Status:** Design & Engineering Blueprint · **Target:** Standalone Mode / Build 12+ Track
> **Codebase Baseline:** Build 10 (`src/FirstPrint/`, pure C++/D3D11, deterministic 120 Hz fixed-step sim)
> **Canon & Scope Tags:** Every system below is tagged `[In Build 10]` (verified in `src/FirstPrint/`) or `[Proposed Racing Mode]` (new code/data). No binaries, secrets, or external assets required.

---

## 1. Executive Summary & Vibe

**Hurricane Party** blends *Crazy Taxi*, *Skate 3*, *1080° Snowboarding*, and **Hydro Thunder** during a Category 5 hurricane on Florida's Space Coast. The **E-Powered Inflatables Racing Mode** leans all the way into **Hydro Thunder × Wave Race × Mario Kart** comedy and high-speed water chaos:

- Players strap a waterproof electric jet-drive pod onto souped-up pool and beach inflatables—starting with a motorized giant **Pink Flamingo** (a direct nod to Palmetto Key's iconic hotel and tourist float)—and race 5–7 deterministic AI locals across **3-lap storm circuits** built directly over Build 10's existing regions.
- **The hurricane transforms the track mid-race:** Lap 1 runs in the Outer Bands (lower water, tight flooded street chicanes), Lap 2 hits full Surge (flooded shortcuts open, wave crests launch inflatables sky-high, Blacktip hazards cross the line), and Lap 3 hits the Back Wall (Build 10's reversing flow flips earlier straights into roaring rapids).
- **High-leverage, credit-disciplined engineering:** Build 10 *already* ships a procedural Pink Flamingo inflatable mesh with squash deformation and dynamic wake emission (`big_float.inl`, `sail.h`, `sail.inl`), arc-length parameterized closed spline circuits (`fleet.inl`), a 68 s reversing storm-flow cycle (`weather.inl`), a two-tier battery/boost model (`drive.inl`), wave-skipping physics (`ride.cpp`), procedural 48 kHz synth audio (`sound.cpp`, `broadcast.inl`), and clean sandbox suspension (`gust_trial.inl`). We reuse ~75% of the engine and add **4 compact `.inl` files + 1 header** with zero new map geometry and zero online netcode.

---

## 2. Build 10 Audit: What We Reuse vs. What's Missing

### 2.1 Existing Systems We Reuse Nearly Free `[In Build 10]`

| System | Build 10 Files & Symbols | How Racing Mode Reuses It |
| --- | --- | --- |
| **120 Hz Deterministic Sim** | `ride.h` (`dt = 1.f/120`, `Ride::step`), `play.cpp` | Zero-jitter lap timers, deterministic AI pack, and tiny input-seed Time Trial ghosts. |
| **Giant Inflatable Mesh & Squash** | `big_float.inl` (`inflatable::FloatMesh`, `RingVinyl`), `sail.h` (`Sail::squash`, `majorRing`, `minorRing`) | Build 10 *already* renders a procedural torus/vinyl flamingo float with `RingVinyl` material, seam welds, and directional `squash(spoke)` hull deformation. Generalize into a 5-ride procedural inflatable generator. |
| **Dynamic Water & Wake Field** | `sail.inl` (`Ride::localWater`, `ringWake`), `weather.inl` (`sampleCoast`, `Coast`, `direction(t)`), `ride.cpp` (`boatZ`) | `weather.inl` already computes half-meter building current diversion, channel acceleration, and a 68 s reversing storm-flow cycle (`direction(t)`). `ringWake()` already injects moving circular wakes into `Surface` height, `wake`, `face`, and `crest`. |
| **Wave Skip, Heave & Boost** | `ride.cpp` (`skip`, `skips`, `heave`, `crestLoad`, `faceDrive`), `drive.inl` (`Ride::driveStep`, `drive`, `tow.fuel`, `tow.thrust`, `Ignite`, `Charged`) | Build 10 already separates base `drive` from burst `tow.fuel` boost (`Ignite`) and already tracks wave-crest skipping (`Skim` event, `lightTicks`, `skip`). |
| **Closed Spline Circuits** | `fleet.inl` (`struct Buoy`, `struct Circuit`, 384-sample arc-length Catmull-Rom spline) | Reuse `Circuit` directly for race track centerlines, AI waypoint lookahead, progress % (`lap + s`), and live 1st–6th place sorting. |
| **3 Playable Regions** | `regions.h` (`places[]`: `Palmetto Key`, `Pelican Cut`, `Sawgrass Ridge`), `ride.h` (`buildings[]`, `ramps[]`, `limits`) | Build all 3 Championship Cup circuits directly over existing region footprints—zero new terrain or building authoring required. |
| **Rivals, Cast & Hazards** | `locals.inl` (`Cast`: Jo, Walt, Nia, Paz, June, Frankie, Kip, Cleo, Wes, Ellis, Bea, Mae, Sol), `blacktip.inl` (`Ride::finStep`), `fleet.h` (`patrols[]`) | Existing local cast with Build 10 procedural portraits/faces serve as AI racers and podium face-cam reactions; Blacktip shark and Kip's airboat become dynamic Lap 2/3 hazards. |
| **Mode Suspension & HUD/Audio** | `gust_trial.inl` (`Session::holdRide`, `returnToRide`, `startFerry`), `station.inl` (`Menu::draw`, `Plate::Floaty`), `radio_hud.inl`, `sound.cpp` (48 kHz synth), `broadcast.inl` | Launch races via `Session::holdRide()` without touching free-roam sandbox state; reuse `radio_hud.inl` styling and `sound.cpp` 800-sample (120 Hz) stereo synth pipeline. |

### 2.2 Gaps We Must Build `[Proposed Racing Mode]`

1. **Inflatable Hull Physics & Elastic Bump-Off:** Build 10's `Ride` is tuned for a crisp directional e-board (`bank`, `edge`, hard bail on collision). Inflatables need a spring-damper pitch/roll hull, wide powerslide drift (`driftSlip`), bouncy vinyl-on-water skip amplification, and **elastic rubbery bump-off collisions** between racers (zero frustrating dead-stops or instant bails).
2. **Data-Driven Inflatable Roster (`InflatableSpec`):** Parameterize 5 distinct e-powered inflatables via one compact struct rather than per-vehicle physics branches.
3. **Storm-Phase Race Director & Buoy Gate Loop (`race_courses.inl`):** 3-lap checkpoint/buoy gate validation, mid-race storm phase overrides (Lap 1 Outer Bands → Lap 2 Surge → Lap 3 Back Wall), dynamic shortcut gates that only flood open on Lap 2+, and Hydro Thunder boost rings.
4. **Deterministic 120 Hz AI Pack (`race_ai.inl`):** 5–7 AI racers riding `Circuit` splines with lateral lane offsets, wake-drafting awareness, inflatable-to-inflatable elastic bumping, and transparent skill-band pacing.
5. **Race HUD, Procedural Inflatable Foley & Frankie AM 880 Banter:** Position badge (1st/6th), lap/split timer, Hydro Thunder boost bar, wrong-way warning, hollow vinyl slap/boing/jet-whine synth layers in `sound.cpp`, and zero-token radio commentary triggers.

---

## 3. Core Racing Loop & Hydro Thunder Feel `[Proposed Racing Mode]`

### 3.1 Mid-Race 3-Lap Storm Evolution

Instead of static laps, the Race Director locks `Ride::sky()` and `weather.inl`'s storm phase to the **leader's lap progress** (with smooth 3.0 s transitions so water height never pops):

| Lap | Storm Phase | Water & Flow Override | Track & Gameplay Shift |
| --- | --- | --- | --- |
| **Lap 1** | **Outer Bands** | `surge = 0.25`, `wind = +0.45`, `direction = +1` (south → north) | Lower water exposes tight street chicanes between `buildings[]`. Players learn the racing line, hit standard buoy gates, and build initial boost via drafting. |
| **Lap 2** | **Storm Surge** | `surge = 0.92`, `wind = +0.88`, `direction = +1` | Water rises +0.65 m, **flooding open elevated shortcuts** (carport aprons, seawall cuts, Mullets Gym side alley). Larger wave crests launch inflatables sky-high for Build 12 trick-to-boost chains; `blacktip.inl` fin crossings activate in open channels. |
| **Lap 3** | **Back Wall** | `surge = 1.00`, `wind = -0.98`, `direction = -1` (reversed!) | Triggers `weather.inl`'s eyewall reversal (just like `gust` in `sail.inl`). Earlier tailwind straights flip into roaring whitewater rapids; high-risk boost rings spawn on the outer chop line for nail-biting photo finishes. |

### 3.2 Hydro Thunder Boost, Drafting & Trick-to-Boost Loop

Build 10's `drive` (baseline e-motor reserve) and `tow.fuel` (burst boost tank) map cleanly to a **Hydro Thunder Turbo Gauge** (`race.boost`, `0.0f..1.0f`, capped at 3 charges):

- **Buoy Gate Clean Pass:** Passing between a pair of red/green storm buoys awards **+0.12 boost** (or **+0.25** for threading a narrow **Surge Ring** on Lap 2–3).
- **Rival Wake Drafting (Slipstream):** Every inflatable emits a wake into `localWater()` via Build 10's existing `ringWake()`. Riding inside a rival's wake cone (4–18 m astern, `|lateral| < wakeWidth`) reduces drag by **14%**, adds **+0.09 boost/sec**, and builds a visible spray-tunnel vignette.
- **Chop Skip & Bounce:** Hitting `s.crest > 0.48f` at speed triggers an amplified **Vinyl Skip** (`Skim` event), awarding **+0.06 boost** per consecutive skip.
- **Build 12 Trick-to-Boost Hook:** Launching off `ramps[]` or Lap 2/3 Surge crests and landing a flip, grab, or 360° spin (using Build 12's trick system) converts style points directly into **+0.18 to +0.40 boost** on clean touchdown.
- **Hydro Boost Activation (`u.boost`):** Holding Boost ignites the rear waterproof jet pod (`tow.thrust = 1.f`), multiplying top speed by `spec.boostMult` (up to **34.5 m/s / ~77 mph** feel), raising the inflatable's nose by +14° pitch, and letting the player **shove heavier rivals aside** on contact.

### 3.3 Inflatable Hull Physics & Elastic Bump-Off

To make inflatables feel unmistakably hilarious and distinct from Mae's crisp e-board without rewriting `Ride::step`:

1. **Spring-Damper Buoyancy Hull:** Instead of clamping `p.y` rigidly to `s.height`, the inflatable tracks `hullY`, `hullVy`, `hullPitch`, and `hullRoll` with a 120 Hz damped harmonic spring (`k = spec.bounceK`, `c = spec.dampC`). Landing from a wave crest compresses the vinyl (`Sail::squash` animation) and rebounds with a playful secondary hop.
2. **Powerslide Drift (`u.bite` / Edge):** Holding Edge while steering drops lateral grip to `spec.driftGrip`, letting the inflatable swing its tail out 30°–45° around palm trees and hotel corners while the jet pod pushes along the nose—classic *Wave Race* / *Mario Kart* cornering.
3. **Elastic Vinyl Bump-Off (Zero Dead-Stops):** When two inflatables overlap (`flatDistance(a.p, b.p) < a.radius + b.radius`), resolve via 2D elastic impulse weighted by `spec.bumpMass` with restitution `e = 1.18f` (slightly super-elastic for comedy!). Both hulls deform via `squash()`, emit a rubbery *BOING/SQUEAK* in `sound.cpp`, and bounce sideways while retaining >=82% forward speed. Building glances also deflect elastically instead of triggering `Ride::bail()`.

```cpp
// [Proposed Racing Mode] src/FirstPrint/race.h
namespace fp {
enum class InflatableId : uint8_t {
    PinkFlamingo,   // Balanced hero ride (canon nod to Palmetto Pink Flamingo)
    TurboBanana,    // High top speed, wide drift, heavy bump
    NeonDonut,      // Insane spin/trick agility, highest chop bounce
    BlacktipOrca,   // Heavy wave-crusher, cuts through Surge crossflow
    JetGator,       // Unlockable Hurricane Cup trophy ride
    Count
};

struct InflatableSpec {
    const char* name;
    const char* tagline;
    float topSpeed;     // m/s base cruise-to-top (e-board driveLimit = 25.0f)
    float boostMult;    // multiplier while Hydro Boost active
    float bounceK;      // hull spring stiffness (higher = snappier chop rebound)
    float driftGrip;    // lateral grip during powerslide (lower = wider slide)
    float wakeWidth;    // half-width (m) of draftable ringWake cone
    float bumpMass;     // relative mass in elastic racer-to-racer bump-off
    float radius;       // horizontal collision radius (m)
    float trickSpin;    // angular velocity multiplier for air spins/flips
    uint8_t meshId;     // procedural generator variant in inflatables.inl
    Color primary, accent;
};

struct HullState {
    float yOffset = 0, vy = 0;        // spring-damper vertical bounce
    float pitch = 0, roll = 0;        // visual + wake-bite hull attitude
    float driftAngle = 0;             // powerslide slip angle (rad)
    float boost = 0.35f;              // 0..1 Hydro Thunder turbo gauge
    float draftCharge = 0;            // continuous slipstream timer
    float squashAmt = 0;              // drives big_float.inl vinyl deformation
    V squashDir{};                    // impact normal for directional squash
};
}
```

---

## 4. E-Powered Inflatable Roster (5 Data-Driven Rides) `[Proposed Racing Mode]`

Every inflatable runs through the **exact same 120 Hz physics function**—only its `InflatableSpec` row and procedural `inflatables.inl` mesh variant change. All 5 share Build 10's `RingVinyl` shader material and a waterproof twin-thruster e-pod with `mudskipper.inl`-style glowing charge LEDs on the stern.

| Inflatable | Role & Vibe | Top Speed | Boost Mult | Bounce K | Drift Grip | Wake Width | Bump Mass | Trick Spin | Unlock |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **1. Pink Flamingo** | Balanced hero ride; canon nod to Palmetto's Pink Flamingo Hotel & `big_float.inl` | `24.5 m/s` | `1.34×` | `28.0` | `0.64` | `2.4 m` | `1.00` | `1.10×` | Starter (Unlocked) |
| **2. Turbo Banana Boat** | Long tandem speed demon; huge powerslide arcs & heavy side-shove | `27.0 m/s` | `1.38×` | `22.0` | `0.46` | `3.1 m` | `1.35` | `0.85×` | Starter (Unlocked) |
| **3. Neon Donut Tube** | Chaotic trick machine; bounces sky-high off every wave crest & spins like a top | `22.8 m/s` | `1.32×` | `38.0` | `0.58` | `1.9 m` | `0.75` | `1.55×` | Starter (Unlocked) |
| **4. Blacktip Orca** | Heavy wave-crusher; shrugs off Lap 3 Back Wall crossflow & bullies the pack | `25.2 m/s` | `1.30×` | `19.0` | `0.74` | `3.6 m` | `1.60` | `0.80×` | Win 1 Single Race |
| **5. Jet Gator** | Space Coast trophy ride; razor drift + ferocious boost burst | `26.4 m/s` | `1.44×` | `30.0` | `0.54` | `2.7 m` | `1.20` | `1.25×` | Win Hurricane Cup (3 circuits) |

---

## 5. Storm Circuits & Dynamic Shortcuts `[Proposed Racing Mode]`

All 3 circuits reuse Build 10's existing `regions.h` regions, `buildings[]`, and `fleet.inl`'s `Circuit` spline evaluator. Each circuit is defined purely as a static table in `race_courses.inl` (`BuoyGate[]`, `ShortcutGate[]`, `BoostRing[]`).

### 5.1 Circuit 1 — Palmetto Key Surge Loop (`Region::Key`, ~52 s / lap)
- **Layout:** Starts at the main pier apron (`{0, 0, 12}`), blasts north past the **Pink Flamingo Hotel portico** (`z = 88.5`), hooks west through **Walt's Ice Bay & the Cut** (`x = -70, z = 122..153`), whips around **Mullets Gym** (`z = 256`), and screams south down **Lime Street** past the boathouse eave (`x = 61, z = 68`) back to the pier.
- **Lap 2/3 Surge Shortcut:** When `surge >= 0.75`, the **Pink Flamingo Carport & Submerged Canopy** (`x = -26, z = -13..16`) floods deep enough to cut 4.5 seconds off the southern chicane.
- **Hazards:** Kip's airboat (`boatZ(t)`) blasts a massive cross-wake down the central channel; floating coolers from `tow.inl` bob near the pier; Blacktip fin (`blacktip.inl`) patrols the northern pool on Lap 2–3.

### 5.2 Circuit 2 — Pelican Cut Riptide Sprint (`Region::Pelican`, ~46 s / lap)
- **Layout:** Built over `fishCamp[]` (`bounds: {-91, -40, 91, 267}`) using `cutWater()`—a tight, technical canal circuit weaving between stilt fish-camp docks, Mae's skiff lane, and the outer relief launch channel.
- **Lap 2/3 Surge Shortcut:** High water submerges the **central dock spit** (`x = -5..7, z = 103..121`), turning a hairpin turn into a straight ramp-boost launch over the piling tops.
- **Hazards:** Narrow stilt pilings reward Neon Donut / Pink Flamingo agility; Lap 3 Back Wall reversal turns the northern exit canal into a violent upstream chute where drafting is mandatory.

### 5.3 Circuit 3 — Sawgrass Ridge Flash-Flood Run (`Region::Ridge`, ~56 s / lap)
- **Layout:** Uses `Sawgrass Ridge` (`bounds: {-95, -40, 95, 299}`) under a **Flash-Flood Race Override**: instead of dry dirt, the Race Director raises the creek table (`streamMargin` in `sound.cpp` / `ridgeHeight` in `drive.inl`) into a rushing downhill water-slide & mud-skim chute.
- **Lap 2/3 Surge Shortcut:** Flooded drainage gulches open a high-banked mud-chute shortcut along the west ridge (`x = -40, z = 190..239`) where inflatables hydroplane across slick wet grass and splash back into the main creek.
- **Future Hook (Regions 4–5):** Because `RaceCourse` indexes `Region` and stores only local-origin `BuoyGate` arrays, future unlockable regions (from the Multi-Region Roadmap) plug into the Championship Cup with a single table entry in `race_courses.inl`.

```cpp
// [Proposed Racing Mode] src/FirstPrint/race_courses.inl
struct BuoyGate {
    float x, z;
    float halfWidth;    // m from gate center to red/green buoys
    float minSurge;     // 0.f = always open; 0.75f = Lap 2/3 Surge shortcut only
    bool boostRing;     // true = glowing Hydro Thunder ring (+0.25 boost)
};

struct RaceCourse {
    const char* name;
    Region region;
    int laps;           // default 3
    std::span<const BuoyGate> gates;
    std::span<const Buoy> aiSpline; // feeds fleet.inl's 384-sample Circuit
    bool flashFlood;    // true for Sawgrass Ridge creek-flood override
};
```

---

## 6. AI Racers, Fair Pacing & Zero-Token Banter `[Proposed Racing Mode]`

### 6.1 Deterministic 120 Hz AI Pack (`race_ai.inl`)
- **6-Racer Grid (Player + 5 AI, expandable to 8):** Reuses Build 10's existing cast (`locals.inl`):
  - **Kip** — Tricked-out gold **Turbo Banana Boat** (aggressive blocker, loves drafting and bumping).
  - **Jo Bell** — Classic **Pink Flamingo** (cleanest apex lines, takes Lap 2 shortcuts immediately).
  - **Paz** — **Blacktip Orca** (heavyweight wave-crusher who dominates Lap 3 Back Wall rapids).
  - **Nia** — **Neon Donut Tube** (wild trick-jumper who chains ramps for boost).
  - **Walt** or **June** — Rotating local wildcard (plus **Cleo** / **Ellis** on Pelican Cut & Sawgrass Ridge).
- **Spline + Lane + Wake Steering:** Each AI samples `Circuit::shape(phase + lookahead)`, adds a smooth lateral `laneOffset` (shifting away from obstacles and *toward* the wake cone of the racer ahead to draft), and runs the exact same `HullState` buoyancy & elastic bump-off physics as the player—so AI inflatables visibly bounce, skip, and get shoved sideways.
- **Fair Skill-Band Pacing (No Cheap Teleport Rubber-Banding):** Instead of unfair speed hacks, AI racers use a **capped ±8% throttle/boost discipline band** tied to distance from the player:
  - If an AI falls >45 m behind, it stops wasting boost on corners and takes optimal Lap 2/3 shortcuts (+6% cruise cap).
  - If the pack leader gets >55 m ahead, it eases off boost in choppy straights (-7% cruise cap) while still obeying `topSpeed` and physics limits.
  - On the final 20% of Lap 3, pacing locks to **neutral (0%)** so the player always earns the finish fairly.

### 6.2 Zero-Token Frankie Vale AM 880 Race Commentary & Face-Cam Podium
- **Frankie Vale AM 880 Callouts:** Zero LLM tokens at runtime—use a compact deterministic cue table in `race_hud.inl` triggered by race events (`RaceStart`, `Lap2Surge`, `Lap3BackWall`, `BigBump`, `LeadChange`, `PhotoFinish`). Short, punchy Space Coast storm-radio banners + synth radio-squelch chime.
- **Build 10 Face-Cam Podium:** Reuse Build 10's upgraded facial fidelity (`TownFaces.py` / `locals.inl` expressions) on the 5-second finish screen—showing Mae grinning (or grimacing in 4th) beside Kip/Jo/Paz reacting to the finish order.

---

## 7. Mode Entry, Audio/VFX, Phased Rollout & QA Gate `[Proposed Racing Mode]`

### 7.1 Mode Entry & Replayability
- **Two Frictionless Entry Points:**
  1. **Menu (`station.inl`):** Add `"Inflatable Race"` right beside `"Time trial"` in `Menu::draw` → sub-choices: **Hurricane Cup (3-Circuit Championship)**, **Single Race**, and **Time Trial (Deterministic Ghost Seed)**.
  2. **In-World Pier Buoy (`Palmetto Key`):** A bobbing checkered storm buoy off Jo's pier; pressing `Interact` (`V` / `A`) calls `Session::holdRide()` and drops straight into the starting grid.
- **Deterministic Ghosts:** Because the sim is pure 120 Hz fixed-step, a full 3-lap Time Trial ghost stores only compact `Input` deltas (~12 KB per run), letting players race their own best run or share seed files.

### 7.2 Procedural 48 kHz Inflatable Foley (`sound.cpp`)
Add 4 lightweight oscillators/filters inside `Sound::frame`'s existing 400-sample (800-int16 stereo) 120 Hz loop—zero WAV assets:
1. **E-Jet Pod Whine:** Dual-harmonic triangle + filtered sawtooth pitched by `speed` and `tow.thrust` (smooth electric turbine hum, higher whine during Hydro Boost).
2. **Hollow Vinyl Slap & Skip:** Short 140–220 Hz pitch-drop sine thump + band-passed splash burst when `hullVy` crosses zero on wave landing.
3. **Elastic Bump *BOING / SQUEAK*:** Frequency-modulated rubbery chirp (310 Hz → 620 Hz → 240 Hz over 95 ms) on racer-to-racer bump-off, stereo-panned by impact direction.
4. **Storm Buoy Bell & Boost Ring:** Metallic FM bell harmonic (`f0 = 587 Hz`, inharmonic 2.76× overtone) when threading a buoy gate, plus rising triad shimmer on Boost Ring pickup.

### 7.3 Phased Rollout & Credit Discipline

| Phase | Scope | Files Added / Touched | Exit Criteria |
| --- | --- | --- | --- |
| **Phase A (Core Prototype)** | `InflatableSpec` + `HullState` spring-damper physics, powerslide drift, Pink Flamingo ride, Palmetto Key 3-lap buoy gate loop + mid-race Lap 1/2/3 storm phase overrides | `race.h`, `race_courses.inl`, small hooks in `ride.h`, `ride.cpp`, `play.cpp` | Playable 3-lap solo race on Palmetto Key at locked 120 Hz with working Lap 2 shortcut & Lap 3 flow reversal |
| **Phase B (Pack & Roster)** | All 5 data-driven inflatables (`inflatables.inl`), 5 AI racers on `fleet.inl` splines (`race_ai.inl`), elastic bump-off, wake drafting, procedural vinyl/jet/buoy synth in `sound.cpp` | `inflatables.inl`, `race_ai.inl`, `sound.cpp`, `radio_hud.inl` | 6-racer pack completes 3 laps cleanly with zero stuck AI, working wake drafting, and elastic bump-off |
| **Phase C (Cup, Ghosts & Polish)** | Pelican Cut + Sawgrass Ridge Flash-Flood circuits, 3-race Hurricane Cup scoring, Jet Gator unlock, Time Trial input-seed ghosts, Frankie AM 880 cues, Build 12 trick-for-boost hook | `race_courses.inl`, `station.inl`, `tests/race_checks.inl` | Full 3-circuit Cup playable end-to-end; all deterministic QA checks green |

### 7.4 Explicit Cut List (Scope Guardrails)
- **No online multiplayer / rollback netcode** (local AI pack + deterministic Time Trial ghosts only).
- **No new terrain heightmaps or bespoke building models** (100% reuse of `Palmetto Key`, `Pelican Cut`, `Sawgrass Ridge`).
- **No licensed audio or streamed WAVs** (100% procedural 48 kHz synth in `sound.cpp` / `broadcast.inl`).
- **No per-inflatable physics hacks** (every ride is a pure `InflatableSpec` row).

### 7.5 Deterministic 120 Hz QA Sign-Off Gate (`tests/race_checks.inl`)
Modelled directly on Build 10's headless `tests/ride_checks.cpp`:
1. **Determinism Check:** Running the same seed + input stream twice produces bit-identical finish ticks and positions across all 6 racers.
2. **Zero-Stuck AI Proof:** All 5 AI racers finish 3 laps on all 3 circuits within 210 seconds without getting wedged on `buildings[]` or `fishCamp[]`.
3. **Lap 2/3 Surge Shortcut Proof:** Automated test verifies Lap 1 rejects the dry shortcut gate (`minSurge = 0.75`) and Lap 2 accepts it cleanly.
4. **Elastic Bump-Off Invariant:** Head-on and side-swipe racer collisions never reduce forward speed below 80% and never trigger `Ride::bail()`.
5. **Sandbox Isolation Check:** Entering via `Session::holdRide()` and exiting via `returnToRide()` restores free-roam `Town`, parcels, and storm clock bit-for-bit.
