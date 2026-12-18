# Hurricane Party — Build 13 Gameplay Polish & Controls Card Plan

[Interactive plan page](https://cursor.com/canvas/store-4f43aa89-856b-45e7-95c9-b0be76362f89/fee21b38-4450-423f-a21b-2a551ccd8fd8) · Filed from Matt's Build 12 playtest feedback, 18 December 2026.

Grounded in the Build 12 ("Hang Time", 17 Dec 2026) source in the private Build 12 track. Paths below are relative to `FirstPrint/` unless shown otherwise. Line numbers are for the Build 12 files as unpacked.

Matt's feedback covered here: **#2** controls card, **#3** dual playable cast (Rae/Biscuit + Mae/Finley) with Mae's hair and Finley's Labrador model, **#4** physical 4-side region gates, **#5** mission pacing and item discoverability, **#6** auto-grind, **#7** wave/weather riding animations.

---

## 0. Executive summary

| # | Area | What Build 12 actually does | Build 13 direction |
|---|------|-----------------------------|--------------------|
| 2 | Controls card | `Page::Controls` is a scrolling table of 20 rebindable actions × KEY/XBOX columns (`station.inl:258-310`). The Trick guide is two text pages (`trick_cards.inl:31-123`). No controller art anywhere. | Add a **Controls card** page with an Xbox line-art diagram whose callouts are read from the live bindings, plus a combo reference. Keep the remap table one click away. |
| 3 | Dual cast | `Closet::rider=0` is hard-wired (`wardrobe.h:60`); `worn()` always starts from `starters[0]` (`wardrobe.h:98-104`). Mae's dye is index 0 **Espresso #34221D** and Hair/Dye are not in the editable gear list. The dog mesh in `finley.inl:49-193` is already silver but has small folded ears, a thin 4-segment tail and a round skull. "Biscuit" survives only as a legacy trace column (`ride_trace.h:13`) and sculpt marks. | Add `castId` (0 = Rae/Biscuit, 1 = Mae/Finley) in a new save field. Both share the outfit. The only differences are hair colour and the dog mesh/coat. Mae gets a new **Strawberry Blonde** dye; Biscuit and Finley become separate dog rigs. |
| 4 | Gates | 4 `BorderGate`s (`regions.h:26-31`), all at z≈230–239 on the **north** side of each chart. Crossing needs a confirm press (`play.h:103-104`), then `changeRegion()` **resets and drops you at the destination hub** (`journey.inl:90-100`). The perimeter is a hard deflecting wall (`ride.cpp:263-268`). | Put physical gates on the real perimeter edges, on the side that faces each neighbour. Locked gates show a barrier; once unlocked you ride straight through both ways, keeping speed and heading. |
| 5 | Missions & items | Passenger trips are point-to-point with no timer or hazards outside Last Ferry. Straight-line legs run 63–255 m (about 4–17 s at cruise). Named gear is moved by the search seed into one of 6 pockets per owner (`search.h:8-16`). It renders only inside 71 m (`haul.inl:137`) with a 0.43 m buoy ring. The compass arrow shows only if the player pinned that owner on the map (`radio_hud.inl:446-458`). | Multi-leg ferry routes with checkpoints, hazards, shortcuts and passenger reactions. A layered item finder: tall beacon, directional audio, proximity compass, and a placement audit. |
| 6 | Grinds | Air landings on low rails already lock automatically (`tow.inl:649-650`). **Riding onto a rail from the water or ground needs the edge held** (`skim=u.bite && …`, `tow.inl:650`). Assisted grinds **end when the edge is released** (`ride.cpp:660`). Roof coping not entered from the air needs the edge held (`high_lines.inl:5`), and without it the air reach is only 53.5 % of the window (`high_lines.inl:7`). | Auto-capture on any contact with forgiving lateral and angular windows. A classifier picks the variation from approach angle, board yaw, pitch and steering. Manual balance and exit rules stay. |
| 7 | Riding animation | `Balance` already has springs for edge, chop, wind, cloth and power (`balance.inl:40-109`). Weather only feeds **crosswind** into `wind`/`cloth` and **rain** into `wetness`. There is no wave-intensity or storm-stage input to posture. | A 4 × 4 × 7 matrix (wave intensity × weather × action) driving additive posture layers on top of the existing springs. |

---

## 1. Build 12 controls — exact bindings and trick system

### 1.1 Action enum and defaults
`play.h:12` — `enum Action { Left,Right,Drive,Edge,Pop,Grab,SpinLeft,SpinRight,Brake,Reset,Pause,TowSwitch,Jet,OtherGrab,Chart,Interact,Tune,ChangeView,RearView,Technique,Actions };` (20 actions)

`play.h:13` — pad axis codes: `LSLeft=16, LSRight, RSLeft, RSRight, LT, RT, LSDown, LSUp, RSDown, RSUp`. Button codes 0–15 are the XInput bit positions (`play.cpp:248`): 0 D-pad Up, 1 Down, 2 Left, 3 Right, 4 Menu, 5 View, 6 LS click, 7 RS click, 8 LB, 9 RB, 12 A, 13 B, 14 X, 15 Y.

`play.h:15-16` defaults:
```
keys {A,D,W,Shift,Space,X,Q,E,S,R,Esc,F,Ctrl,C,M,V,N,J,H,G}
pad  {LSLeft,LSRight,RT,LT,12,14,RSLeft,RSRight,LSDown,15,4,13,9,8,5,0,3,7,1,2}
```

### 1.2 Default Xbox layout (what the card shows)
| Xbox input | Action (`actions[]`, `play.cpp:12`) | In play |
|---|---|---|
| Left stick L/R | Carve left / right | Steer. In the air, Skate uses it to spin (`riding_styles.inl:36-37`). |
| Left stick up | (grab direction) | Nose direction for grabs (`play.cpp:314`) |
| Left stick down | Slow | Brake. Tail direction for grabs (`play.cpp:316`) |
| RT | Pump | Drive / accelerate (`Drive`) |
| LT | Bite / rail assist | Edge. Hold for assisted rail/roof grinds; stomp when tapped near flat (`Edge`) |
| A | Load / pop | Hold 0.5 s to load, release to jump (`Pop`) |
| X | Indy grab | First grab hand (`Grab`) |
| LB | Melon grab | Second grab hand (`OtherGrab`) |
| RS left / right | Spin left / right | Air spin |
| RS up / down | (flick gestures, Skate) | Trick-stick sweeps (`sweep()`, `trick_input.h:13-68`) |
| B | Hitch / park | Tow basket, release from the park tow (`TowSwitch`) |
| RB | Boost | Jet boost (`Jet`) |
| Y | Restart route | (`Reset`) |
| Menu | Pause | (`Pause`) |
| View | Field map | (`Chart`) |
| D-pad Up | Interact | Invite Finley / ride past, clip on to the park tow (`Interact`) |
| D-pad Down | Look back | `RearView` |
| D-pad Left | Second push | `Technique` (body-flip modifier) |
| D-pad Right | Next station | `Tune` (radio) |
| LS click | Camera view | `ChangeView` |
| RS click | (unbound by default) | — |
| A / Enter (fixed) | Confirm | Pickup, drop-off, counter, gate confirm (`play.h:84-104`) |

Other stock profiles (`play.h:22-29`, names `profileName[]={"Default","Skate","Casey","1080"}`, `ride.h:182`):

| Action | Skate | Casey | 1080 (Snow) |
|---|---|---|---|
| Pump | A | RT | LS up |
| Bite / edge | LB | LB | LT |
| Load / pop | RS up (flick) | LT | A |
| Indy grab | RT | RB | RB |
| Melon grab | LT | X | B |
| Slow | B | LS down | LS down |
| Restart | Y | D-pad Left | D-pad Down |
| Hitch / park | D-pad Left | RS click | X |
| Boost | RB | LS click | LB |
| Look back | D-pad Down | Y | Y |
| Technique | X | A | RT |

### 1.3 Board flips (six) — `FlipId`, `tricks.h:3`; values/ticks `tricks.h:11-16`
| Flip | Points | Ticks | Default keyboard (while loaded) | Default pad | One-stick | Skate flick (RS) |
|---|---|---|---|---|---|---|
| Kickflip | 120 | 48 | SpinLeft (Q) | Tap X while loaded, release A | LS up-left | Flick up-left |
| Heelflip | 120 | 48 | SpinRight (E) | Tap LB while loaded, release A | LS up-right | Flick up-right |
| Pop shuvit | 100 | 42 | Left or Right tap | LS left / right | LS left/right | Scoop left/right |
| Varial kickflip | 180 | 55 | SpinLeft + Left | RS left + LS left | LS down-left | Left to up-left |
| Tre flip | 260 | 64 | SpinLeft + Down, then Up (≤12 ticks) | RS left then down→up | LS down-right | Left to up |
| Impossible | 280 | 66 | Up + OtherGrab | LS up + LB | LS down | Left, up, then right |

Sources: keyboard/button chords `trick_input.inl:47-55`; tap flips `trick_input.inl:59-68` (tap window 54/44/35 ticks on Easy/Medium/Hard); one-stick `trick_input.inl:69-76`; sweep recognition `trick_input.h:25-67` (18-sample ring, load |y|≥0.51, side |x|≥0.53). Guide text: `trick_cards.inl:64-86`. Nollie: loading from the nose (`trick_input.inl:82`, `u.nollie`). Nollie flips score ×1.20 and switched ×1.25 (`tricks.inl:5-6`).

Catch: ready at progress ≥0.82 with ≤28° remaining (`tricks.inl:74`). A manual catch between 0.90 and 1.05 is a **Stomp** (+25 %, +1.4 m/s); past 1.12 is **Sketchy** (half points). Easy/Medium auto-catch at ≥0.98 (`tricks.inl:75-83`).

### 1.4 Grabs (nine) — `heldGrab`, `ride.h:221-228`; table `trick_cards.inl:92-105`
| Direction | X (Indy hand) | LB (Melon hand) |
|---|---|---|
| Neutral | Indy 60 | Melon 65 |
| LS up / W | Crail 75 | Nose 70 |
| LS down / S | Tail 70 | Method 95 |
| LS left | Mute 75 | Melon |
| LS right | Stalefish 85 | Japan air (Melon on Skate / one-stick) |
| X + LB together | Japan air 110 | |

Hold 24 ticks (0.2 s) to tweak (+35–50 %, `tricks.h:21`, `tricks.inl:171`). Up to **three different grabs** per air (`tricks.inl:163`), with a +15 % bonus per extra grab (`tricks.inl:16`). Let go before landing.

### 1.5 Body flips and corks — `tricks.inl:106-120`
Technique (D-pad Left) + LS up = **Frontflip** (220). Technique + LS down = **Backflip** (240). Add spin (RS sideways) = **Misty 540** (380) / **Rodeo 540** (410). Commit after 6 ticks of held direction (16 in 1080).

### 1.6 Spins, grinds and lines
Spin with RS left/right (or LS in Skate / one-stick). Centre early to land; the landing tolerance is 13° for a clean trick landing (`tricks.inl:197`). Grinds: 50-50, Nose press, Tail press, Boardslide, Backslide (`radio_hud.inl:2-4`). Bank a line by landing and braking.

---

## 2. Controls Card spec (Build 13)

### 2.1 Where it lives
- New pause/title entry **"Controls card"** placed directly above the existing **Controls** row (`station.inl:23`). The remap table stays as it is.
- New page `Page::Card`, with LB/RB or ←/→ switching between **Card**, **Board flips**, **Grabs & body flips** and **Grinds & landings**.
- First launch of Build 13 shows the card once after the pier film, dismissible with B.

### 2.2 Visual spec
- Canvas 1600×900 design units, matching the existing menu boards. Background `deskInk` at 0.94 over a dimmed live scene.
- Controller drawn as **line art**: 2.5 px outer contour, 1.5 px inner detail, no fills except button glyphs. Ink `paper`; active/hover `mint`; leaders `sun`.
- Callouts: left column for LT, LB, D-pad, LS and View; right column for RT, RB, face buttons, RS and Menu. Each callout is a 1 px leader from the control to a label with the action name and a one-line "what it does".
- **Bindings are read live** through `binding(s, action, true)` (`postcard.inl:5-8`), so remaps and Skate/Casey/1080 profiles relabel the card. Fixed inputs (A confirm, Menu pause) are labelled as fixed.
- Accessibility: text ≥22 design px, labels never overlap leaders, and a high-contrast option uses pure white lines.

### 2.3 Xbox line-art diagram (SVG source, Default layout)
```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" font-family="Inter, Segoe UI, sans-serif">
  <rect width="1600" height="900" fill="#07192c"/>
  <text x="60" y="70" fill="#ffc822" font-size="22" letter-spacing="3">HURRICANE PARTY · BUILD 13 · CONTROLS CARD</text>
  <text x="60" y="112" fill="#f4efe6" font-size="40" font-weight="700">Xbox controller · Default layout</text>
  <g fill="none" stroke="#f4efe6" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round">
    <!-- body -->
    <path d="M600 300 C640 262 720 258 760 282 C782 270 818 270 840 282 C880 258 960 262 1000 300
             C1040 340 1062 470 1046 560 C1034 622 990 640 962 604 C934 568 918 520 890 506
             C860 492 740 492 710 506 C682 520 666 568 638 604 C610 640 566 622 554 560
             C538 470 560 340 600 300 Z"/>
    <!-- shoulders / triggers (top edge) -->
    <path d="M612 292 C640 262 700 258 724 270 L712 292 C690 286 646 288 624 300 Z" stroke-width="1.5"/>
    <path d="M988 292 C960 262 900 258 876 270 L888 292 C910 286 954 288 976 300 Z" stroke-width="1.5"/>
    <!-- left stick -->
    <circle cx="672" cy="356" r="40"/><circle cx="672" cy="356" r="27" stroke-width="1.5"/>
    <circle cx="672" cy="356" r="6" stroke-width="1.5"/>
    <!-- d-pad -->
    <path d="M700 432 h22 v-22 h20 v22 h22 v20 h-22 v22 h-20 v-22 h-22 z" stroke-width="1.5"/>
    <!-- right stick -->
    <circle cx="872" cy="452" r="40"/><circle cx="872" cy="452" r="27" stroke-width="1.5"/>
    <!-- face buttons -->
    <circle cx="944" cy="314" r="17" stroke-width="1.5"/><text x="944" y="321" fill="#f4efe6" stroke="none" font-size="20" text-anchor="middle">Y</text>
    <circle cx="944" cy="386" r="17" stroke-width="1.5"/><text x="944" y="393" fill="#f4efe6" stroke="none" font-size="20" text-anchor="middle">A</text>
    <circle cx="908" cy="350" r="17" stroke-width="1.5"/><text x="908" y="357" fill="#f4efe6" stroke="none" font-size="20" text-anchor="middle">X</text>
    <circle cx="980" cy="350" r="17" stroke-width="1.5"/><text x="980" y="357" fill="#f4efe6" stroke="none" font-size="20" text-anchor="middle">B</text>
    <!-- view / menu -->
    <circle cx="762" cy="350" r="11" stroke-width="1.5"/><circle cx="838" cy="350" r="11" stroke-width="1.5"/>
    <path d="M756 350 h12 M768 346 v8" stroke-width="1.2"/><path d="M832 346 h12 M832 354 h12" stroke-width="1.2"/>
  </g>
  <text x="668" y="262" fill="#f4efe6" font-size="16" text-anchor="middle">LB</text>
  <text x="932" y="262" fill="#f4efe6" font-size="16" text-anchor="middle">RB</text>
  <text x="640" y="240" fill="#f4efe6" font-size="16" text-anchor="middle">LT</text>
  <text x="960" y="240" fill="#f4efe6" font-size="16" text-anchor="middle">RT</text>
  <!-- leaders + labels: left column -->
  <g stroke="#ffc822" stroke-width="1.2" fill="none">
    <path d="M640 240 L470 200 L400 200"/><path d="M640 284 L470 262 L400 262"/>
    <path d="M700 452 L470 470 L400 470"/><path d="M632 356 L470 380 L400 380"/>
    <path d="M751 350 L560 560 L400 560"/>
    <!-- right column -->
    <path d="M960 240 L1130 200 L1200 200"/><path d="M960 284 L1130 262 L1200 262"/>
    <path d="M961 314 L1130 330 L1200 330"/><path d="M925 350 L1130 400 L1200 400"/>
    <path d="M997 350 L1130 470 L1200 470"/><path d="M944 403 L1130 540 L1200 540"/>
    <path d="M880 420 L1130 610 L1200 610"/><path d="M849 350 L1040 660 L1200 660"/>
  </g>
  <g fill="#f4efe6" font-size="22">
    <text x="60" y="207">LT · Bite / rail assist</text><text x="60" y="269">LB · Melon grab</text>
    <text x="60" y="387">LS · Carve · grab direction</text><text x="60" y="477">D-pad · Up invite Finley · Down look back</text>
    <text x="60" y="567">View · Field map</text>
    <text x="1210" y="207">RT · Pump (drive)</text><text x="1210" y="269">RB · Boost</text>
    <text x="1210" y="337">Y · Restart route</text><text x="1210" y="407">X · Indy grab / tap = kickflip</text>
    <text x="1210" y="477">B · Hitch / park basket</text><text x="1210" y="547">A · Hold to load, release to jump · confirm</text>
    <text x="1210" y="617">RS · Spin in the air</text><text x="1210" y="667">Menu · Pause</text>
  </g>
</svg>
```
(The Page version of this card is the review copy. The in-game card is drawn with the game's own `Type` primitives as vector lines, since the engine has no SVG rasteriser; the SVG is the art reference.)

### 2.4 Trick combo & mechanics reference card
Four panels, all labels generated from the current layout:
1. **Get air**: hold A 0.5 s near a lip or crest, then release. Gold bar = stronger launch. Tap LT near flat for a stomp.
2. **Board flips**: the six-row table in §1.3.
3. **Grabs**: the 5×2 matrix in §1.4, plus X+LB = Japan air, the 0.2 s tweak and the three-grab chain.
4. **Body flips, spins, grinds**: §1.5–1.6, plus the Build 13 auto-grind rules (§7).

### 2.5 Acceptance
- Every one of the 20 actions appears on the card or in its footer legend (D-pad Left/Right, LS click, RS click and Y go in the footer if the leader layout gets crowded).
- Remapping any action updates the card on the next frame.
- Switching to Skate, Casey or 1080 relabels the card and the combo tables.
- Readable at 1280×720 and 4K.

---

## 3. Dual playable cast: Rae/Biscuit + Mae/Finley

### 3.1 Build 12 findings
- `wardrobe.h:2`: "Only Mae is playable here." `wardrobe.h:60`: `static constexpr int rider=0;`
- `wardrobe.h:98-104`: `worn()` copies `starters[rider]`, then overlays only the 9 gear slots (`wardrobe.h:63-65`: Base, Shirt, Jacket, Bottom, Shades, Piercing, Lens, Jersey, Bag). **Hair, Dye, Face, Complexion and Brows are never player-editable**, so Mae always wears `starters[0]` = `{0,0,0,0,0,...}` (`wardrobe.h:37`): High pony, **Dye 0 = Espresso**.
- `wardrobe.h:79`: `int active=0; // Retained for serialization. Never bind the actor to this field.`
- Hair dyes (`outfits.inl:16-19`, `ClothDye{mid,shadow,trim}`):

| Index | Name | mid | shadow | trim |
|---|---|---|---|---|
| 0 | Espresso | #34221D | #1E1516 | #633D2C |
| 1 | Chestnut | #582B26 | #391D23 | #783A30 |
| 2 | Honey | #E29A50 | #91552E | #FFCA78 |
| 3 | Copper | #9B3921 | #672720 | #ED6235 |

- Hair colour reaches the mesh at `sculpt.inl:69,78` (`hair = a.hair ? a.hair : dye.mid`), with root darkening `baseHair = toneMix(hair, 0x352024, .27)` (`sculpt.inl:82`). The pony uses `hairDye[r.look[Look::Dye]]` (`wet_hair.inl:10`). Portraits use the same path (`eye_contact.inl:228`).
- Tests lock the single rider: `tests/closet_checks.inl:21` "only Mae at the pier, controller and keys skip unavailable rider selection" and `:126` "six stored IDs give one identical playable Mae".
- Dog: `finley.inl:49` "Finley A." Colours at `finley.inl:70`: `silver=0x8d9399, pale=0xa8aeb3, cocoa=0x3a3f45, slate=0x666d74`, so **the coat is already silver**. The shape is the problem:
  - skull `ell(a.face,.166,.147,.14)` (`finley.inl:145`), rounded, no pronounced stop
  - ears are small "soft triangular fold" pipes from the brow to y −0.097 (`finley.inl:156-162`)
  - tail is 4 segments × 0.085 with radius 0.042→0.024 (`finley.inl:95-102`), thin and curled up
  - torso width 0.171–0.181 (`finley.inl:82-85`)
- Cinematics already describe her as a "Silver Labrador, folded charcoal ears, red bow tie" (`Cinematics/CS01-12.json:91`) and draw the same mesh (`Cinematics/Studio.py:79-83`).
- "Rae" is the previous rider identity: the release tooling switched masters from `Rae-%d.blend` to `Mae-%d.blend` at build 12 (`Playtest/private_release.py:82`), the `Rae-skin` plate is still packaged (`Playtest/Resources.ps1:24`), and the rim cage is still named `riderCage::raeRim` (`sculpt.inl:84`). Biscuit appears in the trace header (`ride_trace.h:13`) and sculpt shot marks (`Art/Sculpt.py:553`).

### 3.2 Cast model
```cpp
enum class CastId : int { RaeBiscuit = 0, MaeFinley = 1 };
// Saved in settings-v13 as "cast <id>"; absent => MaeFinley to keep Build 12 towns unchanged.
```
- `Closet::worn()` starts from `starters[0]` for **both** casts, so they share the exact starting outfit (black wetsuit, `starters[0][Base]=1`) and the same equipped gear.
- Per-cast overrides applied after gear:
  - **Rae/Biscuit**: `Dye = Rae` (keep the Build 11 Rae hair colour; recover it from the Build 11 source or the Rae reference; not present in this Build 12 snapshot).
  - **Mae/Finley**: `Dye = StrawberryBlonde` (new index 7).
- Add a **Rider & companion** row to the pier/pause menu and to Mae's gear. Left/right swaps the cast, and the preview turntable shows rider plus dog.
- The cast only changes looks. Handling, physics digest, missions and saves stay identical, and `appearanceChecks` should assert equal digests.

### 3.3 Mae hair: strawberry blonde values
| Channel | Hex | RGB | Notes |
|---|---|---|---|
| mid | **#E3BE8C** | 227, 190, 140 | Light blonde base |
| shadow | **#B98A62** | 185, 138, 98 | Warm, slightly rosy underside |
| trim / highlight | **#F6DDB4** | 246, 221, 180 | Sunlit strands |
| strawberry tint | #D9926E | 217, 146, 110 | Mix 12–18 % into mid on the outer layer and flyaways only |
| root | toneMix(mid, #6B4A3A, .22) | — | Softer than the current #352024 roots so the hair reads light at the scalp |

PBR targets: roughness 0.38–0.46 along the strand, anisotropic highlight shifted warm, and wet darkening capped at 18 % (today's wet path must not push her back toward brown). Acceptance: in the pier daylight shot and the gear preview, the median hair hue sits between 32° and 40° with value ≥ 0.80. Compare against the Mae reference image side by side.

### 3.4 Finley vs Biscuit: dog rigs
| Feature | Biscuit (Rae's dog, keep) | Finley (Mae's dog, new Labrador) |
|---|---|---|
| Skull | Current rounded skull, width 0.166 | Broader skull: width **0.188**, flatter crown, clear stop where the muzzle meets the forehead, muzzle length +12 % and boxier |
| Ears | Current small folded triangles | **Drop ears**: wide leather set high, hanging to the jaw line (tip y ≈ −0.19), length ≈ 0.27, gentle wind flap |
| Tail | Current thin curled tail | **Otter tail**: thick at the root (radius 0.062), tapering to 0.028, carried straight out/level, slight upward curve, slower wag |
| Chest | Current | Deeper, wider brisket: chest width **0.205**, depth +15 % |
| Body | Current compact build | Longer topline (+8 %), muscular shoulders and hindquarters |
| Legs | Current | Straighter forelegs, slightly heavier bone, larger round paws with visible webbing hint |
| Coat | Biscuit's original coat (restore from Build 11 art / reference) | **Silver-charcoal**: base #9AA0A6, charcoal ears/topline #5B6168, pale muzzle/chest #BFC4C8, nose/lips #2E3136 |
| Accessories | Biscuit's original | Keep the red bow tie, teal rescue vest and handle |

Implementation: split `firstFriend()` into `drawBiscuit()` and `drawFinley()`, selected by `castId`. Keep `FriendPose`, boarding, paw cues and the ledge logic shared. Update the cinematic `heroFinley` path to call `drawFinley`, so film and play match. Keep Biscuit's seat, collision and basket positions identical so there is no gameplay drift.

### 3.5 Acceptance
- Both casts selectable at the pier; the choice persists across sessions and imports.
- Outfit, gear and unlocks are identical between the two.
- Mae's hair reads as light strawberry blonde in play, portrait and cinematics.
- Finley is identifiable as a Labrador in silhouette at 15 m (drop ears, otter tail, broad head).
- Existing saves load with Mae/Finley selected.

---

## 4. Four-side region boundary gates

### 4.1 Build 12 findings
- Regions: `enum Region { Key, Pelican, Ridge, RegionCount }` (`ride.h:231`).
- Bounds (`regions.h:9-13`, `ride.h:100`): Key `limits{-140,-65,287,350}`, Pelican `{-91,-40,91,267}`, Ridge `{-95,-40,95,299}`.
- Gates (`regions.h:26-31`):
  ```
  {Key,Pelican,{-80.5,0,230}}  {Key,Ridge,{80,0,239}}
  {Pelican,Ridge,{81,0,235}}   {Ridge,Pelican,{-65,0,237}}
  ```
  All four sit near the **north** edge, 9–37 m inside the far boundary, and none are on the west, east or south sides.
- Detection: `localGate(range=16)` (`journey.inl:46-51`). The prompt appears within 28 m (`journey.inl:60`).
- Locked behaviour: a soft push-back inside 6 m while locked (`journey.inl:69-78`), plus the gate card (`gate_card.inl`).
- Crossing: requires the confirm edge (`play.h:103-104`) → `Session::crossGate()` (`ledger.inl:118-134`) → `crossBorder()` (`journey.inl:80-89`) → `changeRegion()` (`journey.inl:90-100`), which calls `reset()` and `leave(town.hub())`. **You arrive at the destination's hub, not at its border**, with speed reset to 11 (Pelican) or 8 (Ridge) and heading north.
- Unlock rules: `Town::canOpen` (`journey.inl:10-13`, `ride.h:325-328`). Pelican needs 2 favors; Ridge needs 5 favors including one outside the Key, plus the Mudskipper (`wheels`). Storm curfew: `outbound()` (`storm_arc.h:54`).
- Visuals: twin buoys (Pelican) or striped posts (Ridge) with signal lamps, amber when locked and mint when open, plus a cypress-log barrier while locked (`border_lights.inl:2-72`).
- Perimeter: hard deflecting walls on all four sides (`ride.cpp:263-268`).

### 4.2 Build 13 design
**Gate placement.** Each connection gets a gate **on the perimeter edge** of each region, on the side that geographically faces its neighbour, with a matching gate on the other side:

| Link | Region A gate (side) | Region B gate (side) | Landmark |
|---|---|---|---|
| Key ↔ Pelican Cut | Key **west** edge, x = −140, z ≈ 150 | Pelican **east** edge, x = 91, z ≈ 150 | Twin channel buoys + rope-and-float boom |
| Key ↔ Sawgrass Ridge | Key **east** edge, x = 287, z ≈ 200 | Ridge **west/south** approach | Striped posts + cypress swing gate |
| Pelican Cut ↔ Sawgrass Ridge | Pelican **north** edge, z = 267, x ≈ 40 | Ridge **north/east** edge | Mangrove arch + marker pilings |

Keep the existing north positions as optional secondary gates only if Matt prefers them. The default is to move them to the facing sides. Exact z/x offsets get tuned against shorelines and collision in a placement pass. The north and south edges of the Key without a neighbour stay closed coastline with decorative channel markers, so every side reads intentionally.

**Gate anatomy (≈ 22 m wide opening).**
- Two landmark pylons or buoys 11 m either side, with a crossbeam or banner naming the destination.
- Signal lamps: amber = locked, mint = open (reuse `border_lights.inl` colours).
- A visible barrier while locked: boom, net or log gate across the opening, with the existing soft push-back.
- A 40 m approach lane kept clear of clutter, with painted channel lines leading in.

**States.**
1. **Locked**: barrier visible, soft push-back, gate card shows the requirements (favors, Mudskipper).
2. **Ready**: requirements met, lamps pulse, card says "Ride through to open". The first crossing unlocks the region, and the arrival film plays once (`ledger.inl:124-129`) with the rider continuing forward out of the film.
3. **Open**: no barrier, no prompt needed. Riding through the opening plane swaps the region.

**Seamless bidirectional crossing.**
- Replace the confirm-and-teleport with a plane trigger: when the rider crosses the gate plane inside the opening width, and the gate is open or ready, call a new `traverseGate(g)`.
- `traverseGate` maps the rider from gate A's local frame to gate B's local frame: same lateral offset, same speed, heading mirrored into the destination, and the basket/Finley/passenger transformed with them. It does **not** call `reset()` or `leave(hub)`.
- Crossing back uses the same trigger, so free roaming works both ways once unlocked.
- Keep the safety checks from `mayCross` (`journey.inl:52-56`): no crossing with a pending tow pickup mid-animation, during a spill, or during the storm curfew. A passenger aboard is allowed through, since regions are connected.
- Regions & travel on the map stays as fast travel, but it should land the player at the gate rather than the hub.
- Save: `opened` bitmask is unchanged. Add `seenGateFilm`.

**Acceptance.**
- Each region has its gates on perimeter edges, and at least two different sides are used across the map.
- Once unlocked, a rider can go A→B→A without pressing anything, keeping ≥ 90 % of speed.
- Locked gates cannot be crossed from either side.
- Arrival films still play on the first unlock.

---

## 5. Mission pacing & item discoverability

### 5.1 Build 12 findings: ferry / escort trips
- Trip types: `enum Trip { Inbound, Homebound, Evac, TripCount }` (`ride.h:232`).
- Destinations (`journey.inl:104-109`): pickup at `places[].home` / `places[].rescue`, drop at the hub dock.
- Places (`regions.h:9-13`): Key home {48,53}, rescue {44,197}, storage {5,247}; Pelican home {−31,70}, rescue {42,169}; Ridge home {35,98}, rescue {−40,239}.
- Straight-line leg lengths:

| Region | Inbound | Evac (SOS) | Homebound |
|---|---|---|---|
| Palmetto Key | 195 m | **63 m** | 195 m |
| Pelican Cut | **89 m** | 187 m | **89 m** |
| Sawgrass Ridge | 116 m | 255 m | 116 m |

  At cruise 15.35 m/s (`ride.h:124`), 63 m is about 4 s and 89 m about 6 s.
- No route timer, checkpoints or route-specific hazards. The only timed mode is **Last Ferry**: 90/60/30 s to collect two brass and take June to Mullets Gym (`play.h:315-317`).
- Pickup/drop needs slowing: `service()` requires speed ≤ 12 (15 in a clear spell) (`journey.inl:124`). Passenger weight reduces turn rate by up to 11.5 % (`ride.cpp:649`).
- Passengers sit in the basket with simple sway (`passengers.inl`). There are no reactions to jumps, near misses or shortcuts.
- Boat couriers exist (`fleet.h:10-16`: trawler, workboat, water taxi, skiff, relief launch) and can take returns alongside (`fleet.inl:75-90`).

### 5.2 Build 13: longer, richer ferry routes
Design goals: each passenger trip becomes a 45–90 s ride with decisions, in the spirit of Crazy Taxi fare pressure and Hydro Thunder shortcuts.

1. **Multi-leg routes.** Each trip gets 2–4 **checkpoint buoys** (ordered rings) instead of a straight line to the destination. Target route lengths: Key 380–520 m, Pelican 340–460 m, Ridge 420–600 m. Checkpoints bend routes through landmarks (under the arcade pier, around the marina, through creek mouths).
2. **Escalation tiers.** Trip 1 in a region is a gentle 2-leg route. Later trips add legs, tighter rings and hazards. Storm stage scales hazards: Bands = light chop, Surge = debris and crossing boats, Eye = fast open lines, Back wall = surge shortcuts and heavy chop.
3. **Hazards.** Drifting debris that knocks the basket, crossing patrol boats, low bridges that need a crouch/no-pop line, and shallow sandbars that slow you. A hit costs time or passenger comfort, never the passenger.
4. **Storm-surge shortcuts.** Optional risky lines (flooded alleys, ramp gaps, grind rails) that skip a checkpoint and add a style bonus.
5. **Passenger reactions.** Comfort meter driven by hard landings, crashes, near misses and big air. Reactions: leaning into carves, ducking under spray, cheering at checkpoints, a "whoa!" on big air, relief on arrival. Payout and a tip scale with comfort and time.
6. **Optional par times.** Bronze/silver/gold splits shown per checkpoint, with no fail state in free ride. Last Ferry keeps its fixed timers.
7. **Drop-off flourish.** Arrive fast through the final ring for a "clean drop" bonus, then slow for the confirm.

Data: `struct FerryRoute { Region; Trip; std::span<const V> legs; float par[3]; unsigned hazardMask; }`. Routes are authored per region and trip, with mirrored variants.

### 5.3 Build 12 findings: returnable items
- Named gear: `floats[]` (`ride.h:255-267`). Key owners: Jo blank (index 9), Walt cash box (10), Nia pie (11), Paz chest (12), Kit guitar (13). Pelican tackle (26), Ridge radio (28).
- Placement: `Ride::site()` (`journey.inl:167-177`). If `searchNumber()` is non-zero (fresh towns get a seed, `first_visit.inl:84`; `ride.h:311` says zero keeps the original route), named gear moves to `pockets[owner][pocketNumber(seed, owner)]` (`search.h:8-26`). Old towns and Classic keep the authored `floats[]` spots.
- Pocket coordinates (x, z), Key owners:

| Owner | Pockets | Distance from pier start (1.45, 0) |
|---|---|---|
| Jo blank | (23,16) (−33,26) (−17,−20) (19,44) (−45,10) (25,58) | 27–63 m |
| Walt cash box | (−37,84) (−81,28) (−43,70) (−109,122) (−41,166) (−99,170) | 83–197 m |
| Nia pie | (−57,28) (−29,−30) (−27,68) (−63,42) (29,−30) (61,12) | 41–77 m |
| Paz chest | (77,134) (51,66) (91,172) (47,144) (73,188) (63,28) | 68–203 m |
| Kit guitar | (31,110) (9,186) (37,74) (−57,192) (−17,202) (47,18) | 49–203 m |

  Several pockets are beyond 120 m from the start, and some are at map edges (x −109, z 202).
- Rendering: named floats are drawn only within **71 m**, fading in over the last 17 m (`haul.inl:137-139`). They carry a buoy ring of radius 0.432 (`haul.inl:175`). There is no tall beacon, shimmer column or flare.
- Map: the field map plots available items as small dots (`fieldbook.inl:92-94`).
- Guidance: the HUD arrow points at gear only when the player has pinned that owner (`radio_hud.inl:454-456`, `locate()` `waypoints.inl:28-31, 108-117`). Otherwise nothing points to items. Overboard cargo does get an arrow (`radio_hud.inl:515-518`).
- Audio: proximity sound checks only batteries/coral fans (`sound.cpp:188-192`, `j<9`).
- Pickup: basket sweep within 1.63 m for named gear (`tow.inl:584`).
- Mae's lost property (shield, jersey, hip pack) is separate, drawn within 61 m (`rider.cpp:637-643`, `lost_property.inl:2-9`).

This explains Matt finding only one item: items can sit 80–200 m away, are invisible past 71 m, have no world beacon, and give no arrow unless pinned.

### 5.4 Build 13: layered item finder
1. **Diegetic beacon (always on for unreturned named gear).** A vertical shimmer column 6–9 m tall above each item, owner-coloured, with a slow rotating sparkle and a small floating marker buoy. Visible to 220 m, fading between 180 and 220 m. Low-flash mode uses a steady glow instead of pulses.
2. **Owner tint.** Each owner's beacon uses that shop's accent colour (Jo coral, Walt teal, Nia lime, Paz red, Kit orange), matching the shop signs.
3. **Directional audio ping.** A soft sonar/bell ping whose stereo pan and interval follow bearing and distance (2.4 s far → 0.5 s within 25 m). Only the nearest unreturned item pings, and only when no passenger is aboard.
4. **Proximity compass.** Within 120 m, a small HUD edge chevron points to the nearest unreturned item, with distance. It does not replace a pinned objective; it sits under it.
5. **Minimap.** A small corner minimap (optional toggle, default on) shows beacons within 160 m.
6. **Finley cue.** When Finley rides along, she looks and leans toward the nearest item within 60 m, extending her existing brass-pointing behaviour.
7. **Placement audit.**
   - Keep at least 2 of each Key owner's 6 pockets within 90 m of the pier start or the owner's shop.
   - No pocket more than 140 m from the nearest landmark the player is routed past.
   - Line of sight from at least one main lane within 60 m.
   - Log a per-seed visibility report in `tests/search_checks.inl`.
8. **Lost property.** Give Mae's three finds the same beacon at a lower height (4 m).

**Acceptance.** In a 5-minute free ride from the pier, a new player sees at least 3 named items without opening the map. Every named item is visible (beacon) from some point on the main lanes.

---

## 6. Auto-grind

### 6.1 Build 12 findings
- Low-rail capture: `Ride::rails()` (`tow.inl:641-684`).
  - Air landing: `descending = contact==Air && vertical<=.23 && old.y>=height-.22 && p.y<=height+.21` (`tow.inl:649`).
  - Ground/water entry: `skim = u.bite && (Water||Deck||Dirt) && p.y<height+.38` (`tow.inl:650`). **Requires holding the edge.**
  - Alignment: `|cos(travel−tangent)| ≥ (bite ? edgeCosine : railAlignment)` (`tow.inl:654`).
  - Grabs block air capture on Medium/Hard (`tow.inl:655`).
  - Lateral window: `bite ? edgeReach + .34·sun : railWindow` (`tow.inl:656`).
- Windows (`ride.h:203-214`):

| Difficulty | railWindow air / ground | railAlignment air / ground | edgeReach extra |
|---|---|---|---|
| Easy | 1.78 / 1.26 m | .235 / .46 | +.68 / +.81 |
| Medium | 1.36 / 0.97 m | .37 / .61 | +.68 / +.81 |
| Hard | 1.08 / 0.70 m | .50 / .77 | +.46 |

- Variation choice (`tow.inl:663-668`, same in `high_lines.inl:40-44`):
  - `|deckYaw|>.46` or `|crossing|>.23` → Boardslide / Backslide by sign
  - else `|crossing|>.066` or `|steer|>.29` → Nose press / Tail press
  - else 50-50
  - Pitch is not used. There are no 5-0, nosegrind, lipslide, smith or feeble.
- Names: `{"50-50","Nose press","Tail press","Boardslide","Backslide"}` (`radio_hud.inl:3`).
- While grinding a low rail (`ride.cpp:657-676`): ends if `run.assist && !u.bite` (**assisted grind drops when the edge is released**), hard steer > .87, brake > .7, or rail end. Speed decays 0.53/s, minimum 4.
- Roof coping: `grabCoping` (`high_lines.inl:4-22`). Not-dropping entries need `u.bite`. Without bite the reach is `railWindow*.535` and vertical tolerance 0.423 vs 0.83. Roof grind exit when `run.assist && !u.bite` (`high_lines.inl:96`).
- Rails: Key 7 `railLines` (`ride.h:125-133`), Pelican 2 `cutRails`, Ridge 2 `ridgeRails` (`roof_lines.h:5-10`), plus roof copings.
- Pop off a grind sets `run.launch` (`ride.cpp:108`), and flip-out/in-grind bonuses exist (`tricks.inl:18, 201`).

So "grinds are too hard" comes mainly from three rules: ground entry needs the edge held, assisted grinds end on release, and roof coping reach is halved without the edge.

### 6.2 Build 13 design
**Capture volume.** A capsule around each rail segment: radius **1.6 m** lateral (Easy 1.9, Hard 1.3), vertical −0.25 to +0.45 m from rail top, plus a 0.6 m end extension. Magnet pull moves the board onto the rail over 4–6 ticks, scaled by closeness. No button is required for any entry: air landing, water skim or roof edge.

**Entry conditions.**
- Descending or level contact with the rail top.
- Approach angle within **60°** of the rail axis (either direction), i.e. `|cos Δ| ≥ 0.5`.
- Speed ≥ 4 m/s.
- Not in a bail, spill or rail lock.
- Holding a grab no longer blocks capture. The grab carries into the grind if it is held.

**Classifier** (evaluated on the capture tick, using the board's own axes; `θ` = signed angle between board nose direction and rail direction, `φ` = travel direction vs rail, `pitch` = board nose pitch):

| Variation | Rule |
|---|---|
| **50-50** | `|θ| < 18°`, `|pitch| < 6°`, centred |
| **Nosegrind** | `|θ| < 22°`, nose down `pitch < −7°` or LS up held |
| **5-0** | `|θ| < 22°`, tail down `pitch > 7°` or LS down held |
| **Boardslide** | `55° ≤ |θ| ≤ 125°`, board crossing from the heel side (sign by stance) |
| **Lipslide** | `55° ≤ |θ| ≤ 125°`, board crossing from the toe side |
| **Smith** | `22° ≤ |θ| < 55°`, nose leading toward the rail's near side, nose low |
| **Feeble** | `22° ≤ |θ| < 55°`, tail leading toward the near side, tail low |

- Nose/tail low comes from `pitch` plus LS up/down. Heel/toe side comes from stance (`run.switchFeet`) and which side the rider approached from (`crossing` sign).
- Steering bias nudges borderline cases toward the pressed direction, but never blocks capture.
- New `GrindKind` values: add `NoseGrind` (rename Nose press), `FiveO` (rename Tail press), `LipSlide`, `Smith`, `Feeble`. Scoring: 50-50 80, others +30 as today (`tow.inl:618`), with smith/feeble/lipslide +40.

**During the grind.**
- No hold required. The grind continues until the rail end, a pop, a brake > 0.7, or a balance failure.
- Optional manual balance: LS left/right trims weight. A subtle balance meter appears only on Hard or when wobble exceeds 60 %.
- Switching variation mid-grind: LS up/down changes 50-50 ↔ nosegrind/5-0, and a 90° shove turns it into a slide.
- Exit: pop off (existing launch), rail end pop, or carve off with steer > 0.87 after 12 ticks. Releasing LT no longer ends the grind.

**Acceptance.**
- Landing anywhere on a rail within the capture volume starts a grind on all difficulties without holding LT.
- Riding into a rail from the water at ≤ 60° starts a grind.
- In a scripted approach suite of 7 variations × 2 directions × 3 difficulties, the classifier picks the intended variation in ≥ 95 % of cases.
- Assisted-grind regressions (replays) still pass or are re-baselined deliberately.

---

## 7. Wave & weather riding animations

### 7.1 Build 12 findings
- Pose springs: `Motion::follow` (`rider.cpp:589-609`). `fold` goal = .19 + .45|lean| + .24 thrust + .18 rail + .67 charge + .54 impact + .38 pump + heave/load terms (`rider.cpp:597-598`). Air fold uses grab and descent (`rider.cpp:599`).
- `Balance` (`balance.h:36-47`) responses: `onPower, edge, twist, chop, taut, drag, shoulder, look, wind, cloth, tip`, plus `absorb, prepare, lofted, wetness`.
- `Balance::follow` (`balance.inl:40-109`):
  - chop from heave, load and crestLoad (`balance.inl:67`)
  - landing absorb curves (`balance.inl:68-74`)
  - landing anticipation (`balance.inl:75-81`)
  - **wind**: `Band band = r.sky(); crosswind = dot(side, {0,0,band.wind})` (`balance.inl:101-103`)
  - cloth (`balance.inl:104`)
  - **wetness** from `band.rain` (`balance.inl:106`)
- Footwork (`balance.inl:3-39`): wide stance under power or hard carves, nose walk when slow and calm.
- Rider build uses these for pelvis depth, lean, spine and arms (`rider.cpp:669-767, 808-822, 1021-1063`). Wind only nudges relaxed hands by `across*(s*.022*balance.wind.value)` (`rider.cpp:1026`) and cloth flutter (`rider.cpp:973`).
- Weather inputs: `struct Band { wind, rain, surge }` (`ride.h:367`), the 68 s cycle `weather()` (`weather.inl:75-81`), storm stages `WeatherStage {Bands, Surge, Eye, Wall}` (`storm_arc.h:6`), and `forecast.swell` (`ride.h:371`, `storm_field.inl:43`). Wave surface: `Surface{height, wake, face, crest}` (`ride.h:366`).
- **Gap:** posture does not respond to swell size, storm stage, rain intensity or surge. Weather only affects hair/cloth/wetness and a tiny arm offset.

### 7.2 Intensity and weather axes
**Wave intensity** (from `forecast.swell`, local `crest`/`face`, and `heave` RMS over 1 s):
- **Calm**: swell < 0.45
- **Swell**: 0.45–1.2
- **Surge**: 1.2–2.0 or stage Surge
- **Cat-5 wall**: stage Wall or swell > 2.0

**Weather** (from `band.rain`, `|band.wind|`, stage):
- **Clear**: rain < 0.2 and |wind| < 0.35
- **Rain**: rain ≥ 0.2
- **Gale**: |wind| ≥ 0.6
- **Eyewall**: stage Wall with rain ≥ 0.6

**Action**: Cruise, Carve, Boost, Tuck, Air-prep, Landing recovery, Ferry-balance (passenger or heavy cargo aboard).

### 7.3 Posture matrix
Values are additive offsets on top of the existing springs. Knee bend is in degrees of extra flexion; leans are in degrees.

| Wave ↓ / Action → | Cruise | Carve | Boost | Tuck | Air-prep | Landing recovery | Ferry-balance |
|---|---|---|---|---|---|---|---|
| **Calm** | Upright, knees 8°, arms relaxed low, gentle sway | Knees 18°, hips into turn, inside arm low | Knees 14°, chest forward 6°, arms back | Crouch 30°, arms tucked | Compress 0.25 s, arms swing back | Soft knees +12° for 0.4 s | Wide stance, arms out 15° |
| **Swell** | Knees 14°, rhythmic rise/fall with swell | Knees 24°, deeper inside lean 4° | Knees 20°, head steady on horizon | Crouch 36°, chin tucked | Deeper compression, eyes to lip | Knees +18°, arms flare | Wide stance, arms out 25°, counter-lean to basket |
| **Surge** | Knees 22°, staggered stance, arms out 20° | Knees 30°, torso into face 8°, low hand trails | Knees 26°, shoulders braced | Crouch 42°, elbows in | Quick load, head down | Knees +24°, stagger step, recover 0.6 s | Very wide, knees 28°, one hand toward passenger |
| **Cat-5 wall** | Knees 28°, low centre, arms out 30° bracing | Knees 36°, full-body lean 12°, spray guard | Knees 32°, head down into wind | Crouch 48°, body flat-ish | Abort flourish, compact load | Heavy absorb, arms windmill if sketchy | Low brace, both arms wide, look back at passenger |

Weather modifiers (applied on top):

| Weather | Posture change |
|---|---|
| **Clear** | Neutral; occasional relaxed arm swing; look-around on calm cruise |
| **Rain** | Head dips 6–10°, shoulders roll forward 5°, elbows closer to body, blink rate up, hair/cloth wet (existing wetness) |
| **Gale** | Lean **into** the wind 5–12° proportional to crosswind, upwind arm lower and forward, downwind arm out for balance, jacket/hair stream downwind |
| **Eyewall** | Gale lean up to 16°, head turned 15° away from wind-driven spray, squint, crouched 6° more, hands tight; occasional brace against gust spikes |

### 7.4 Implementation
- Add `RideMood { waveTier, weatherTier, action }` computed per tick from the inputs above, with 0.6 s hysteresis so tiers don't flicker.
- Add `PostureLayer` targets: knee flex, pelvis drop, torso pitch/roll, head pitch/yaw, arm spread, stance width. Blend with critically damped springs (rate 6–10).
- Feed into `buildRider` at the pelvis/spine/arm offsets (`rider.cpp:760-767, 818-822, 1021-1026`) and into `leg()` knee targets.
- Keep the system visual only, like `Balance`: no effect on physics or the digest.
- Reduced-motion option scales amplitudes by 0.5.

**Acceptance.** Side-by-side captures of all 4 wave tiers × 4 weather states show clearly different silhouettes at play distance. Transitions are smooth, with no pops at tier changes. Existing pose tests (`tests/pose_twelve.inl`) pass with the new layer disabled, and pass re-baselined with it enabled.

---

## 8. Suggested Build 13 order
1. Auto-grind capture and classifier (largest feel win, contained in `tow.inl`, `high_lines.inl`, `ride.cpp`).
2. Item finder beacons, audio and compass, plus the placement audit.
3. Controls card page and SVG-referenced art.
4. Dual cast, Mae dye, Finley/Biscuit rigs.
5. Perimeter gates with seamless traversal.
6. Ferry route legs, hazards and reactions.
7. Riding animation matrix.

## 9. Open questions for Matt
- Rae's hair colour and Biscuit's original coat/breed look are not in this Build 12 snapshot. Please confirm from the Build 11 source or reference images.
- Should the Key's old north gate positions stay as extra gates, or move to the west/east sides?
- Should ferry trips get fail states, or only par-time bonuses?
