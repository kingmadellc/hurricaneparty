# Hurricane Party - 1080 Mode: Control Profile Research

Research for build 9, supporting point 2, Profile 4 in PLAYTEST-FEEDBACK-BUILD-8-2026-12-16.md. Matt asked for the control system from 1080 Snowboarding (Nintendo 64, Nintendo EAD, 1998) researched and implemented as a swappable control profile. This file covers what the original game actually did, and how it maps onto a surfboard game on a modern Xbox-style gamepad. The mapping is a design proposal for Codex and Matt to reason over; Matt has not approved the specific button assignments below.

## What 1080 Snowboarding did (from the manual and period FAQs)

Sources: the official 1080 Snowboarding instruction booklet (Nintendo of America, 1998, operation card and tricks section), the Neoseeker 1080 Snowboarding Guide/FAQ v1.0, and the 1080 Snowboarding FAQ at n64.icequake.net. Where sources differ in wording, the manual wins.

### The one stick did almost everything

- Control Stick left and right: steer and carve. Tilt further for larger, sharper turns. The stick was analog, so turn strength was proportional.
- Control Stick pushed down-left or down-right: brake. Edge the board into the slope and stop, also used for really sharp turns at the cost of speed.
- Control Stick in the air: control the rider's attitude and center of gravity. Tilt forward or back to level the board with the slope you are about to land on. Landing was a skill: the board had to be level with the ground, or you lost speed or crashed.
- Rotating the Control Stick in the air: spin input. One full rotation asked for a 360, two rotations asked for two, and the game held you to it. Under-rotating a landing was a crash.

### Z Button (the trigger under the left hand): tuck, speed, and landing

- Hold Z while riding: tuck (crouch). Less wind resistance, more speed, and tighter turns. This was held most of the time while racing; period guides describe it as held roughly 90 percent of a run.
- Press and hold Z just before landing: absorb the landing. The rider bends his knees and keeps going without losing speed.
- The tradeoff: while holding Z in the air you cannot do tricks. Tuck and tricks were mutually exclusive, which forced a choice on every jump.

### A Button: the charged jump

- Press and hold A to charge a jump, release to jump. The longer you hold, the higher you jump.
- Hold too long and the rider gets tired and stands back up, so the charge had a natural cap. Timing the release at the lip of a jump gave the best height and distance.

### B Button: grabs

- B was the trick button, and it only did grabs. Direction on the Control Stick plus B (press or hold) gave the grab list: Melancholy, Lien Air, Method, Indy, Tweak, Nose Grab, Tail Grab, Stiffy, Mute Grab, Stalefish, Indy Nosebone.
- Grabs only worked after a jump, and not while holding Z or A.

### R Button: spins

- R was the rotation button. Pressing, holding, and tapping R in combination with rotating the Control Stick produced the spin tricks: 180, 360, 540, 720, 900, and the 1080 Air, the game's signature and most complex trick (a long chained input).

### C Buttons: camera

- C Up: change the viewpoint (three camera angles).
- C Down (hold): look directly behind you, like a rear view mirror.
- C Left and C Right: minor toggles (ghost on or off where applicable).

### The feel, in one paragraph

1080 was famous for being hard to learn and physical to play. Almost everything lived on one analog stick plus one trigger finger: the stick carved, braked, balanced you in the air, and set your spins; Z decided whether you were fast and tucked or free to trick; A was a charged, timed jump rather than a hop button; and landings were earned by matching the board to the slope and absorbing with Z at the last moment. Speed came from tucking, not from a boost button. There was no separate carve button, no trick sticks, and no remapping of any of it.

## How it maps to Hurricane Party on a modern gamepad

Hurricane Party is a surfboard on water, not a snowboard on a slope, and it has systems 1080 never had (boost, tow rope, collection basket, rescues). The mapping below keeps the 1080 skeleton intact for riding, jumping, tricks, and landing, and puts Hurricane Party's extra systems on the inputs 1080 barely used. Proposed assignments, for reasoning, not yet decided:

- Left stick: carve and steer, proportional like the original. Push down-left or down-right to brake and check speed, the 1080 edge stop. This is the core of the mode and should not change.
- Left stick in the air: pitch and attitude. Level the board with the water or the landing surface, exactly the 1080 landing skill. Hurricane Party already wants bad landings to crash (build 3 feedback, point 10), and this is the control scheme that makes that fair: the player had the tool to level out and did not.
- Rotate the left stick in the air: spins, one rotation per 360, held to account on landing, as in the original.
- LT (the modern Z, same finger position under the left hand): tuck. Hold to crouch on the board, cut drag, gain speed, and carve tighter. Press and hold just before touchdown to absorb a landing and keep speed. While LT is held in the air, tricks are locked out, same tradeoff as the original.
- A, hold and release: the charged jump. Hold to charge, release to pop, longer hold means higher jump, and holding past the cap makes Ray stand back up. This replaces a tap-to-hop jump inside this profile only.
- Right stick directions plus RB, or RB held with right stick directions: grabs, translating the original's stick direction plus B. The right stick is the modern stand-in for reaching for the board; RB is the modern B position. Either could work; this is the one assignment in the profile that most needs a playtest call from Matt.
- RT (the modern R position): spin modifier. Hold RT and rotate the left stick for the spin tricks, mirroring R plus stick rotation. Tapping patterns can grow the 540, 720, 900, and 1080 equivalents over time.
- Right stick click or View button: camera cycle, the C Up role. Hold Y or the Menu-side equivalent for look back, the C Down role. Exact buttons here are free choices; 1080 only fixes that camera lived off the riding inputs.
- Hurricane Party systems with no 1080 equivalent: boost, tow rope engage and disengage, and basket interactions need homes that do not break the tuck-versus-tricks tradeoff. Candidates: X for tow rope, B for basket and interaction, LB free for boost, or boost on RT when not airborne. Flagged as open: 1080 gives no guidance here, and whatever is chosen should stay consistent with the other profiles where possible.

## What makes it feel like 1080, and what to protect

- Speed from posture, not a button. In this profile, tucking is the speed system. If boost stays fully available on top, the tuck stops mattering, so consider whether boost in 1080 mode is limited or unchanged. That is a design call for Matt, not settled here.
- Landings as a skill check. Board level with the surface plus a late LT press equals a clean, fast landing. Anything else feeds the crash and wipeout system Matt already asked for.
- One stick, one trigger finger. The left hand does the riding. If a proposed change moves carving, braking, or balance off the left stick, it is no longer 1080 mode.
- Charged jump timing at lips and wave faces. The hold, release, and tired cap should be tuned against wave faces the way the original was tuned against jump lips.
- Difficulty is the point. Period reviews called the scheme very difficult to learn, and players loved it anyway. Do not sand down the landing and spin discipline to match the default profile; the contrast between profiles is the feature Matt asked for.

## Open questions for Matt

- Grabs: right stick directions plus RB, or RB with left stick directions exactly like the original B plus stick?
- Boost in 1080 mode: full boost, limited boost, or tuck only?
- Does the charged A jump replace tap jump for the whole profile, including small hops, or only for big air?

---

*Sources: 1080 Snowboarding instruction booklet, Nintendo of America, 1998 (archive.org, N64 Manuals set); 1080 Snowboarding Guide/FAQ v1.0, Neoseeker; 1080 Snowboarding FAQ, n64.icequake.net; 1080 Snowboarding, Wikipedia (modes and trick structure cross-check). Researched Dec 16, 2026. Research only, not pushed to GitHub.*
