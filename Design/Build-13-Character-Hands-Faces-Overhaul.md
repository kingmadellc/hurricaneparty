# Hurricane Party — Build 12 NPC Hands, Faces & Character Detail Technical Audit and Build 13 Overhaul Plan

[Interactive study page](https://cursor.com/canvas/store-4f43aa89-856b-45e7-95c9-b0be76362f89/e2a3ec4b-83e5-4d84-84a5-23ae14cd004c) · Filed from Matt's Build 12 playtest feedback, 18 December 2026.

**Prepared:** December 18, 2026  
**Codebase Audited:** Build 12 (FirstPrint/, Art/)  
**Canon & Reference Sources:** kingmadellc/hurricaneparty (Art/Concept/characters/, Design/Characters/{Leads,Locals,Rider}.md, Records/CR-018, Records/CR-021)

---

## Executive Summary

Matt's Build 12 playtest feedback identified the single largest immersion breaker in *Hurricane Party*: **NPC hands look mangled/missing fingers and clip straight through held props**, **character faces look creepy / uncanny-valley**, and **almost every character falls far short of their canonical reference sheets**.

Our line-by-line audit of Build 12's C++, HLSL, and Blender export scripts reveals **three structural root causes**:

1. **Four Incompatible Hand Pipelines — and Town NPCs Get the Broken One:**  
   While story-scene actors (FirstPrint/story_actors.inl:304) call an articulated 5-finger crew::hand() builder (FirstPrint/crew.inl:104-180) and Kit's guitar has a custom kitRig::Guitar::play() (FirstPrint/double_stop.inl:56-102), **all 19 town NPCs and guests** (FirstPrint/locals.inl:527) plus Kip's airboat (FirstPrint/franchise.inl:146) call limb(). limb() has **no handedness (side) parameter**, puts **both thumbs on the same world-space side**, shoots **4 rigid, unposed fingers straight along the forearm vector**, drops to **featureless oval stumps beyond 23 m**, and suffers from a **9-finger double-hand bug** during cheering, calling, and June pointing. Worse, every held prop in locals.inl:397-521 is centered directly on hand with zero grip-socket clearance, causing fingers and palms to skewer straight through trays, cups, clipboards, cameras, tools, and drumsticks.

2. **Split Face Pipeline + Uncanny-Valley Shader & Eye Mechanics:**  
   In FirstPrint/sculpt.inl:60-65, **only Mae (player), Len (LenH), and June (JuneH)** use the Build 12 Blender-sculpted eyeContact::draw pipeline (Mae-12.blend + Complexions.png + Relief.png). **All 16+ other named characters and town NPCs** still run on the legacy riderCage::raePortrait / raeChase / streetHead mesh (Art/rae_rider.inc — one female head topology stretched with crude nose/jaw/cheek multipliers into Walt, Kip, Frankie, Sol, etc.), textured via a 2D projected photo-atlas (townspeople in FirstPrint/complexion.inc:1-147) with flat clipped-quad billboard eyes (sculpt.inl:153-193) and **no eyes at all beyond 23 m** (if(a.street)return; at sculpt.inl:144).  
   Even on the upgraded Mae/Len/June eyeContact faces, five uncanny-valley triggers remain: (a) **no true subsurface scattering (SSS)** or warm red-channel wrap lighting in skin_light.inc — instead, modelLight() uses wrap*wrap darkening plus heavy procedural cavity multipliers (-0.44*nose, -0.41*seal, -0.319*canthus, -0.249 under-eye) that produce a bruised/waxy doll look; (b) **oversized dark pupils (pupil = 0.465 + 0.054*band.y) and hyper-sharp specular spikes (pow(..., 447) / 719)** in cornea() (skin_light.inc:43-76); (c) **plastic/flat procedural albedo** baked from pure sine/hash noise in FirstPrint/Art/SkinBake.cpp; (d) **rigid mechanical gaze/blink** (sin(0.931*t) metronomic eye sweep in locals.inl:113, zero saccades or micro-expressions); and (e) **darkened/flat Dermis body skin** (island.hlsl:489-501) that does not match the face shader's tone or roughness.

3. **Severe Reference-Sheet Misalignment Across the Cast:**  
   Comparing FirstPrint/locals.inl (closet[], portraits[], headModel(), resident()) and FirstPrint/wardrobe.h against Matt's approved casting book (Art/Concept/characters/README.md and Design/Characters/{Leads,Locals}.md) shows widespread drift: **Mae** still defaults to Espresso brown hair (starters[0] Dye=0 in wardrobe.h:42) and dark brown brows (eye_contact.inl:271) instead of light strawberry blonde; **7 of 19 cast slots recycle another character's portrait ID** (Luz and Bea reuse JoB, Cora reuses PazV, Judge reuses FrankV, Welder reuses KipF, Wes reuses LenH); **signature silhouettes and props** (Frankie's white temple fans & transparent weather map, Walt's ankle-length shrimp apron, Paz's tied coveralls, Sol's yellow rain shell & ice-bucket aerial, Kip's guitar brochure) are either missing, simplified to primitive blocks/ellipsoids, or wrong colors.

---

## Part 1: Root-Cause Technical Audit

### 1.1 NPC Hands & Held Props (locals.inl, crew.inl, story_actors.inl, double_stop.inl, rider.cpp)

Build 12 currently ships **four separate hand implementations**:

| Pipeline | File & Function | Used By | Finger Topology | Handedness | Prop Awareness | Verdict |
|---|---|---|---|---|---|---|
| **Town NPC limb()** | FirstPrint/locals.inl:198-226 | All 19 town NPCs, Guests, Kip on airboat (franchise.inl:146) | 4 two-segment open pipes + 1 one-segment stub thumb (<23 m); oval stump (>=23 m) | **NONE** (no side arg!) | **NONE** — fingers shoot straight along forearm | **BROKEN (Primary culprit)** |
| **Story Actor crew::hand()** | FirstPrint/crew.inl:104-180 | ONLY story_actors.inl:304 (cutscenes / visits, nearView only) | Lofted palm + 4 arched 11-ring fingers + nails + 10-ring thumb | Yes (float side) | Partial (palm, target, thumb), quadratic arch can clip prop | **Good base, underused** |
| **Kit Guitar kitRig::Guitar::play()** | FirstPrint/double_stop.inl:56-102 | ONLY Kit when restored == true | 4 three-segment pipe+oval fingers + thumb | Yes (bool fretting) | Hardcoded fret/strum sockets | **Good idea, isolated** |
| **Player Rider Hands** | FirstPrint/rider.cpp:484-540 | Mae on e-board | Lofted palm + radial thumb + progressive flex fingers | Yes (float handed) | Board rail grab pose | **Functional for rider** |

#### Exact Defects in FirstPrint/locals.inl

1. **Missing Handedness (locals.inl:198-219):**
   limb(Mesh& m, V a, V b, V c, float radius, Color fabric, Color skinColor, bool close) takes no side parameter. It derives wide = unit(cross(toward, abs(toward.y) > 0.93f ? east : up)) and places thumb = c + wide*(0.029f*scale). For every NPC, **one hand has its thumb on the pinky side**, and whenever the forearm angles vertically (abs(toward.y) > 0.93f), wide snaps discontinuously to east, twisting the hand 90 degrees.

2. **Stubby, Open-Ended, "Missing Finger" Appearance (locals.inl:211-225):**
   - Fingers are 5-sided open cylinders (m.pipe(..., 5)) with no fingertip caps and a 1-segment thumb (3.6 cm stub pointing along out). From oblique angles, the thumb disappears into the palm ellipsoid or looks amputated.
   - Beyond 23 m (const bool close = dist < 23; at locals.inl:236), limb() falls back to m.oval(c, {.041f, .054f, .042f}, ...) — **literal mitten/stump blobs with zero fingers**.

3. **9-Finger Double-Hand Collision Bug (locals.inl:374-387, 490, 527):**
   - cheering (locals.inl:374-377) draws **4 straight vertical pipes** on hand (no thumb), then **falls through to line 527** which calls limb() — spawning 4 more fingers + 1 thumb + palm ellipsoid on the same point (**9 colliding fingers**).
   - calling (locals.inl:384-387) does the exact same thing when close == true (**4 extra pipes + limb()'s 5 digits**).
   - June (locals.inl:490) adds an extra pointing pipe m.pipe(hand, hand+f*.116f, .013f) right through limb()'s open palm.

4. **Per-Prop Hand-to-Object Interpenetration (locals.inl:397-521):**
   Every single held prop in resident() places hand directly inside or on the boundary of the prop's bounding box, and because limb() extends fingers 7.3 cm forward along toward, **every prop is skewered by the hand**:

   | Errand / Character | Lines in locals.inl | Exact Collision Math | Visual Result |
   |---|---|---|---|
   | Errand::Lunch / Laundry / Service | 397-417 | hand = tray + x*(.257f*side) vs tray width x*.506f (half-width 0.253 m) | Palms clip 4 mm from edge; 7.3 cm fingers poke straight through tray/cups/towels |
   | Errand::Receipt | 418-424 | hand = note + x*(side*.145f) vs note width x*.297f (half-width 0.1485 m) | Hands buried 3.5 mm inside receipt; fingers pierce paper |
   | Errand::Camera | 425-431 | hand = phone + x*(side*.112f) vs phone width x*.215f (half-width 0.1075 m) | Palms clip sides; fingers shoot past lens |
   | Errand::Drink | 440-446 | m.pipe(hand-up*.089f, hand+up*.075f, .058f) centered **at hand** | Entire hand sits **inside** the cup |
   | Errand::Luggage | 432-439 | Handle loop at hand - up*.063f | Open fingers shoot straight down into suitcase body |
   | Jo (Chalk) / Paz (Wrench) | 462-472 | Tool pipe originates at exact hand center | Tool passes through open palm with uncurled fingers |
   | Nia / Judge (Score Card) | 473-486 | m.pipe(hand, card, .022f) starts at hand | Stick impales palm; fingers never wrap handle |
   | Photographer (Camera) | 494-500 | hand offset +/-0.137 m vs camera width x*.323f (half-width 0.1615 m) | Hands buried **2.45 cm inside** the camera housing |
   | Drummer (Sticks) | 515-521 | m.pipe(hand-wood*.114f, hand+wood*.448f) | Drumstick skewers through palm center |

5. **Even crew::hand() Has Edge-Case Defects (crew.inl:104-180):**
   - Only called when nearView == true in story_actors.inl:299-305; otherwise story_actors.inl:307-325 falls back to an older ellipsoid+pipe hand.
   - Fingers use a single quadratic Bezier arch mix(a,b,t) + push*(4*t*(1-t)) (crew.inl:144) without per-phalanx bone limits, so when reach = length(target-palm) is small, fingers pinch or fold inward through the prop.

---

### 1.2 Creepy / Uncanny-Valley Faces & Character Shaders

Build 12's creepy-face problem has **two distinct layers**: the **Legacy NPC Face Path** (16+ characters) and the **Eye Contact Path** (Mae, Len, June).

#### A. Legacy NPC Face Path (sculpt.inl:60-208, complexion.inc, features.inc)
Used by **Jo, Walt, Nia, Paz, Kit, Frankie, Kip, Sol, Luz, Cleo, Wes, Ellis, Bea, Cora, Judge, Welder, Photographer, and all Guests**:

1. **One Stretched Female Head Cage for Everyone (sculpt.inl:5-6, 70-115):**  
   Every town NPC reuses riderCage::raeChase / streetHead (Art/rae_rider.inc) — originally sculpted for a 20-something female rider — warped with simple width, jaw, chin, and Gaussian noseDepth/cheekWidth bumps. Putting a 69-year-old bearded shrimp captain (Walt) or 68-year-old barrel-chested broadcaster (Frankie) onto a stretched female base cage creates immediate anatomical dissonance.
2. **Projected 2D Photo-Atlas Masking Artifacts (complexion.inc:1-147):**  
   faceLight() projects a flat 2D face photo from the townspeople atlas (1448x1086, 12 tiles) onto the 3D cage using hardcoded pixel anchors (anchors[13], lowerFace[13]) and feathers into a flat RGB bed[13] at the cheeks/ears/jaw. Any mismatch between the photo's nose/mouth/brow alignment and the 3D vertex normals produces a **stretched "mask pasted on a mannequin" effect**.
3. **Flat Clipped-Strip Billboard Eyes & Disappearing Eyes at 23 m (sculpt.inl:144, 153-193):**  
   - Inside 23 m, eyes are two curved 2D mesh strips (layer(...) for sclera Dermis + iris WetEye) offset +0.79 mm in front of the lid rim, shaded by irisLight() and whites() (features.inc:3-44).
   - irisLight() hardcodes a **huge fixed catchlight** (float3(1.26, 1.12, .916) at features.inc:27) locked to UV space rather than world lighting, making eyes look like **glass doll stickers**.
   - Beyond 23 m (a.street == true), sculpt.inl:144 returns early before drawing eyes — leaving distant NPCs with blurry baked-photo eye smudges.
4. **Robotic Gaze & Blink (locals.inl:111-115):**  
   local.gaze = .47f * std::sin(.931f * elapsed + variant * .721f);  
   Every NPC's eyes sweep left-right like a slow sinusoidal windshield wiper with zero fixation pauses, zero saccades, and a periodic mechanical blink every ~2.5 s.

#### B. Upgraded "Eye Contact" Path — Mae, Len, June (eye_contact.inl, skin_light.inc, SkinBake.cpp)
Even though Mae, Len, and June have real Blender geometry (Mae-12.blend, 41-point lid rims, spherical cornea() eye surface, 91-strand procedural brows), **five technical issues in skin_light.inc and SkinBake.cpp still trigger the uncanny valley**:

1. **No Subsurface Scattering (SSS) + Harsh Darkening Multipliers (skin_light.inc:14-27, 136-165):**
   - modelLight() computes source * wrap * wrap — squaring wrap crushes mid-tone skin warmth into cold, muddy shadows instead of scattering warm red/orange light across the terminator.
   - On top of that, skinCoat() stacks **10 separate procedural darkening bells** (0.185*socket, 0.44*nose, 0.41*seal, 0.28*chin, 0.129*hollow, 0.319*canthus, 0.249 under-eye, 0.243*lived, 0.27*crown, 0.206 lip corners). Multiplying all of these together creates **dark, bruised eye sockets, heavy grey nasolabial/lip-corner smudges, and a gaunt, lifeless complexion**.
2. **Oversized Dark Pupils & Piercing Cornea Specular (skin_light.inc:43-76):**
   - float pupil = .465 + .054 * band.y; — the pupil occupies **46.5%-52% of the iris diameter** (normal daylight human pupil is 25%-35%), giving characters a dilated, staring, "haunted" look.
   - sclera is tinted dark muddy beige-brown (float3(.514, .455, .399) fading to (.244, .137, .11) at skin_light.inc:64), making the whites of the eyes look dull/jaundiced.
   - pow(..., 447.) and pow(..., 719.) create needle-sharp white pinpoint glints without a soft environmental sky/horizon reflection, enhancing the "glass eye" stare.
3. **Pure-Noise Procedural Skin Albedo (FirstPrint/Art/SkinBake.cpp):**
   - Complexions.png is generated mathematically from RGB foundation[], flush[], lip[], and Perlin/hash noise (SkinBake.cpp:42-240). It lacks subtle anatomical color zoning (warm golden forehead, rosy mid-face/nose/ears, cooler desaturated jaw/chin, soft melanin/freckle variation), reading as uniform airbrushed plastic.
4. **Harsh Mouth Cavity & Flat Teeth (eye_contact.inl:251-253, skin_light.inc:210-217):**
   - Teeth (part == 13) use a flat single color 0xffe3c4 with uniform modelLight and no gum-line ambient occlusion or inter-tooth shadow, causing smiles to flash a bright flat "chiclet" bar.
5. **Face-to-Body Shader Seam (island.hlsl:489-501 vs skin_light.inc):**
   - Dermis (m == 43) on arms, hands, and necks uses a completely different lighting formula than skinCoat() / faceLight(), causing visible color and roughness jumps at the collar and wrists.

#### C. Why Build 12's Automated Tests Missed All of This (tests/faces_checks.inl, tests/cast_checks.inl)
faces_checks.inl:1-88 only verifies **numerical bounds**: finite vertex positions (length(p) < 0.23f), unit normals (0.95 < length(n) < 1.02), WetEye vertex count > 0 when eyes are open, and WalletPaper visibility. There is **zero visual/image QA**, **zero hand-to-prop collision check**, and **zero reference-silhouette comparison**.

---

### 1.3 Per-Character Reference-Image Alignment & Detail Audit

Audited against Matt's approved casting book (Art/Concept/characters/README.md, Design/Characters/{Leads,Locals}.md) and Build 12's locals.inl / wardrobe.h / eye_contact.inl:

| Character | Canon Reference Sheet (Approved Pick) | Current Build 12 Implementation | Biggest Fidelity & Detail Gaps | Priority |
|---|---|---|---|---|
| **Mae** (Player — Option 2 w/ Finley) | Light strawberry-blonde hair, fresh warm natural face, Palmetto jersey / wetsuit; separate selectable pair from Rae/Biscuit | wardrobe.h:42 defaults Dye=0 (**Espresso brown**); eye_contact.inl:271 hardcodes dark brown brows; skin_light.inc heavy cavity darkening + dilated pupils | **Wrong hair color (brown vs strawberry blonde)**; dark brows; uncanny eyes/skin shading; Rae/Biscuit vs Mae/Finley pair split needed | **P0** |
| **June Henderson** | **03-june.png (C · Outside lane):** 62, compact powerlifter, curled-under silver bob, round stopwatch on short strap, planted feet angled out, traffic-settling point | Uses eyeContact (JuneHead), silver bob (0xd4cec4), gold stopwatch loop on chest (locals.inl:349-353), extra pointing pipe on limb() (locals.inl:490) | **Double-finger bug** on pointing hand; hair bob is 3 smooth ellipsoids; heavy lived facial darkening in skin_light.inc:160 | **P0** |
| **Len Henderson** | **04-len.png (A · Dune groomer):** 60, broad hat, rubber boots, silver mustache, two practicing topiaries | Uses eyeContact (LenHead) + procedural mustache (eye_contact.inl:424-475); story scenes use crew::hand | skin_light.inc dark brim multiplier (-0.31) + cavity shadows age him harshly; topiary/garden props only in story scenes | **P1** |
| **Frankie Vale** | **01-frankie.png (C · Eye correspondent):** 68, tall, barrel chest, sun-browned scalp with **two white side fans**, rolled sleeves, unzipped storm shell, low reading glasses, weather map, live mic | locals.inl:82 (FrankV, legacy raeChase cage!), generic oval hair blob (0xb0a596), simple reading glasses loops, **no white temple fans, no weather map, no mic in town** | **Stretched female head cage**; missing signature white side fans & barrel-chested silhouette; missing weather map & live mic props; broken limb() hands | **P0** |
| **Kip** | **02-kip.png (A · Waterfront closing):** 22, gold-rimmed shades, guitar brochure, airboat sales champion, slick dark hair | locals.inl:83 (KipF, legacy raeChase), franchise.inl:120-165 uses limb() on airboat wheel, yellow-rimmed shades, no brochure | **Legacy face cage**; broken limb() hands clipping airboat wheel; missing guitar brochure & crisp polo/blazer collar detail | **P1** |
| **Walt Reed** | **08-walt.png (C · Shrimp whisperer):** 69, floppy brim hat, **ankle-length apron**, bushy gray mustache/whiskers, weathered face | locals.inl:77,140-149,332-341 (WaltR, legacy raeChase), ellipsoid hat + tiny whiskers, short chest block apron (not ankle-length), broken limb() hands | **Female head cage under beard blobs**; apron stops at pelvis instead of ankles; broken limb() hands | **P0** |
| **Jo Bell** | **06-jo.png (B · Glassing bay):** 47, bare palm on surfboard patch, readers, messy bun with pencil/chopstick, resin/chalk | locals.inl:76,125-128,462-466 (JoB, legacy raeChase), ellipsoid bun + pipe, chalk skewers through open limb() palm | **Legacy face cage**; chalk clips through unposed hand; generic smooth torso | **P1** |
| **Paz Vega** | **07-paz.png (C · Marina service):** 40, faded cap, **tied coveralls** around waist/torso, metric spoon/wrench | locals.inl:79,317-325,467-472 (PazV, legacy raeChase), cap + block pockets, wrench/spoon originates inside open limb() palm | **Legacy face cage**; missing tied-coverall waist silhouette; wrench clips straight through hand | **P1** |
| **Nia Brooks** | **09-nia.png (A · Breakfast referee):** 36, **red headwrap** with knotted ears, apron, long reach, diner score card | locals.inl:78,129-135,473-486 (NiaB, legacy raeChase), ellipsoid headwrap + 2 pipes, score-card stick impales open limb() palm | **Legacy face cage**; scorecard stick pierces palm; headwrap looks like a helmet blob | **P1** |
| **Kit Lane** | **10-kit.png (B · Wedding circuit):** 46, **red forelock**, snap-button stage shirt, **double-neck guitar** | locals.inl:80,151-156,355-364 (KitL, legacy raeChase), kitRig::Guitar when restored (good custom grip!), broken limb() when un-restored | **Legacy face cage**; un-restored hands use broken limb(); red forelock is a single thick pipe | **P1** |
| **Sol Das** | **11-sol.png (B · Station lifer):** 52, **yellow rain shell**, headset/mic, ice-bucket aerial, shades | locals.inl:94,121-123,505-514 (SolD, legacy raeChase), yellow cap ellipsoid, **teal shirt (0x106f78) instead of yellow rain shell**, headset clips limb() hand | **Wrong coat color (teal instead of yellow rain shell)**; legacy face cage; headset clips hand | **P0** |
| **Luz, Cleo, Wes, Ellis, Bea, Cora, Judge, Welder, Photographer, Guests** | Extended Palmetto Key / Pelican Cut / Ridge town cast (10 slots) | **7 of 10 recycle another character's portraits[] face ID** (locals.inl:97: Luz/Bea->JoB, Cora->PazV, Judge->FrankV, Welder->KipF, Wes->LenH); all use limb() + colliding errand props | **Clone faces across town**; worst offenders for prop-hand collisions (trays, cups, receipts, cameras, drumsticks) & 9-finger cheering/calling bug | **P0** |

---

## Part 2: Build 13 Character, Hand & Face Realism Overhaul Plan

### Track 1: Unified 5-Finger Hand & Prop-Grip Socket Architecture

**Goal:** Delete limb()'s hand code forever and unify ALL NPCs, story actors, and prop-holders onto a single, anatomically correct, handedness-aware, prop-clearance-validated hand rig.

1. **Standardize on Upgraded crew::handV2() (FirstPrint/crew.inl):**
   - Require explicit float side (-1.f Left / +1.f Right) and forearm roll frame so the thumb is **always radial** (never flips when forearms point up/down).
   - 3-phalanx articulated fingers (MCP, PIP, DIP) + 2-phalanx opposable thumb (CMC, MCP, IP), with closed hemispherical fingertip caps and subtle nail plates (LOD0 < 14 m).
   - 2-Tier Hand LOD: LOD0 (< 14 m) full 5-digit articulated mesh; LOD1 (14 m - 45 m) articulated mitten+thumb silhouette posed to the exact same grip preset — zero oval stumps!
   - Delete the 9-finger duplicate pipes in locals.inl:374-377 (cheering), 384-387 (calling), and 490 (June).

2. **Named Grip Pose Presets (FirstPrint/hand_grips.h):**
   - OpenRelaxed, OpenWave / Clap, IndexPoint, PowerCylinder(r), PinchPrecision(t), TrayCarry(h), TwoHandFrame(w, d), FretNeck / PickStrum.

3. **Prop-Socket Architecture & Automated Collision Clearance:**
   - Replace ad-hoc hand = prop + x*(side*...) math in locals.inl:397-521 with a declarative PropSocket struct (localOffset, palmNormal, fingerDir, preset, gripRadius).
   - Exact clearance rule: palmCenter sits outside prop AABB by palm half-thickness (16 mm); fingertips terminate on prop surface (>= -2 mm).

---

### Track 2: Face, Eye & Skin Realism Overhaul (Eliminating the Uncanny Valley)

1. **HLSL Skin & Eye Shader Fixes (FirstPrint/skin_light.inc, features.inc, island.hlsl):**
   - Replace source * wrap * wrap with warm per-channel wrapRGB subsurface scattering approximation so skin shadow terminators glow warm red-orange instead of muddy grey.
   - Cut procedural cavity darkening multipliers in skin_light.inc:136-165 by 55% and tint cavity occlusion warm instead of monochrome grey.
   - Shrink pupil diameter from 0.465+0.054*band.y to 0.31+0.05*band.y; brighten sclera from muddy beige (.514,.455,.399) to warm off-white (.78,.75,.72); soften cornea specular exponent from 447/719 to 160/240 with sky-dome reflection.
   - Add vertical gum-line / upper-lip AO onto teeth (eye_contact.inl:251-253).
   - Unify Dermis body skin (island.hlsl:489-501) with skinCoat() wrapRGB lighting.

2. **Natural Gaze, Saccades & Resting Expressions (locals.inl:108-116, eye_contact.inl):**
   - Replace robotic sin(0.931*elapsed) eye sweep with a fixation + 70 ms saccade state machine and 180 ms head-follow lag.
   - Asymmetric natural blink intervals (3.0-5.5 s) and warm neutral resting expression (0.12-0.18 zygomatic warmth).

3. **Retire Legacy raeChase Photo-Mask Heads for Named Cast:**
   - Author 3 new identity shape keys on Mae-12.blend -> Mae-13.blend (Male Mature, Male Youth/Mid, Female Distinct) + clean anatomical color-zone skin bakes in SkinBake.cpp.
   - Route all 11 named cast through eyeContact::draw; extend simplified eye visibility from 23 m to 48 m.

---

### Track 3: Per-Character Reference Alignment & Silhouette Upgrade

- **Mae vs Rae Pair:** Add Strawberry Blonde (0xd8a878 / 0xe8c49a / 0xb87e52) to wardrobe.h hairDye[], set Mae default Dye to Strawberry Blonde, derive Mae's brow color in eye_contact.inl:271 from active hairDye, and keep Rae/Biscuit + Mae/Finley as two selectable options sharing the same starting outfit.
- **P0 Cast Overhauls:** Frankie Vale (white temple fans, storm-violet shell, weather map + mic), Sol Das (yellow rain shell 0xe6b832, headset clearance), Walt Reed (ankle-length shrimp apron, silver mustache/whiskers, Male Mature head), June Henderson (IndexPoint fix, layered silver bob).
- **Wave 2 Cast Overhauls:** Paz (tied coveralls + PowerCylinder wrench), Nia (layered red headwrap + PowerCylinder scorecard), Jo (layered bun + PinchPrecision chalk), Kit (layered red forelock + unified hand), Kip (airboat wheel PowerCylinder + brochure), and de-cloning Luz/Cleo/Wes/Ellis/Bea/Cora/Judge/Welder/Photographer.

---

### Track 4: Automated Visual & Geometric QA Gate (FirstPrint/tests/)

1. **hand_clearance_checks.inl:** Asserts exactly 5 digits per hand, correct radial thumb sign for side, and zero palm/phalanx penetration > 2 mm inside any held prop OBB across all 19 cast roles & 11 errands.
2. **Tools/CharacterTurntable.ps1:** Renders 3-angle bust + hand-prop close-up contact sheets under studio & coastal light side-by-side against Art/Concept/characters/01..11.png for human sign-off.

---

## Part 3: Phased Build 13 Execution Roadmap

| Phase | Timeline | Scope | Files |
|---|---|---|---|
| **Phase 1: Quick Wins** | Days 1-3 | Pupil shrink (0.465->0.31), sclera brighten, cut skin_light.inc bruising 55%, wrapRGB SSS, Mae strawberry-blonde hair+brows, delete 9-finger duplicate pipes, Sol yellow coat, Walt ankle apron | skin_light.inc, features.inc, island.hlsl, wardrobe.h, eye_contact.inl, locals.inl |
| **Phase 2: Unified Hands & Sockets** | Days 4-7 | Upgrade crew::hand -> crew::handV2 (3-phalanx, side, LOD0/LOD1), create hand_grips.h (8 presets + PropSocket), replace all limb() calls in locals.inl & franchise.inl, add hand_clearance_checks.inl | crew.inl, hand_grips.h, locals.inl, franchise.inl, story_actors.inl, tests/hand_clearance_checks.inl |
| **Phase 3: Cast Faces & Reference Alignment** | Days 8-13 | Male Mature / Male Youth / Female Distinct keys in Mae-13.blend, SkinBake.cpp anatomical color zoning, route all 11 leads to eyeContact::draw, upgrade silhouettes/hair/props, fixation+saccade gaze | Art/Mae-13.blend, ExportHead.py, SkinBake.cpp, sculpt.inl, eye_contact.inl, locals.inl |
| **Phase 4: Automated Visual QA Gate** | Days 14-15 | Headless CharacterTurntable.ps1 contact sheets vs Art/Concept/characters/*.png, sign-off pass | tests/cast_checks.inl, tests/faces_checks.inl, Tools/CharacterTurntable.ps1 |
