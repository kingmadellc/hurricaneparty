# AAA cutscenes and multi-region roadmap

2026-12-17 · CR-018 · Matt approved this standalone plan. It is the copy other agents read. It does not replace [live canon](HURRICANE-PARTY-Canon.md).

[Opener shot list](Cinematics/cs01_opener_shotlist.json) · [How Step 2 consumes it](Cinematics/README.md) · [Record](../Records/CR-018/README.md) · [Pre-render character lock](#pre-render-character-lock-cr-021-dependency) · [CR-022](../Records/CR-022/README.md)

## How to read the tags

| Tag | Use it when |
|---|---|
| `[In Canon]` | The claim is in [live canon](HURRICANE-PARTY-Canon.md) or a merged owner record cited on the line. |
| `[In Canon · private track]` | Matt's approved roadmap treats the claim as already true on the private playable. This file records it for agents. It does not copy the claim into the public canon. |
| `[Proposed]` | The claim is the plan ahead. It is not authorized implementation and it is not canon. |

Factory Zero still gates game changes in this public shell. This document is design. It adds no decoder, no scene, and no binary.

The four-act clock lives in the canon chapter "The island runs both ways." That chapter heads the table **Proposed clock**. The phases and minute marks below are `[In Canon]` as published text. They are not a frozen simulation contract.

---

## 1. Canon and Build 10 audit

### Storm `[In Canon]`

Palmetto Key, a fictional strip of Florida's Space Coast, plays one 15-minute storm in four acts. Source: [live canon](HURRICANE-PARTY-Canon.md).

| Act | Clock | What the canon says changes |
|---|---|---|
| Outer bands | 0–3 min | Sets wash over the road. Fresh Space Coast swell can shape the opening. |
| Surge | 3–9 min | The sea pours inland. The motel stairs become a ramp. The lot and canals join. |
| Eye | 9–11 min | The water stays high. The wind quits. Sun hits the cloud wall. |
| Back wall | 11–15 min | Flags snap seaward, then the foam takes off. Streets that carried the rider inland fire back at the pier. |

Category 5 is the storm the approved plan directs. The public canon describes the hurricane by those four acts and does not print the words "Cat 5" on the clock table. Treat "Cat 5" as the plan's name for that same storm. `[In Canon]` for the acts. `[In Canon · private track]` for the Category 5 label as production shorthand.

### Town, shop, and the gift

- `[In Canon]` Rae is the rider. She has a homemade surf-wake hybrid, a tow hook, and a running argument with June Henderson about whether a person on a board counts as a motor vehicle. She wants the biggest haul on the island and the gym to see her come in.
- `[In Canon]` The board is electric in [art direction](Art-Direction.md): a self-propelled electric surfboard, waterjet in the tail, mint-rail charge indicator saved for close-ups, signature line of work that should feel within reach of Paz's workshop.
- `[In Canon]` Rae receives a plain black technical wetsuit. Seams and hardware are black. The loud mirrored shades, the signed Palmetto 05 jersey, and the green bag on her left hip are finds. Sources: live canon, [CR-016](../Records/CR-016/README.md), [Build 7 guide](Build7/Guide.md).
- `[In Canon]` "The Gift" is that suit. Build 7 starts free control on the pier already in the suit. The suit grant is idempotent at the transition to play, on skip, and when upgrading an older save. The guide says the prepared opening should not be an invented cutscene, and that the owner makes the opening film. This roadmap is that owner-approved film plan. It does not by itself retire the pier-start rule. See decision CR-018-04.
- `[In Canon]` Stand on the fishing pier looking inland. A two-lane beach road threads between the motels and Jo's surf shop. The three-story inflatable flamingo got loose in April. The town still pays for the billboard.
- `[In Canon]` Jo Bell, shaper, wants her foam blanks back, especially the one she swears broke a county speed record. She reopens the shop. She signs every board on the bottom so the fans can read it.
- `[In Canon · private track]` The approved plan places the opener's start in the kitchen, the sprint on beach road, the shop beat at Jo's shaping bay, and the playable handoff at the dock. Build 8's handoff already uses a starting dock for the playable rider pass. The kitchen-to-dock film is this plan.

### Rae's Build 10 face `[In Canon · private track]`

The approved plan names `Rae-10.blend` as the Build 10 master on MattAW, with eye contact, wind blink, asymmetric smile, and an eye-dart used in the cold open. Those controls are how Step 2 binds the locked shot list.

This repository does not contain the blend, a Build 10 executable, or a face rig. Agents use the shot list's control names and leave the file on the build machine.

### The Mudskipper and the built regions `[In Canon · private track]`

The approved plan states that the private playable already has three regions:

| Order | Plan name | Plan code | What the plan says is there | Public canon relationship |
|---|---|---|---|---|
| 1 | Palmetto Key | `Key` | Flooded beach road and pier. Electric surfboard and The Gift. | The place, the pier, the beach road, the shop, and the suit are `[In Canon]`. The region code is the plan's id. |
| 2 | Pelican Cut | `Pelican` | Deeper channels, bridges, and wakes. | `[In Canon · private track]`. The public map is still one district: pier, canals, diner loop, ridge. |
| 3 | Sawgrass Ridge | `Ridge` | Less-flooded upland creeks and downed wrecks. | `[In Canon · private track]`. [CR-004](../Art/Concept/locations/README.md) already puts a dry ridge and the gym ramp at the finish of the first district. The creeks-and-wrecks region is the plan's larger reading of that ridge. |

`[In Canon · private track]` The Mudskipper is the wheeled off-road landboard. `Coop::GetWheels` is the plan's name for the unlock that opens Sawgrass Ridge. No such symbol exists in this public shell.

`[In Canon]` The approved first-district layout remains the pier-to-canals route, the southern diner loop, and the ridge finish, with greyboxes at the Pink Flamingo stairs, Walt's bait-shop cut, and the ridge gym ramp. Source: [locations](../Art/Concept/locations/README.md).

### Cast `[In Canon]`

| Who | Canon fact | Plan use |
|---|---|---|
| Frankie Vale, AM 880 | Calls the storm like a small-town sportscaster. Half the island owes him money. The other half is on hold. | Zero-render radio. Scratch VO. No booth camera in the opener. |
| Kip, Recovery Partners | One immaculate airboat, gold vinyl wrap. He takes the nearest high-value find, throws the biggest rideable wake, and studies tape. | Shot 5, the boat past the flooded intersection. |
| Jo Bell | Shaper. Blanks. Signs the bottom. | Shots 3–5, on camera. |
| Paz Vega | Mechanic. The tool chest. Builds tow fittings and calls the first one the Hernia. | Named in the cast. Hernia Mk II is a later proposal, not this fitting. |
| Walt Reed | Bait man. The cash box stays level. | Named in the cast. |
| Nia Brooks | Diner. The pie sign. Scores landings with breakfast specials. | Named in the cast. |
| Kit Lane | Music teacher. Fragile double-neck bought with marching-band money. | Named in the cast. His canon rent-back is the guitar brochure. |
| June Henderson | Bus driver. Wants the outside line. Keeps score. Knows every approach to the gym. | Named in Jo's shot 5 errand. |
| Len Henderson | Gardener. Wants one decent picture of Biscuit. Holds the bow tie dry. | Named in the cast. |
| Sol Das | Station engineer. The spare aerial. | Named in the cast. |
| Biscuit | Cream French bulldog, red bow tie, first character met in play. Rides in the basket's fitted seat and never takes a cargo slot. | Shot 6, barking on the pier ledge. |
| Rae | Rider, above. | Every opener shot. |

`[In Canon · private track]` Blacktip shark patrols are part of the approved plan's cast of moving hazards. The public canon has no shark. Read them as obstacles in the same family as a wake or a closing route: speed, scale, and a shrinking chance to cash in. This plan specifies no injury, no bite result, and no gore. The E10+ tone in the canon still governs.

### What the plan adds `[Proposed]`

- A Fortnite-grade pre-rendered cutscene pipeline and a thin D3D11 playback seam. The approved plan states that FirstPrint, on the private playable, has no video decoder. This public checkout has no `FirstPrint` tree, so that premise is recorded, not re-verified here.
- Expansion regions 4 and 5, in section 4.
- A 164 BPM surf-punk stem for the opener. [Audio direction](Audio-Direction.md) keeps Kit's jingle studies at 144, 116, and 132 BPM. The stem does not replace them.

---

## 2. Low-token AAA cutscene pipeline

`[Proposed]` Recommended architecture, sized for a Fortnite-caliber pre-rendered bar on hardware Matt already has:

**Hybrid offline RTX 4090 pre-render (Blender 5.2.5 EEVEE Next / UE 5.8.4 Sequencer) + thin D3D11 Media Foundation to `ID3D11Texture2D` playback hook (about 250 lines of C++) + zero-render Frankie radio / Build 10 face-cam micro-beats.**

Spend target is $0 of new GPU cost: one local RTX 4090 on MattAW. [Tools.md](Tools.md) still requires owner approval before any install, account, or purchase. This chapter does not grant that approval.

[Plan.md](Plan.md) already names Unreal Engine 5.8 and a proposed 120 Hz simulation. The `.4` patch and Blender 5.2.5 are this roadmap's pins for the cutscene template. The public tool register still says "Blender current LTS" until an owner install decision picks the pin up.

### Five production steps

**Step 1. Lock a one-page shot-list JSON. Low tokens.** `[Proposed]` process, now executed for the opener.

Script, framing, dialogue, and beat durations lock before any 3D tool opens. The locked file is [cs01_opener_shotlist.json](Cinematics/cs01_opener_shotlist.json). Step 2 may not invent a shot to solve a render problem. A story change is a new record and a new JSON.

**Step 2. Reuse one master scene template on MattAW.** `[Proposed]`

One Blender 5.2.5 scene bound to `Rae-10.blend`, or one UE 5.8.4 Sequencer template. The same scene carries pre-tuned Cat 5 rain, Palmetto golden-teal storm lighting, stylized Fortnite rim shaders, and camera-shake rigs. Shots are markers and constraints on that scene. [Cinematics/README.md](Cinematics/README.md) is the consumption contract. Golden-teal is the template name. The measured chips stay the [art-direction color script](Art-Direction.md): salt blue and straw in the outer bands, bruised indigo and deep jade in surge, warm tungsten against a cold cyan rim inside Jo's shop.

**Step 3. Scratch VO and a local audio mix.** `[Proposed]`

Matt's scratch reads, or a local TTS pass, for Frankie Vale and Jo Bell. FirstPrint surf-punk stem at 164 BPM enters on shot 2. No voice model of a real person, and no copied commercial track. Final performance stays an owner session. Kit's all-clear studies are untouched.

**Step 4. Batch render 1080p60 MP4 on the MattAW RTX 4090.** `[Proposed]`

H.264 or HEVC through FFmpeg. Masters and encodes stay off this public repository with the rest of the private media. The shot list's frame count is the conform: 3,120 frames, 52.0 s, 60 fps, 1920×1080.

**Step 5. Wire one thin D3D11 playback seam.** `[Proposed]`

Driven by `FirstPrint/cutscene_triggers.inl` on the private playable. A bit in `Town::seenCutscenes` records that a film has played. `matchCut` requests an 80 ms presentation blend into the live 120 Hz camera. The simulation does not advance during the blend. At 120 Hz, 80 ms is 9.6 ticks, so the blend is a clock time, not a tick count.

The public shell does not gain these types in this PR. The specification agents implement later, on a branch after Factory Zero allows game code, is:

```cpp
// Proposed. Not compiled in this repository.
struct CutsceneSpec {
    const char* id;
    const char* mediaStem;
    uint32_t seenBit;       // bit in Town::seenCutscenes
    const char* trigger;    // token in FirstPrint/cutscene_triggers.inl
    float durationS;        // 0 until that film's shot list locks
    bool matchCut;          // 80 ms blend into the live 120 Hz camera
};

static const CutsceneSpec kCutscenes[] = {
    { "cs01_opener",     "cs01_opener",     1u << 0, "FIRST_LAUNCH_NEW_SAVE", 52.f, true  },
    { "cs02_first_bank", "cs02_first_bank", 1u << 1, "FIRST_HAUL_BANKED",       0.f, false },
    { "cs03_mudskipper", "cs03_mudskipper", 1u << 2, "MUDSKIPPER_ACQUIRED",     0.f, false },
    { "cs04_region",     "cs04_region",     1u << 3, "REGION_UNLOCKED",         0.f, false },
    { "cs05_eye",        "cs05_eye",        1u << 4, "STORM_EYE_ARRIVAL",       0.f, false },
    { "cs06_back_wall",  "cs06_back_wall",  1u << 5, "BACK_WALL_CLIMAX",        0.f, false },
    { "cs07_port_final", "cs07_port_final", 1u << 6, "ALL_REGIONS_CLEARED",     0.f, false },
};
```

`cs01_opener` is the only row with a locked duration. The other six ids are reserved so the bitmask stays stable. `REGION_UNLOCKED` carries the region code (`Pelican`, `Ridge`, and any later code) as trigger payload. It is one slot, not one film per region, until a shot list splits it.

Zero-render Frankie radio and Build 10 face-cam micro-beats stay outside the video decoder. A line and an eye dart do not require a 52-second file.

---

## 3. Cutscene #1, the opener, and the registry

`[Proposed]` film of `[In Canon]` people and places, with private-track rigs where section 1 says so.

**Vibe:** Crazy Taxi × Skate 3 × 1080 × Hydro Thunder. Fortnite-caliber direction. 52.0 s. Seven shots. 60 fps. 3,120 frames. 1920×1080.

The production lock, including camera, lighting, acting, VO, SFX, and the Phase 0 flags, is [cs01_opener_shotlist.json](Cinematics/cs01_opener_shotlist.json). The summary below is the human index. If they disagree, the JSON wins.

| Shot | Time | Frames | Picture |
|---|---|---|---|
| `CS01_S01` | 0:00–0:07 | 0–419 | Cold open. Kitchen radio, Doppler Cat 5 on the television. Frankie, off camera: "Evacuation order is mandatory—which means the swell is officially uncrowded." Rae slams the volume up. Rack focus from the radio to her eyes and the Build 10 eye-dart. |
| `CS01_S02` | 0:07–0:15 | 420–899 | Sprint down beach road. Low 24 mm Steadicam chase. Boarded motels, whipping palms, the inflatable flamingo billboard flapping loose. Evacuee headlights stream inland. Rae sprints seaward. Rain on the lens. The 164 BPM bassline enters on the cut. |
| `CS01_S03` | 0:15–0:23 | 900–1379 | Burst into Jo's Surf Shop. Whip-pan from the storm-shuttered door to Jo at the shaping bay. Warm tungsten against a cold cyan storm rim. Jo: "Figured you wouldn't leave." |
| `CS01_S04` | 0:23–0:34 | 1380–2039 | The Gift. Jo pulls the tarp off the signed custom electric surf-wake hybrid and tosses the plain black wetsuit. Hero low-angle 360 orbit, then three 1.0 s snap zooms: zipper up, fin-lock click, mint-green battery glow. Inner frames are `beats` in the JSON (1380–1679, 1680–1739, 1740–1799, 1800–1859, 1860–2039). |
| `CS01_S05` | 0:34–0:42 | 2040–2519 | The errand. Over-the-shoulder through rain-streaked glass as Kip's gold airboat blasts the flooded intersection, then a close on Rae's asymmetric smirk. Jo: "Storm surge took my county-record foam blank—and half the block's gear. Grab it before Kip rents it back to me, and check on June and Biscuit." |
| `CS01_S06` | 0:42–0:48 | 2520–2879 | The dock run. `vertical_slice_poc: true`. Crane sweep rising behind Rae as she sprints onto the timber fishing pier, board under her arm, suit glistening. Biscuit barks in the bow tie on the pier ledge. Pier flags bend in the wind. |
| `CS01_S07` | 0:48–0:52 | 2880–3119 | The hop. `vertical_slice_poc: true`. Rae leaps off the dock, slaps the board onto the chop, and lands in a crouching carve. From 51.92 s to 52.0 s, an 80 ms cross-dissolve matches camera FOV, water height, and yaw to `Ride::reset()` tick 0. Any button skips straight to that same tick. |

Shots `CS01_S06` and `CS01_S07` are the Phase 0 picture. Before any render of those two shots, or any final VO, read [Pre-Render Character Lock (CR-021 Dependency)](#pre-render-character-lock-cr-021-dependency). The names in this table stay the CR-018 lock until that gate is satisfied in its own record.

Shot 5's line is locked performance copy. Canon wording for the want is "the one she swears broke a county speed record," and the published rent-back joke is Kip handing Kit a brochure for the guitar. The opener aims that joke at Jo's blank on purpose.

Shot 4's suit is The Gift. The board's drive stays Rae's homemade hybrid. Jo shaped it and signed the bottom.

### Event-triggered registry `[Proposed]`

| Id | Trigger | Duration | Match-cut | State |
|---|---|---|---|---|
| `cs01_opener` | `FIRST_LAUNCH_NEW_SAVE` | 52.0 s | yes, 80 ms | Shot list locked |
| `cs02_first_bank` | `FIRST_HAUL_BANKED` | 0, unlocked | no | Id reserved |
| `cs03_mudskipper` | `MUDSKIPPER_ACQUIRED` | 0, unlocked | no | Id reserved |
| `cs04_region` | `REGION_UNLOCKED` | 0, unlocked | no | Id reserved. Payload is the region code. |
| `cs05_eye` | `STORM_EYE_ARRIVAL` | 0, unlocked | no | Id reserved |
| `cs06_back_wall` | `BACK_WALL_CLIMAX` | 0, unlocked | no | Id reserved |
| `cs07_port_final` | `ALL_REGIONS_CLEARED` | 0, unlocked | no | Id reserved. Section 4 proposes a 35 s Region 5 finale. That 35 s is not a lock. |

`BACK_WALL_CLIMAX` and `ALL_REGIONS_CLEARED` are two triggers. The approved plan named them as one climax family. They occupy `cs06_back_wall` and `cs07_port_final` so a storm act and a season ending can each fire once.

Skip and completion of `cs01_opener` both grant the plain black suit once, matching the Build 7 idempotent gift. The scene file is not required to start a ride.

---

## 4. Five-region gear-gated progression

Gear gates the next region. The board under the rider is the key.

### Region 1 · Palmetto Key · `Key` `[In Canon]`

Flooded beach road and fishing pier. Electric surfboard. The Gift black wetsuit. Motels, Jo's shop, the loose flamingo billboard, Kip's gold airboat, eight locals, Biscuit, Frankie on AM 880. The playable 15-minute, four-act storm in section 1 is this region's clock. CR-004's pier, canals, diner loop, and ridge gym are the approved layout inside it.

### Region 2 · Pelican Cut · `Pelican` `[In Canon · private track]`

Deeper channels, bridges, and wakes. The plan treats the region as already built on the private track. The public district map does not yet name Pelican Cut. Agents who only have this repository stage channels inside the approved canal layout until a canon revision gives Pelican its own map.

### Region 3 · Sawgrass Ridge · `Ridge` `[In Canon · private track]`

Less-flooded upland, creeks, and downed wrecks. The gate is The Mudskipper, the wheeled electric off-road landboard, through `Coop::GetWheels`. The public ridge is the dry finish: water tower, school gym, "Go Mullets," last hundred feet uphill through the high-school lot. The creeks-and-wrecks wilderness is the private-track expansion of that ridge, not a rewrite of the gym finish.

### Region 4 · Space Coast Causeway and Launch Flats `[Proposed]`

Gear gate: a hydro-foil / wind-sail rig.

The public layout says the launch tower across the lagoon is a sightline and that there is no crossing to the pad. A causeway is a later-season proposal. It does not get built into the first-district greybox under this file. Any future crossing has to supersede that "no crossing" line in its own decision.

### Region 5 · Eye-Wall Port Authority and Old Pier `[Proposed]`

Gear gate: the Storm-Grapple Tow Reel "Hernia Mk II," plus the full hybrid water/land board.

`[In Canon]` Paz's first tow fitting is the Hernia, a workshop fitting for the heavy tool chest. `[Proposed]` Hernia Mk II is a new grapple reel. It does not rename the first fitting.

The finale the plan describes is the ultimate Crazy Taxi + Skate 3 + Hydro Thunder gauntlet: shifting containers, a double Blacktip pack, a swirling debris funnel, and Kip's final ambush. Proposed picture length is 35 s, into the Mullets gym block party. "Go Mullets" and the open gym doors are `[In Canon]` as the finish. The 35 s film, the port authority, and the container gauntlet are `[Proposed]`. `cs07_port_final` is the reserved id. Its duration stays 0 until a shot list locks.

Blacktip reads, if the proposal proceeds, stay non-injurious obstacles. The canon wipeout is a sputtering rider, a floating yard sale, and a chance to steal the haul back.

---

## 5. Standalone proof and post-1.0 rollout

Each phase is `[Proposed]` work on top of the locked Step 1 list. None of them is authorized game code in this PR.

### Pre-Render Character Lock (CR-021 Dependency)

> **Before rendering Phase 0 PoC (`CS01_S06`–`CS01_S07`) or recording final VO,** lock the canon character updates defined in CR-021 ([`Design/World-Polish-Region-Unlocks-and-Rename-Plan.md`](World-Polish-Region-Unlocks-and-Rename-Plan.md), [PR #33](https://github.com/kingmadellc/hurricaneparty/pull/33)).

`[Proposed]` This callout is a gate for the agent who picks up the Phase 0 opener. It does not apply the renames, does not edit [cs01_opener_shotlist.json](Cinematics/cs01_opener_shotlist.json), and does not change live canon. The shot list still names Rae and Biscuit. CR-021 is open direction. Owner approval of that plan is still required before a rename, a remodel, a Phase 0 scene, or final VO.

1. **Step 0 (Collision Fix):** Rename Pelican Cut's existing angler NPC from `Mae` to **Cora** across all 7 Build 10 source files (`fleet.h`, `locals.inl`, `lettering.inl`, `wardrobe.h`, `outskirts.inl`, `waterfront.inl`, `README.md`).
2. **Protagonist Rename:** Rename `Rae` → **Mae** (replacing `Rae` references in `cs01_opener_shotlist.json`, Blender rig exports, and UI strings).
3. **Dog Rename & Remodel:** Rename `Biscuit` → **Finley** and remodel as a **silver-grey Labrador** (replacing `Biscuit` references in `cs01_opener_shotlist.json`, `biscuit.inl` → `finley.inl`, and Blender masters).

### Phase 0 · Do now

Do not open this slice until the [pre-render character lock](#pre-render-character-lock-cr-021-dependency) above is satisfied. Shots 6 and 7 still name Rae and Biscuit in the locked JSON.

A vertical slice of shots 6 and 7 on MattAW's RTX 4090: the pier sprint and the dock hop.

The locked picture is 10.0 s, frames 2520–3119. The plan's "~15 s" and "~10k–15k tokens" are the budget around that picture (leader, handles, review slate, and the token cost of driving the template). They are not extra story time and they are not a change to the 52.0 s lock. Zero Build 11 impact: no playable source edit. The blend stays private.

### Phase 1

An isolated playback spike on a branch: about 250 lines, Media Foundation decoding into an `ID3D11Texture2D`, and the 80 ms match-cut. One film, one blend, one skip path to `Ride::reset()` tick 0. No second decoder.

### Phase 2

The full 52 s Cutscene #1 for the 1.0 launch, conformed to the locked JSON, scratch or final VO, and the Phase 1 seam. `FIRST_LAUNCH_NEW_SAVE` plays it once and sets seen-bit 0.

### Phase 3

After 1.0. Region-unlock stingers (`cs04_region` and any list that splits from it) and the proposed zones 4 and 5, including `cs07_port_final` once its own shot list exists.

---

## Order of authority

1. [Live canon](HURRICANE-PARTY-Canon.md) and merged records for story that is already public.
2. This roadmap for the approved plan, including private-track claims and proposals.
3. [cs01_opener_shotlist.json](Cinematics/cs01_opener_shotlist.json) for the opener's frames, lines, and cameras.

A proposal becomes canon only through a later decision that says what it supersedes. This file is not that decision.
