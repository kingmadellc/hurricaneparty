# Hurricane Party — Proximity Region Unlocks, World Realism Pass & Mae/Finley Rename Plan

**Status:** Planning spec grounded in Build 10 source audit (`FirstPrint/`)  
**Legend:** `[In Build 10]` = verified in current Build 10 codebase · `[Planned]` = proposed for Build 11 / Build 12 implementation  
**Protagonist & Companion:** **Mae** (renamed from Rae) & **Finley** (grey Labrador, renamed & remodeled from Biscuit)

---

## Executive Summary

| Track | Current State `[In Build 10]` | Target State `[Planned]` | Primary Files Touched |
| --- | --- | --- | --- |
| **1. Proximity Region Unlocks & Cinematics** | Regions (`Pelican Cut`, `Sawgrass Ridge`) are unlocked via a text menu at the gym Recovery Crew counter (`market.inl`). | Diegetic border buoy gates & barricades with a non-intrusive proximity HUD card (`radio_hud.inl`), 1-button unlock, and an RTX 4090 / match-cut unlock cinematic per region. | `regions.h`, `journey.inl`, `market.inl`, `radio_hud.inl`, `fieldbook.inl`, `play.cpp` |
| **2. Visual Realism Pass (Gym Guitarist, NPCs, Boats)** | Gym guitarist (`Kit`) has broken non-orthonormal guitar basis & 4 cm hand-to-guitar collisions (`locals.inl`, `after_hours.inl`); non-main NPCs use low-poly primitives; 5 patrol boats use 5-station quad hulls with no wakes. | Zero-collision anchored IK guitar rig, shared B10+ Blender head/body rig + `Dermis` shading for all 19 NPCs, and 12-station detailed boats with dynamic wakes, bow spray, and wet-hull PBR shading. | `locals.inl`, `after_hours.inl`, `finds.inl`, `Art/TownFaces.py`, `waterfront.inl`, `chase.cpp`, `island.hlsl` |
| **3. Canon & Codebase Rename (Rae -> Mae, Biscuit -> Finley)** | 89 `Rae` lines (28 files), 59 `Biscuit` lines (31 files), plus **14 existing `Mae` lines** (7 files) for the Pelican Cut angler NPC. | Disambiguate Pelican Cut NPC (`Mae` -> `Cora`), safely rename protagonist to **Mae** and dog to **Finley** with zero save breakage, and remodel Finley into a realistic silver-grey Labrador. | `fleet.h`, `locals.inl`, `wardrobe.h`, `fitting_room.inl`, `station.inl`, `biscuit.inl`, `first_friend.h`, `radio_hud.inl`, `Art/Rae.py` |

---

## Track 1: Proximity-Based Region Unlock UI/UX & Unlock Cinematics

### 1.1 Build 10 Audit `[In Build 10]`

Regions are currently purchased/unlocked through the **Recovery crew** menu tab (`Page::Market`) inside the gym counter (`docks[town.hub()]`):

- **Menu UI (`market.inl:8–15, 29–80`):** Lists `"Mudskipper e-skate"`, `"Pelican Cut"`, and `"Sawgrass Ridge"` under `LOCAL ROUTES` inside the gym recovery counter.
- **Unlock & Eligibility Logic (`journey.inl:3–41`):**
  - `Town::favors(Region)` counts unique returns, trips, photo prints (`bestPrint > 30`), and ridge crossings.
  - `Town::canOpen(Region area)` checks `support() >= needed()` (2 favors for the first route, 5 total + at least 1 favor outside Palmetto Key for the second) AND `wheels == 1` for `Ridge` (Sawgrass Ridge).
  - `Town::cooperate(Coop op)` handles `GetWheels` (1 loose bell or 6 credits) and `OpenPelican` / `OpenRidge` (sets bit in `Town::opened`).
- **Travel & Switching (`journey.inl:46–56`, `ledger.inl:186–187`, `fieldbook.inl:153–175`, `play.cpp:488–510`):** Once a bit is set in `Town::opened`, the player selects the row a second time (or uses `Page::Routes` on the Field Map) to call `Ride::changeRegion(area)`.

**Why it feels disconnected:** Unlocking a physical coastline or ridge from an indoor counter breaks exploration flow and hides *why* a region needs specific gear (like the Mudskipper off-road landboard).

---

### 1.2 Diegetic Proximity Unlock System `[Planned]`

Replace indoor gym purchases with physical world-space border gates that present unlock requirements the moment **Mae** approaches them.

#### World-Space Border Gates (`regions.h`)

Add a data-driven `BorderGate` table in `regions.h` so existing and future regions share one trigger, barricade, and cinematic pipeline:

| Border Crossing | Approximate World Coords | Visual Barricade / Landmark | Requirements | Unlock Behavior |
| --- | --- | --- | --- | --- |
| **Palmetto Key -> Pelican Cut** | North-West channel exit (`x = -75, z = 225`) | Twin flashing yellow-teal storm channel buoys + floating orange containment boom | 2 Favors (no special board) | Boom chain drops below waterline; channel lights flip amber -> mint green; triggers **CS-02**. |
| **Key / Pelican -> Sawgrass Ridge** | North-East mud-flat causeway (`x = 78, z = 235`) | Storm-felled cypress barricade + high-water stanchions + Mudskipper tread decal | 5 Total Favors (1 outside Key) **+ Mudskipper e-skate** | Cypress gate clears; Mae swaps onto Mudskipper; triggers **CS-03**. |
| **Region 4: Mangrove Basin** *(Future)* | South-East reef gap | Sunken pilings + storm-surge siren mast | Region 2–3 favors + **Reinforced Hull / Foil Fin** | Pilings part; triggers **CS-04**. |
| **Region 5: Eye Wall Causeway** *(Future)* | North outer breakwater | Collapsed drawbridge + hurricane beacon | Region 4 favors + **Storm Thruster / Tow Winch** | Drawbridge ramps lock; triggers **CS-05**. |

#### Trigger Zones & Hysteresis

1. **Outer Beacon Zone (`d <= 28 m`):** World buoy lights pulse faster; Frankie plays a short one-shot Storm Radio teaser (`broadcast.inl`) naming the region and what is blocking it.
2. **Active Proximity Card Zone (`d <= 16 m`):** Non-intrusive HUD card slides in on the lower-center / upper-right safe margin via `radio_hud.inl`. Gameplay, steering, and camera remain 100% live (no modal freeze).
3. **Soft Boundary Cushion (`d < 6 m` while locked):** Gentle opposing water current (or mud-berm deceleration) nudges Mae back without triggering a harsh `Spill` crash.

#### Sleek Proximity UI/UX Card Spec (`radio_hud.inl`)

- **Header:** Region Name + 1-line terrain tagline (e.g., *Sawgrass Ridge — Three streams & mud-flat climbs*).
- **Status Tag:** `READY TO UNLOCK` (mint), `GEAR REQUIRED` (amber), or `LOCKED` (neutral).
- **Requirement Rows (max 2–3 compact lines):**
  - Favors progress: e.g., `Favors: 5 / 5` (checkmark) or `Favors: 3 / 5 (1 needed outside Key)`.
  - Gear check: e.g., `Mudskipper e-skate: OWNED` or `Mudskipper e-skate: MISSING (1 bell or 6 credits at Paz's / Recovery Crew)`.
- **1-Button Contextual Prompt:**
  - If `town.canOpen(gate.target)`: **`[A] / [Enter] Unlock & Cross`** -> calls `town.cooperate(gate.op)`, plays unlock cinematic, and calls `changeRegion(gate.target)`.
  - If missing gear (e.g., Mudskipper): **`[Y] / [M] Pin Paz's / Recovery Shop`** -> sets compass bearing straight to where Mae can acquire the gear.
  - If already unlocked: **`[A] / [Enter] Cross to <Region>`** (seamless instant border cross).

#### Clean Gym Menu Deprecation (Zero Save Breakage)

- **Remove from `market.inl`:** Hide the `LOCAL ROUTES` header and the `OpenPelican` / `OpenRidge` rows from the gym Recovery Crew menu.
- **Keep in `market.inl`:** Retain `TakeHome`, `SwapBell`, `SellWood`, and `GetWheels` (Mudskipper e-skate trade/purchase — also cross-accessible from Paz's waterfront workboat/shop).
- **Save-File Compatibility:** Do **not** renumber `Coop` enum values (`OpenPelican`, `OpenRidge`) or alter `Town::opened`, `Town::wheels`, or `Town::region`. Existing Build 9/10 profiles load cleanly; any already-opened region stays fast-travelable from `fieldbook.inl` (`Page::Routes`) AND at its physical border gate.

---

### 1.3 Associated Region Unlock Cinematics `[Planned]`

Each border unlock triggers a compact, high-impact Fortnite-grade stinger rendered via the hybrid **RTX 4090 pre-rendered 1080p60 MP4 + 80 ms match-cut** pipeline (with an in-engine spline flyover fallback during early iteration):

| Cinematic ID | Trigger | Duration | Story Beat (Featuring Mae & Finley) | Match-Cut Handoff |
| --- | --- | --- | --- | --- |
| **CS-02: "Breaking the Boom"** | Unlocking **Pelican Cut** at NW channel gate | 12–15 s | Mae throttles up to the flashing channel buoys; the containment boom drops into the chop; Frankie crackles over Storm Radio (*"Channel's clear, Mae—watch the fish camp pilings!"*); camera sweeps low over stilt cottages & dry docks while **Finley** barks from the sled. | 80 ms cross-dissolve into live Pelican Cut water heading north at 11 m/s. |
| **CS-03: "Mudskipper Drop"** | Unlocking **Sawgrass Ridge** at NE causeway | 15–18 s | Mae skims onto the red-clay ramp, steps onto the 4-motor **Mudskipper** e-skate as its hub motors spool up; **Finley** hops onto the rear grip pad; a roostertail of storm mud arcs past the cleared cypress barricade revealing the three flooded creeks and ridge homes. | 80 ms match-cut into live `drive.inl` landboard physics on the ridge trail. |
| **CS-04 / CS-05** *(Future)* | Unlocking Regions 4 & 5 | 12–18 s | Bound via `BorderGate::cutsceneId`; showcases the newly required gear (foil fin / storm winch) breaking through the storm hazard. | Live spawn at destination landing with preserved boost/momentum. |

---

## Track 2: Visual Realism & Detail Pass (Gym Guitarist, Non-Main NPCs, Other Boats)

### 2.1 Gym Guitarist (`Kit`) — Root-Cause Diagnosis & Surgical Fix

#### Exact Build 10 Root Causes `[In Build 10]`

Kit appears in two places: on the **Mullets Gym portable stage** (`locals.inl:278–280, 359–365`) and in the **counter close-up** (`after_hours.inl:252–300`). Both have concrete mathematical errors that cause severe hand-to-guitar collisions:

1. **Non-Orthonormal Guitar Basis (`locals.inl:279–280`):**
   ```cpp
   V instrument=pelvis+up*(.256f+.025f*pulse)+f*.214f;
   V neck=unit(x+up*.29f);
   if(who==Kit&&restored)doubleNeck(m,instrument-x*.115f,x*.29f-up,neck,f,.941f);
   ```
   - The `gx` axis passed to `doubleNeck(m, p, gx, gy, gz, k)` is `x*.29f - up` — **unnormalized** (magnitude `1.0412`, skewing guitar geometry by 4.1%).
   - `doubleNeck` is shifted by `-x * 0.115f`, whereas Kit's hand targets are computed from `instrument` (creating an **11.5 cm horizontal mismatch**).
2. **Fretting Hand Buried Between Necks & Inside Fretboard (`locals.inl:361`):**
   - `hand = instrument + neck*(.42f + .081f*pulse) + f*.081f`.
   - The double-neck's two parallel necks live at `gx = ±0.114 * 0.941 = ±0.107 m` (`finds.inl:16`). Targeting `gx = 0` places Kit's fretting hand **in the empty gap between the two necks** rather than gripping a neck.
   - Because the guitar strings extend to `gz = +0.077 * 0.941 = +0.0725 m` (`finds.inl:30`) and Kit's hand sphere has radius `~0.048 m`, centering the hand at `f * 0.081f` puts the back of the palm at `+0.033 m` — **burying ~4 cm of the hand inside the neck and strings**.
3. **Strumming Hand Clipping 4 cm Into Solid Body & Pickups (`locals.inl:361`):**
   - `hand = instrument - neck*.128f + up*(.07f*std::sin(t*17)) + f*.081f`.
   - Pickups (`+0.065 * k = +0.0612 m`) and strings (`+0.0725 m`) collide directly with the hand sphere (extending back to `+0.033 m`).
   - Oscillating along world `up` instead of guitar `gx` slices the wrist diagonally across the upper lacquer wing, while the forearm pipe from `elbow` (`f*.161f`) clips through the guitar's upper horn.
4. **Torso-to-Guitar Clipping (`locals.inl:251, 278`):**
   - Guitar back face sits at `f = 0.214 - 0.051 = 0.163 m`, intersecting Kit's chest ellipsoid and jacket snaps (`f = 0.147–0.18 m`).
5. **Counter Close-Up Interpenetration (`after_hours.inl:293–299`):**
   - `pick` sits at `normal * .067f` while strings sit at `0.077 * 0.814 = 0.0627 m` — leaving `4.3 mm` for a `21 mm` thick palm ellipsoid (`17 mm` penetration).
   - `tuner` sits at `normal * .031f` while the neck front sits at `+0.026 m` — intersecting the fretboard directly.
6. **Overall Low-Poly Look:** In `locals.inl`, Kit is composed of 8-segment ellipsoids, cylinder limbs, featureless sphere hands, and flat `Skin` shading instead of Build 10's upgraded head/skin pipeline.

#### Surgical Fix Spec `[Planned]`

1. **Orthonormal Guitar Frame & Torso Clearance:**
   ```cpp
   V gy = unit(x + up * 0.29f);        // along the necks
   V gz = f;                           // out from soundboard
   V gx = unit(cross(gy, gz));         // across the strings (unit length = 1.0)
   V guitarOrigin = pelvis + up * 0.27f + f * 0.285f - x * 0.09f; // +5 cm chest clearance
   constexpr float k = 0.941f;
   doubleNeck(m, guitarOrigin, gx, gy, gz, k);
   ```
2. **Socket-Anchored Hands (Zero Interpenetration):**
   - **Left (Fretting) Hand -> Lower Neck (`gx = +0.114f * k`):**
     - Anchor wrist/palm behind the neck at `fretPos = guitarOrigin + gx*(0.114f*k) + gy*((0.26f + 0.12f*pulse)*k) - gz*(0.038f*k)`.
     - Thumb curls over the top edge (`-gx*0.045f`); 4 articulated fingers arc around to press the fretboard at `+gz*(0.042f*k)` with a `>= 8 mm` skin-to-wood clearance margin.
     - Elbow drops low and forward (`arm - up*0.26f + f*0.19f + x*0.08f`) for a natural guitarist wrist angle.
   - **Right (Strumming) Hand -> Bridge/Pickup Zone:**
     - Anchor pick tip at `pickPos = guitarOrigin + gx*(0.114f*k + 0.055f*std::sin(t*17.f)) - gy*(0.13f*k) + gz*(0.105f*k)` (**`+3.2 cm` in front of the strings** at `0.0725 m`).
     - Wrist sits behind the pick along `+gz*0.03f - gy*0.04f`, and right elbow flares outward (`arm - x*0.22f + f*0.21f - up*0.14f`) so the forearm clears the upper guitar wing completely.
3. **Apply Matching Offsets in `after_hours.inl:293–299`:** Push `pick` out to `normal * 0.092f` and wrap `tuner` behind the lower neck (`crossBar * (+0.114f * 0.814f) - normal * 0.025f`) with fingers arcing over to `+normal * 0.036f`.
4. **Add Visible Strap & Upgraded Mesh:** Connect a leather strap from left shoulder to the upper horn + tailpin, and upgrade Kit to the shared B10+ NPC rig below.

---

### 2.2 All Non-Main NPCs — Lean Realism Upgrade `[Planned]`

- **Build 10 Gap `[In Build 10]`:** Per `B10/Plan.md`, only Mae (formerly Rae), June, and Len received Build 10's Blender Catmull-Clark facial sculpt pass (`Art/Rae.py`, `Art/TownFaces.py`). All 19 `Cast` entries in `locals.inl` (shopkeepers, boat captains, neighbors, gym crowd, drummer) still use procedural primitive bodies, sphere hands, and flat `Skin` shading.
- **High-Leverage Upgrade (No Bespoke Sculpting of 20 Characters):**
  1. **Shared 3-Archetype Base Rig (`Art/TownFaces.py` -> `locals.inl`):** Export 3 clean Blender base head+torso cages (*athletic*, *broad/weathered*, *petite*) driven by the existing `HeadPose` variation parameters (`Complexion`, `years`, `jaw`, `width`, `noseDepth`, `cheekWidth`, `chinOffset`, `blink`, `gaze`, `joy`).
  2. **Unified Storm-Lit Skin & Eye Shader (`island.hlsl`):** Upgrade all NPC heads, necks, and forearms from flat `Skin` to Build 10's `Dermis` + `WetEye` + `WetLocks` shading (warm subsurface wrap, damp storm specular, moving eye catchlights).
  3. **Layered Clothing Silhouettes & Articulated Hands:** Replace boxy/cylindrical torsos with tapered shirt/jacket/apron meshes with hems and collars; upgrade close-range NPCs (`d < 14 m`) from sphere hands to a 3-part hand (palm + thumb + articulated finger cluster).
  4. **Grounded Storm-Reactive Idles:** Subtle weight-shifting stance, natural head-turn tracking toward Mae when she slows within `12 m`, and wind-brace posture during high-gust storm phases.

---

### 2.3 Other Boats — Geometry, Buoyancy & Wet-Hull Pass `[Planned]`

- **Build 10 Gap `[In Build 10]`:** `fleet.h` defines 5 patrol boats (`Walt's trawler`, `Paz's workboat`, `Water taxi`, `Pelican skiff`, `Relief launch`) rendered in `waterfront.inl` from 5-station quad strips and flat blocks. They sample a mean water plane (`onLaunch`), lack stern wakes/bow spray (only Mae's board emits `WakeFilm`/`WakeSheet` ribbons in `chase.cpp`), and use flat `Hull` shading.
- **Realism Upgrade Spec:**
  1. **12-Station Curved Hulls & Deck Hardware (`waterfront.inl`):** Double hull stations from 5 to 12 with curved bow flare, spray chines, thick rub-rail fenders, outboard engine cowling with spinning prop + water telltale, port/starboard red-green navigation lights + masthead glow, deck cleats, coiled dock lines, and role-specific rigs (Walt's shrimp outriggers/nets, Paz's davit crane, Taxi's yellow canopy + life rings).
  2. **Dynamic Wakes, Prop Wash & Buoyancy (`chase.cpp` + `waterfront.inl`):** Register each active patrol vessel in a lightweight `BoatWake` ring buffer sharing `chase.cpp`'s `WakeFilm`/`WakeSheet` ribbon renderer to draw V-wakes, foaming prop wash, and bow spray particles scaled by `ship.speed`. Add damped pitch/roll buoyancy responding to `localWater()`/`cutWater()` wave slopes.
  3. **Wet-Hull PBR Specular (`island.hlsl`):** Enhance the `Hull` material with Fresnel wet clearcoat, storm-sky specular reflection, and a darkened waterline algae/spray band.

---

## Track 3: Canon & Codebase Rename Audit (Rae -> Mae, Biscuit -> Finley)

### 3.1 Critical Name-Collision Alert `[In Build 10]`

> **CRITICAL FINDING:** Pelican Cut **already has an NPC named `Mae`** (14 lines across 7 files: `fleet.h:14` `"Mae's skiff"`, `locals.inl:2` `enum Cast { ..., Mae, ... }`, `lettering.inl:35` `L"Mae's"`, `wardrobe.h:49` `"Return Mae's tackle."`, `outskirts.inl:105`, `waterfront.inl:75`, `README.md:25`).

**Mandatory Step 0 (Before Renaming Protagonist):** Rename the Pelican Cut angler NPC from **Mae** to **Cora** (zero collision with any cast member: `"Cora's skiff"`, `enum Cast::Cora`, `L"Cora's"`, `"Return Cora's tackle."`, `lettering[] = "CORA"`).

---

### 3.2 `Rae` -> `Mae` Exact Audit & Zero-Breakage Plan

**Audit Count `[In Build 10]`:** **89 lines across 28 files** (`\brae\b`, case-insensitive):
- Docs & Release Notes: **34 lines** (`B8-Verification.md`, `B10/START HERE.txt`, `B10/Build.md`, `B10/Build notes.txt`, `B10/README.md`, `B10/Art-review.md`, `B10/Plan.md`, `FirstPrint/README.md`, `Playtest/START HERE.txt`, `Playtest/README.md`)
- Blender Art Pipeline Scripts: **21 lines** (`Art/TownFaces.py`, `Art/Rae.py`, `Art/Fitting.py`, `Art/Fitting.cpp`, `Art/MakeFit.ps1`)
- Automated Tests: **13 lines** (`closet_checks.inl`, `ninth_checks.inl`, `stick_checks.inl`, `faces_checks.inl`, `shutter_checks.inl`)
- Playtest Packaging: **7 lines** (`Playtest/START HERE.txt`, `Playtest/README.md`, `Playtest/Resources.ps1`)
- C++ Player-Facing UI Strings: **6 lines** (`wardrobe.h:35`, `fitting_room.inl:39, 68`, `station.inl:18, 293`)
- C++ Internal Identifiers & Build Hash: **5 lines** (`play.cpp:111–113`, `Build.ps1:75, 93`)
- C++ Comments: **3 lines** (`gust_trial.inl:11`, `keepsakes.h:29`, `wardrobe.h:2`)

**Safe Execution Checklist `[Planned]`:**
1. Complete **Step 0** (rename Pelican Cut NPC `Mae` -> `Cora` across all 7 files).
2. Update all 6 player-facing UI strings (`wardrobe.h:35` `riderNames[0] = "Mae"`, `fitting_room.inl:39,68`, `station.inl:18,293`). **Save Compatibility:** `cast[0]` is integer-indexed, not name-keyed — existing saves load with zero breakage.
3. Update internal C++ variable `rae` -> `mae` (`play.cpp:111–113`), comments, and tests.
4. Update Blender scripts (`Art/Rae.py` -> `Art/Mae.py`, `Art/TownFaces.py`, `Art/Fitting.py`, `Build.ps1` hash key `Mae-skin`) and rename private MattAW master `Rae-10.blend` -> `Mae-10.blend` (never committed to public GitHub).
5. Sync GitHub canon docs (`Design/AAA-Cutscenes-and-Multi-Region-Roadmap.md`, `Design/Cinematics/cs01_opener_shotlist.json`).

---

### 3.3 `Biscuit` -> `Finley` (Grey Labrador) Audit & Remodel Plan

**Audit Count `[In Build 10]`:** **59 lines across 31 files** (`biscuit`, case-insensitive):
- C++ Player-Facing UI Strings: **18 lines** (`radio_hud.inl:23, 215, 248, 254, 311, 344`, `album.inl:8, 40, 80`, `local_cards.inl:7, 50, 53`, `station.inl:408, 480`, `ride.h:447`)
- Docs & Release Notes: **16 lines** (`B10/`, `B8-Verification.md`, `FirstPrint/README.md`)
- Automated Tests: **14 lines** (`seventh_checks.inl`, `rescue_checks.inl`, `roof_checks.inl`, `launch_checks.inl`, `sail_checks.inl`, `search_checks.inl`, `second_checks.cpp`, `session_checks.cpp`, `shutter_checks.inl`, `tide_checks.inl`)
- C++ Identifiers & Save/Trace Keys: **5 lines** (`first_friend.h:3` `struct Biscuit`, `keepsakes.h:6,9,18` `biscuitId=701`, `ride.h:418`, `ride_trace.h:13`)
- Playtest & Comments: **6 lines** (`Playtest/`, `biscuit.inl:49`, `haul.inl:14`)

**Safe Execution Checklist `[Planned]`:**
1. Update all 18 UI strings from `Biscuit` -> `Finley` (`radio_hud.inl`, `album.inl`, `local_cards.inl`, `station.inl`, `ride.h:447`).
2. **Preserve Save & Trace Compatibility:** Keep numeric ID `701` in `keepsakes.h` (`constexpr int finleyId = 701; // legacy biscuitId`) and keep `ride_trace.h` CSV header compatibility (or bump schema version).
3. Rename `struct Biscuit` -> `struct Finley` (`first_friend.h:3`, `ride.h:418`) and `biscuit.inl` -> `finley.inl` (`haul.inl:14`).

#### Finley — Grey (Silver/Charcoal) Labrador Remodel Spec (`biscuit.inl` -> `finley.inl`)

| Feature | Build 10 Biscuit `[In Build 10]` | Target Finley (Grey Labrador) `[Planned]` |
| --- | --- | --- |
| **Coat Palette** | Buff (`0xe6bb86`), white (`0xffe3b1`), velvet left eye-patch (`0x2b2425`) | Silver-grey body (`0x8d9399`), slate dorsal saddle (`0x666d74`), lighter silver chest/muzzle (`0xa8aeb3`), charcoal nose/lips/pads (`0x3a3f45`), warm amber-hazel irises (`0x8c6d3b`); **remove** eye patch |
| **Body Proportions** | Compact terrier build (`hip.y = 0.252 m`, `chest.z = +0.083 m`, `hip.z = -0.166 m`) | Athletic Labrador build (`hip.y = 0.36 m`, `chest.z = +0.16 m`, `hip.z = -0.22 m`, deeper barrel chest, muscular hind legs) |
| **Head & Ears** | Round terrier head with upright/tilted ears (`earTilt = 0.188..0.44`) | Broad Labrador skull, boxy soft muzzle, **triangular folded drop ears** framing the cheeks |
| **Tail** | 6.7 cm stub (`hip - z*.121` to `hip - z*.188`) | **34 cm thick "otter tail"** tapering `0.042 m -> 0.018 m` with energetic `sin(9*t)` wag |
| **Gear & Idles** | Teal flotation vest + red bow + towel ledge (`rescueMat`) | Scaled teal Coast-Guard vest with top rescue handle + storm-wet coat sheen; joyful pier bounce, gym pant/bark idle, braced sled & Mudskipper pad stances |
