# Hurricane Party — Build 12 Trick System Plan (1080° × Skate 3 Hybrid)

> **Status:** `[Build 12 Plan]` · **Baseline Audited:** Build 10 (`src/FirstPrint/`) · **Target Engine:** Deterministic 120 Hz C++/D3D11 (`dt = 1.f/120`)
> **Compatibility:** Water e-board (`boardMesh`) + Sawgrass Ridge Mudskipper off-road landboard (`mudskipper`) · Zero input collisions with existing 4 control profiles · Keyboard = Controller parity · Full `Ride::digest()` determinism.

---

## 1. Executive Summary

Build 10's trick system is currently capped at **6 single-hold grabs**, **yaw-only spins**, **5 rail grinds**, and a **cosmetic-only Nollie**. There are no flip tricks, no independent board rotation axes, no body flips or off-axis corks, no multi-grab chaining, no catch/stomp timing, and no live mid-air trick HUD.

Build 12 upgrades Hurricane Party into a **1080° Snowboarding × Skate 3 hybrid** without blowing time or credits on 40 bespoke Blender animations:
- **From 1080° Snowboarding:** Universal pre-wind pop charge on wave crests and ramp lips, committed spin/flip launch off the lip, snappy button-chord grabs with bone/tweak holds, and high-skill landing alignment rewarded with momentum (`Touch.perfect`).
- **From Skate 3:** Directional flick **flip tricks** (Kickflip, Heelflip, Pop Shuvit, 360 Flip / Tre Flip, Varial Kickflip, Impossible) driven by an **independent board local rotation** under Mae's feet, **8 procedural grabs** with **mid-air multi-grab chaining** (up to 3 distinct grabs per air), **4 body flips & corks** (Frontflip, Backflip, Misty 540, Rodeo 540), and manual **catch/stomp timing** (Clean Stomp vs. Sketchy Wobble vs. Bail).

All rider and board visuals are achieved procedurally inside `rider.cpp` and `tumble.inl` (extending `struct Reach` from 6 to 8 poses + adding a 4-float `BoardPose` transform + body-flip pitch/roll tuck curves + Build 10 `HeadPose` facial hooks), keeping Build 12 fast to implement, zero-asset-bottleneck, and 100% deterministic at 120 Hz.

---

## 2. Build 10 Deep Audit (`[In Build 10]`)

Every finding below is verified directly against Build 10's C++ source in `src/FirstPrint/`.

### 2.1 What Exists Today (`[In Build 10]`)

| System | Exact Build 10 Source | Current Behavior |
|---|---|---|
| **Grabs (6)** | `ride.h:200–201`, `ride.cpp:744–748`, `tumble.inl:308–340` | `grabName[] = {"Air","Indy","Melon","Crail","Nose","Tail","Method"}`. Selected via `heldGrab(u) = (u.melon?2:1)+(u.grabBias>0?2:u.grabBias<0?4:0)`. `Reach(grip, tread)` provides 6 procedural poses. Only **one** `run.grip` integer is stored per jump; changing grabs mid-air overwrites `run.grip` and never chains (`if(!hadGrab) ++run.grabs;`). |
| **Spins (Yaw-only)** | `ride.h:381`, `riding_styles.inl:30–75` | Single scalar `Ride::spin` + `Ride::spinRate`. Default/Skate/Kasey profiles accelerate toward `7.42 rad/s` (`8.5 rad/s` when grabbing). `Profile::Snow` ("1080") sweeps stick circle `snow.arc` → `snow.target` at up to `23 rad/s`. |
| **Ollie / Nollie Pop** | `play.cpp:259–265`, `ride.cpp:563–569`, `rider.cpp:634` | Right-stick Y pull-then-flick (`pullTicks = ±23` ticks / 192 ms, thresholds `±0.53` pull → `±0.43` flick) feeds a 13-tick pop buffer (`buffer = 13`, 108 ms). `run.nollie` only applies a `-0.35f * bell((airTime-.107f)*9)` visual pitch dip and `"Nollie "` prefix — no flip, no score bonus, no physics difference. |
| **Grinds (5)** | `ride.h:202`, `tow.inl:537–580`, `radio_hud.inl:2–5` | `GrindKind { Straight, NosePress, TailPress, BoardSlide, BackSlide }` auto-selected by deck yaw / crossing / steer on entry. Named `50-50`, `Nose press`, `Tail press`, `Boardslide`, `Backslide`. |
| **Board & Body Rig** | `rider.cpp:603–655` | `boardMesh(m, board, ...)` and `mudskipper(m, r, board, ...)` inherit a single `Pose q` constructed from `yaw + spin + run.angle`, `pitch`, and `bank`. Zero independent board roll/pitch/yaw axes for flips. |
| **Scoring & Multiplier** | `tow.inl:515–536` | `value = grinding ? 80 + (heldSide==Straight?0:30) : lastLanding.style + abs(run.turns)*65 + (run.grip?55:0)`. Capped at `4x` (`std::min(++run.count, 4)`). No trick variety/freshness decay, no multi-grab bonus, no flip-in/flip-out rail bonuses. |
| **HUD & Trick Feed** | `play.cpp:724–727`, `radio_hud.inl:6–13, 114` | Single `std::string Session::trick` updated only on `Land` or `Grind` events. No live airborne trick ticker, no combo stack, no catch/alignment indicator. |
| **Event Bitmask** | `ride.h:168–173` | `enum Event : unsigned` already occupies bits `0..30` (`Dressed = 1u<<30`), leaving only **1 free bit** (`1u<<31`). |
| **Audio & Haptics** | `sound.cpp:159–165`, `play.cpp:310–340` | Generic `Jump`/`Land`/`Grind` triggers only. No flick-pop crack, spin whoosh, grab slap, catch stomp vs. sketchy wobble, or combo escalation chime. |
| **Control Bindings** | `play.h:12–28`, `play.cpp:176–305` | 20 rebindable `Action` slots across 4 profiles (`Default`, `Skate`, `Kasey`, `1080`). Note: `Raw::decode` (`play.cpp:176–185`) saves `flickY` from `sThumbRY` but discards raw signed `flickX` (only clamping `RSLeft`/`RSRight`). |

### 2.2 Core Bottlenecks Making Tricks Feel Limited (`[In Build 10]`)

1. **Single-Axis Air Physics:** Only `spin` (yaw) integrates in air; `pitch` and `bank` are passive/cosmetic, making Frontflips, Backflips, Misty, and Rodeo corks structurally impossible.
2. **Board Welded to Feet:** `Pose board` is copied directly from rider `Pose q`, so the board can never kickflip, heelflip, shuvit, or impossible independently beneath Mae.
3. **One Grab Slot Per Jump:** `run.grip` is a single `int`; holding Grab + tapping OtherGrab or switching stick direction silently replaces the previous grab instead of chaining.
4. **No Gesture Vocabulary on Right Stick:** `Raw::decode` only tracks 1D `flickY` (`pullTicks`) for Ollie/Nollie; 2D stick sweeps (quarter-circle Tre Flip, diagonal Kickflip/Heelflip, left/right Shuvit) are not recognized.
5. **No Catch/Stomp Skill Loop:** Landings only check yaw alignment (`touchdown(error/rad, held, ...)`) — holding a grab into touchdown is an instant bail, and there is no active board-catch timing window.
6. **Silent Mid-Air Feedback:** Players see zero trick confirmation until after landing (`play.cpp:726`), killing the moment-to-moment dopamine of Skate 3 and 1080°.

---

## 3. Build 12 Trick System Architecture (`[Build 12 Plan]`)

### 3.1 Design Philosophy: 1080° Snowboarding × Skate 3

| Pillar | Inspiration | Hurricane Party Implementation |
|---|---|---|
| **Pre-Wind & Lip Commitment** | 1080° Snowboarding | Holding Pop/Crouch or pulling RS-Down charges `popCharge` (0→1 over 71 ticks, sweet spot 55–104 ticks). Releasing at a wave crest (`crestLoad`) or ramp lip (`Wood`) converts preload into extra vertical lift + faster initial spin/flip authority. |
| **Directional Flip Tricks** | Skate 3 | 2D Right-Stick flick patterns (or keyboard flick chords) launch 6 distinct flip tricks with independent board rotation (`BoardPose`) beneath Mae's feet. Works identically on water e-board and Mudskipper landboard. |
| **Multi-Grab Chaining & Tweaks** | 1080° + Skate 3 | 8 distinct procedural grabs (`GrabId`) triggered via Grab / OtherGrab + Left-Stick direction. Releasing one grab and hitting a second/third mid-air chains them (up to 3 unique grabs per air). Holding a grab >24 ticks **tweaks/bones** it for +35% points and exaggerated pose extension. |
| **Body Flips & Off-Axis Corks** | 1080° + Skate 3 | Holding `Technique` (or LT/Shift in air) + LS Up/Down commits to Frontflip / Backflip; combining with yaw spin launches **Misty 540** (frontflip + spin) or **Rodeo 540** (backflip + spin). |
| **Active Catch & Stomp** | Skate 3 + 1080° | Flipping boards require a **Catch** (release stick / tap Edge or automatic late catch on Easy/Medium) when `|flipRoll|` and `|shuvYaw|` are within `±28°` of flat. Clean Catch + aligned landing = **Stomp** (+25% value, speed burst, `Touch.perfect`). Late/off-angle = **Sketchy** (0.5× value, wobble). Uncaught = **Bail**. |
| **Build 11 Synergy** | Hurricane Party | Feeds directly into Build 11's haul-weighted uncapped multiplier, roof-edge grinds (Flip-In 1.35×, Flip-Out 1.25×), and Frankie's Storm Radio callouts for big stomps/bails. |

---

### 3.2 Complete Build 12 Trick Catalog (`[Build 12 Plan]`)

#### A. Independent-Board Flip Tricks (6)

| Trick | Controller (RS Gesture) | Keyboard Chord | Board Rotation (`BoardPose`) | Base Pts | Min Air |
|---|---|---|---|---|---|
| **Kickflip** | Down → Flick Up-Left (NW) | `Space` + `Q` (or `S→W+A` tap) | `flipRoll = -360°` (toe-side barrel) | 120 | 0.42 s |
| **Heelflip** | Down → Flick Up-Right (NE) | `Space` + `E` (or `S→W+D` tap) | `flipRoll = +360°` (heel-side barrel) | 120 | 0.42 s |
| **Pop Shuvit** | Down → Scoop Left or Right (90° arc) | `Space` + `A` or `D` flick | `shuvYaw = ±180°` (flat spin) | 100 | 0.36 s |
| **Varial Kickflip** | Down → Scoop Left + Flick Up-Left | `Space` + `Q` + `A` | `flipRoll = -360°`, `shuvYaw = -180°` | 180 | 0.52 s |
| **360 Flip (Tre Flip)** | Down → 180° Scoop Left-to-Up-Left | `Space` + `Q` + `S→W` | `flipRoll = -360°`, `shuvYaw = -360°` | 260 | 0.62 s |
| **Impossible** | Down → Full 270° Back-Scoop to Up | `Space` + `C` + `W` (or `Shift+Space+W`) | `flipPitch = +360°` (vertical wrap) | 280 | 0.65 s |

*Nollie / Switch Modifiers:* Starting any flick from RS-Up (or holding `Nollie` modifier on KB) performs the **Nollie** variant (`1.20×` score); performing in `run.switchFeet` adds **Switch** (`1.25×` score). Both stack (`Switch Nollie Tre Flip` = `1.50×`).

#### B. Procedural Grabs & Tweak Holds (8 — Up to 3 Chained Per Jump)

| Grab | Controller Input (Air) | Keyboard Input (Air) | Procedural `Reach` Pose (`tumble.inl`) | Tweak Bonus (>0.20 s) | Base Pts |
|---|---|---|---|---|---|
| **Indy** `[In B10]` | `Grab` + Neutral/Right | `X` | Rear hand to toe-side middle rail | Bone front leg (`+35%`) | 60 |
| **Melon** `[In B10]` | `OtherGrab` + Neutral/Left | `C` | Lead hand behind front leg to heel rail | Extend rear leg (`+35%`) | 65 |
| **Crail** `[In B10]` | `Grab` + LS Up | `X` + `W` | Rear hand reaches across to nose | Poke tail out (`+35%`) | 75 |
| **Nose** `[In B10]` | `OtherGrab` + LS Up | `C` + `W` | Lead hand locks onto nose tip | Pull nose vertical (`+35%`) | 70 |
| **Tail** `[In B10]` | `Grab` + LS Down | `X` + `S` | Rear hand locks onto tail tip | Lean back deep (`+35%`) | 70 |
| **Method** `[In B10]` | `OtherGrab` + LS Down | `C` + `S` | Lead hand heel-rail, deck cranked behind hips | Arch back + kick (`+45%`) | 95 |
| **Mute** `[New B12]` | `Grab` + LS Left (frontside) | `X` + `A` | Lead hand reaches to toe-side rail near nose | Tuck knees tight (`+35%`) | 75 |
| **Stalefish** `[New B12]` | `Grab` + LS Right (backside) | `X` + `D` | Rear hand behind rear leg to heel-side rail | Bone front leg (`+40%`) | 85 |
| **Japan Air** `[New B12]` | `OtherGrab` + LS Right (or Tap Both) | `C` + `D` (or `X+C`) | Lead hand mute-grab, knees bent & board pulled vertical behind back | Full arch tweak (`+50%`) | 110 |

*(Note: Build 10 had 6 grabs; adding Mute, Stalefish, and Japan Air brings the total to 9 total grab states including `Air=0`, i.e., **8 active grabs** if we fold Crail into `Grab+Up` and Nose into `OtherGrab+Up`, or 9 active grabs total — zero extra buttons required because LS Left/Right were previously ignored by `heldGrab`!)*

#### C. Body Flips & Off-Axis Corks (4)

| Trick | Controller Input (Air) | Keyboard Input (Air) | Physics Axes | Base Pts | Min Air |
|---|---|---|---|---|---|
| **Frontflip** | Hold `Technique` (or LT) + LS Up | Hold `G` (or `Shift`) + `W` | `bodyPitch += +360°` (`pitchRate = +6.8 rad/s`) | 220 | 0.72 s |
| **Backflip** | Hold `Technique` (or LT) + LS Down | Hold `G` (or `Shift`) + `S` | `bodyPitch += -360°` (`pitchRate = -6.8 rad/s`) | 240 | 0.72 s |
| **Misty 540** | Hold `Technique` + LS Up-Diag + Spin | Hold `G` + `W` + `Q/E` | `bodyPitch +360°` + `spin ±540°` + `bodyRoll ±35°` | 380 | 0.88 s |
| **Rodeo 540** | Hold `Technique` + LS Down-Diag + Spin | Hold `G` + `S` + `Q/E` | `bodyPitch -360°` + `spin ±540°` + `bodyRoll ∓40°` | 410 | 0.88 s |

---

### 3.3 Exact Control Mapping & Zero-Collision Guarantee (`[Build 12 Plan]`)

Verified against `play.h:12–28` (`Action` enum and `stockProfiles`):
- **All 20 existing `Action` bindings remain untouched** across `Default`, `Skate`, `Kasey`, and `1080` profiles.
- **No new `Action` slots required** — Build 12 extends `Raw::decode` to preserve signed `flickX = curve(g.sThumbRX, .18f)` alongside `flickY = curve(g.sThumbRY, .2f)` and uses context-aware airborne states:
  - **On Water / Dirt / Wood (Grounded):** `Edge` (LT / Shift) = carve edge bite; `Pop` (A / Space / RS Flick) = pre-wind crouch charge; `Drive` / `Brake` = throttle / brake; `TowSwitch` / `Interact` / `Jet` / `Tune` = completely untouched.
  - **At Takeoff (Last 18 ticks / 150 ms before lip or pop release):** 2D Right-Stick gesture ring buffer (`TrickInputBuffer`) classifies Ollie, Nollie, Kickflip, Heelflip, Pop Shuvit, Varial Kickflip, Tre Flip, or Impossible. Keyboard players trigger the exact same `FlipId` via `Space` + direction/spin tap within the 12-tick takeoff window (zero stick disadvantage!).
  - **In Air (`contact == Air`):**
    - `Grab` / `OtherGrab` + 4-way LS (`Up/Down/Left/Right` or `W/S/A/D`) = all 8–9 grabs; release & press again to chain up to 3 grabs.
    - `Technique` (or `Edge` when no grab held) + LS Up/Down = Frontflip / Backflip; + Spin = Misty / Rodeo.
    - **Catch / Stomp:** Releasing active flip/grab OR tapping `Edge` (LT / Shift) when board is within `±28°` of flat locks the catch and primes `Touch.perfect`.
  - **One-Stick Accessibility Mode (`opts.oneStick`):** Preserved! In `oneStick` mode, tapping `Pop` + LS direction on takeoff triggers Kickflip/Heelflip/Shuvit cleanly without requiring the Right Stick.

---

### 3.4 Deterministic 120 Hz Data Structures & State Machine (`[Build 12 Plan]`)

Create a new header/inline module `src/FirstPrint/tricks.inl` included from `ride.cpp` (matching `riding_styles.inl` and `tow.inl` conventions), plus minimal additions to `ride.h`.

```cpp
// ride.h additions (deterministic, fixed-size, zero heap allocations)
enum class FlipId : uint8_t { None, Kickflip, Heelflip, Shuvit, VarialFlip, TreFlip, Impossible, Count };
enum class BodyFlipId : uint8_t { None, Frontflip, Backflip, Misty, Rodeo, Count };
enum class CatchGrade : uint8_t { None, Stomp, Clean, Sketchy, Bail };

enum TrickEvent : uint32_t {
    TE_FlipLaunch  = 1u << 0,
    TE_FlipCatch   = 1u << 1,
    TE_GrabStart   = 1u << 2,
    TE_GrabChain   = 1u << 3,
    TE_GrabTweak   = 1u << 4,
    TE_BodyFlip    = 1u << 5,
    TE_Stomp       = 1u << 6,
    TE_Sketchy     = 1u << 7,
    TE_FlipInGrind = 1u << 8,
    TE_FlipOutGrind= 1u << 9,
};

struct BoardPose {
    float flipRoll = 0.f;   // radians around board local Z (Kickflip / Heelflip)
    float shuvYaw  = 0.f;   // radians around board local Y (Shuvit / Tre Flip)
    float flipPitch= 0.f;   // radians around board local X (Impossible / Ollie pop)
    float dropOff  = 0.f;   // vertical separation below Mae's feet (0..0.28 m)
};

struct TrickStep {
    uint8_t kind = 0;       // 1=Flip, 2=Grab, 3=BodyFlip, 4=Spin, 5=Grind
    uint8_t id   = 0;       // FlipId / GrabId / BodyFlipId / GrindKind
    uint8_t flags= 0;       // bit0=Nollie, bit1=Switch, bit2=Tweaked, bit3=Stomp
    uint16_t basePoints = 0;
};

struct AirTrickState {
    // Active flip trick
    FlipId activeFlip = FlipId::None;
    float flipProgress = 0.f;     // 0..1 normalized rotation
    float flipTargetRoll = 0.f, flipTargetShuv = 0.f, flipTargetPitch = 0.f;
    bool flipCaught = false;
    bool flipNollie = false;
    BoardPose board{};

    // Multi-grab chaining (up to 3 distinct grabs per jump)
    std::array<uint8_t, 3> grabChain{};
    uint8_t grabChainCount = 0;
    uint16_t grabHoldTicks = 0;
    bool grabTweaked = false;

    // Body flip / cork angular state
    BodyFlipId bodyFlip = BodyFlipId::None;
    float bodyPitch = 0.f, bodyPitchRate = 0.f;
    float bodyRoll  = 0.f, bodyRollRate  = 0.f;
    int completedFlips = 0;

    // Catch & landing quality
    CatchGrade catchGrade = CatchGrade::None;
    int catchTick = -1000;
    int stompStreak = 0;

    // Combo ring & freshness memory (fixed-size, deterministic)
    std::array<TrickStep, 16> combo{};
    uint8_t comboCount = 0;
    std::array<uint16_t, 4> recentTrickKeys{}; // last 4 trick IDs for freshness decay
    uint8_t recentCursor = 0;
    uint32_t trickEvents = 0;
};
```

#### Fixed-Step 120 Hz Update Rules (`tricks.inl`)
1. **Input Gesture Ring Buffer (18 ticks / 150 ms):** Each tick stores `{ int8_t rx, ry; uint8_t flags; }` quantized to `[-100, 100]` inside `Controls` (or `Input` carries the resolved `FlipId requestedFlip` + `bool catchTap` so simulation stays purely a function of `Input` per tick — zero hidden state outside `Ride::digest()`!).
2. **Flip Progression:** On `Ride::jump()`, if `u.requestedFlip != FlipId::None`, set target rotations (`±tau` roll/shuv/pitch) and angular speed `omega = target / durationTicks` (42–66 ticks depending on trick). Each air tick advances `flipProgress`, computes `BoardPose`, and raises `board.dropOff = 0.24f * sin(pi * flipProgress)`.
3. **Catch Window:** When `flipProgress >= 0.82f` (within `±28°` of flat) and player releases flip stick or taps `Edge` (or auto-catches at `0.98f` on `Difficulty::Easy`), `flipCaught = true`, `BoardPose` snaps smoothly to zero over 6 ticks, `catchGrade = Stomp` (if `0.90..1.05`) or `Clean` (`0.82..1.12`), firing `TE_FlipCatch | TE_Stomp`.
4. **Multi-Grab Chaining:** On each new grab press in air (only allowed once `activeFlip == None || flipCaught`), if `grip` is not already in `grabChain[0..grabChainCount-1]` and `grabChainCount < 3`, append it, increment `grabChainCount`, and emit `TE_GrabChain` (+15% chain bonus per unique grab). Holding `grabHoldTicks >= 24` sets `grabTweaked = true` and emits `TE_GrabTweak`.
5. **Body Flips & Corks:** Holding `Technique` + pitch input integrates `bodyPitchRate` up to `±6.8 rad/s` (auto-tucking Mae). Releasing near upright (`|wrap(bodyPitch)| < 0.48 rad`) damps pitch smoothly toward landing slope; landing inverted (`|wrap(bodyPitch)| > 0.78 rad`) triggers `bail(Wipe::Landing)`.
6. **Freshness Decay & Scoring:** Each trick computes a `trickKey = (kind<<8)|id`. Counting occurrences `n` in `recentTrickKeys[0..3]` applies `freshness = {1.0f, 0.70f, 0.45f, 0.25f}[std::min(n, 3)]`. On landing or grind entry:
   - `Flip-In Grind` (caught flip within 24 ticks of `rails()` lock): `1.35×` multiplier + `TE_FlipInGrind`.
   - `Flip-Out Grind` (flip launched from `contact == Rail`): `1.25×` multiplier + `TE_FlipOutGrind`.
   - `Stomp` landing: `1.25×` + `drive = sat(drive + 0.08f)` + `speed += 1.4f` (capped at `maxSpeed`).
   - `Sketchy` landing: `0.50×`, resets `stompStreak`, adds 20-tick visual wobble.
7. **Determinism (`Ride::digest()`):** Hash all `AirTrickState` floats/ints/arrays into `Ride::digest()` in `ride.cpp:842`. Because `Input` carries resolved `requestedFlip` and `catchTap`, 30/60/120 Hz display framerates produce bit-identical simulation digests.

---

### 3.5 Procedural Rider, Board & Facial Animation (`[Build 12 Plan]`)

Zero bespoke Blender animations needed — 100% procedural in `rider.cpp` and `tumble.inl`:
- **Independent Board Quaternion/Basis (`rider.cpp:638–655`):** Build `Pose board` from `localBoard` by applying `airTrick.board.flipRoll`, `shuvYaw`, `flipPitch`, and `-q.y * dropOff` BEFORE calling `mudskipper(m, r, board, ...)` or `boardMesh(m, board, ...)`. Because both the e-board and Mudskipper take `const Pose& board`, **every flip trick works on both boards for free**.
- **Leg Pop & Catch Separation (`rider.cpp:232–285`):** During `!flipCaught && activeFlip != None`, lift Mae's feet `+0.18f * sin(pi * flipProgress)` in `q.y` so the board visibly spins cleanly beneath her soles, then snap knees into a compressed absorb squat on `TE_FlipCatch`.
- **8–9 Procedural Grabs (`tumble.inl:308–340`):** Add `Mute`, `Stalefish`, and `Japan Air` cases to `struct Reach` (15 lines of C++), plus multiply `move.bank`, `move.hinge`, and `move.freeArm` by `1.0f + 0.35f * tweakBlend` when `grabTweaked` is active.
- **Body-Flip Tuck (`rider.cpp:620–645`):** Apply `bodyPitch` and `bodyRoll` around Mae's center of mass (`hip`) rather than the board bottom so Frontflips, Backflips, Misty, and Rodeo corks rotate naturally around her torso with tucked knees.
- **Build 10 Facial Reaction Hooks (`rider.cpp:785–820`):** Drive `HeadPose` expression weights from `AirTrickState`: focused brow + clenched jaw during `bodyFlip != None` or mid-flip, wide grin on `TE_Stomp` (`tick - catchTick < 60`), wince on `TE_Sketchy`.

---

### 3.6 Feedback, Audio, Camera & HUD (`[Build 12 Plan]`)

- **Live Mid-Air Trick Ticker (`radio_hud.inl`):**
  - Replace single post-landing `game.trick` string with a 2-line dynamic ticker at bottom-center:
    - Line 1 (Active Chain): e.g., `Nollie Tre Flip → Method (Tweaked) + Backflip`
    - Line 2 (Live Points × Multiplier + Freshness): e.g., `840 × 5  ·  STOMP READY`
  - Subtle arc gauge around/below the ticker during flips/body-flips showing landing alignment (green zone = Stomp, amber = Sketchy, red = Bail), auto-hidden when grounded.
- **Procedural Synth Foley (`sound.cpp`):**
  - `TE_FlipLaunch`: Crisp 18 ms high-passed wood/composite pop snap (1.8 kHz click + 240 Hz thump).
  - Air Whoosh: Continuous band-pass wind noise modulated by `abs(spinRate) + abs(bodyPitchRate)`.
  - `TE_GrabStart` / `TE_GrabChain`: Short neoprene/rail slap + ascending pentatonic harmonic chime on 2nd/3rd chained grab.
  - `TE_Stomp`: Tight sub-bass punch + crisp water/dirt slap; `TE_Sketchy`: detuned scrape/wobble.
- **Micro Camera Juice (`chase.cpp`):**
  - +3.5° transient FOV punch on `TE_FlipLaunch` / `TE_Stomp`, subtle roll follow (max 4°) during Misty/Rodeo corks.
  - **Accessibility:** Automatically clamped to 0° roll / 0° FOV spike when `opts.steady` (Steady Camera) or `opts.lowFlash` (Reduced Flash) is enabled.

---

## 4. Build 12 Implementation Sprints, Cut List & QA Gate (`[Build 12 Plan]`)

### 4.1 Ordered Implementation Sprints

| Sprint | Scope | Files Touched | Exit Check |
|---|---|---|---|
| **S1: Input Buffer & Flick Recognizer** | Add `flickX` to `Raw::decode`; build 18-tick deterministic 2D flick recognizer + KB chord parity; add `requestedFlip` & `catchTap` to `Input`. | `play.h`, `play.cpp`, `ride.h` | Unit test in `tests/stick_checks.inl` verifies all 6 flips on both pad and keyboard with ≥95% gesture recognition and 0 false triggers during normal carving. |
| **S2: Independent Board Flip Engine** | Create `tricks.inl`; wire `BoardPose` into `Ride::step`, `Ride::jump`, and `rider.cpp` (`boardMesh` + `mudskipper`); add leg separation & catch snap. | `tricks.inl`, `ride.cpp`, `rider.cpp` | Visual & tick-test verification of all 6 flip tricks on both water e-board and Mudskipper landboard. |
| **S3: 8–9 Grabs, Chaining & Tweaks** | Extend `struct Reach` in `tumble.inl` with Mute, Stalefish, Japan Air + tweak bone-out; implement 3-grab chain tracking in `AirTrickState`. | `tumble.inl`, `tricks.inl`, `ride.cpp` | Multi-grab chain test: Indy → Method (Tweaked) → Japan Air in one jump awards 3 distinct entries + tweak bonus. |
| **S4: Body Flips, Corks & Catch Timing** | Add `bodyPitch`/`bodyRoll` physics, Frontflip/Backflip/Misty/Rodeo detection, `CatchWindow` (Stomp/Clean/Sketchy/Bail), Flip-In/Out grinds, freshness decay. | `tricks.inl`, `ride.cpp`, `tow.inl`, `rider.cpp` | `tests/ride_checks.cpp` verifies Stomp boost, Sketchy 0.5×, Inverted Bail, Flip-In 1.35×, and freshness decay curve. |
| **S5: HUD, Synth Foley, Camera & Face** | Live combo ticker + alignment arc in `radio_hud.inl`; `trickEvents` synth SFX in `sound.cpp`; camera juice in `chase.cpp`; Build 10 `HeadPose` face hooks. | `radio_hud.inl`, `sound.cpp`, `chase.cpp`, `rider.cpp` | Playtest check: instant visual/audio clarity mid-air; `opts.steady` & `opts.lowFlash` respected. |
| **S6: Determinism & Parity QA Gate** | Hash full `AirTrickState` in `Ride::digest()`; run full `checks.cpp` suite across 30/60/120 Hz and all 4 profiles (`Default`, `Skate`, `Kasey`, `1080`). | `ride.cpp`, `tests/ride_checks.cpp`, `tests/stick_checks.inl` | 100% bit-exact `digest()` match across framerates; 0 regressions across all existing Build 10 tests. |

### 4.2 Explicit Cut List (Protect Credits & Schedule)

- **No bespoke Blender trick animations** — all grabs, flips, and corks are 100% procedural in `rider.cpp` / `tumble.inl`.
- **No manual/flatland balance meter** (save Manuals/Reverts for Build 13 if needed; Build 12 focuses on air, lip, and rail-transfer tricks).
- **No custom trick-editor UI or trick-remapping matrix** — keep the 4 clean profiles and standard rebindable `Action` list.
- **No multiplayer trick-battle networking** — single-player deterministic sandbox first.
- **No new `Event` bits crammed into 32-bit `Ride::events`** — keep `trickEvents` isolated in `AirTrickState`.

### 4.3 Build 12 QA & Playtest Acceptance Thresholds

1. **Determinism Gate:** Identical `Input` replay yields bit-identical `Ride::digest()` at 30, 60, and 120 Hz display rates.
2. **Keyboard = Controller Parity:** Every flip trick (6), grab (8–9), body flip/cork (4), and catch/stomp is 100% executable on both Xbox controller and keyboard with identical max score potential.
3. **Gesture Accuracy:** ≥95% intended recognition on Kickflip / Heelflip / Shuvit / Tre Flip / Impossible in synthetic stick sweep tests; <1% accidental flips during aggressive carving.
4. **Input Zero-Regression:** All 20 existing `Action` bindings and all 4 profiles (`Default`, `Skate`, `Kasey`, `1080`) pass `keys_nine.inl` and `stick_checks.inl` unchanged.
5. **Dual-Board Parity:** All tricks render and score cleanly on both Palmetto Key water e-board and Sawgrass Ridge Mudskipper landboard.
6. **Feel & Stickiness Playtest:** A 5-minute free-ride session naturally produces 4+ move chains (e.g., `Nollie Kickflip → Roof Boardslide → Flip-Out → Method + Backflip Stomp`) with unmistakable mid-air feedback and zero camera sickness under `opts.steady`.
