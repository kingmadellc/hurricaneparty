# Hurricane Party - Build 8 Playtest Feedback (Matt, Dec 16, 2026)

Matt's own words from playing build 8, the current build, recorded live and unedited in substance. For Codex and the other agents to reason over and incorporate into build 9.

STATUS: Final. Matt finished dictating on Dec 16, 2026, and said to add this to GitHub. Nothing here has been pushed to GitHub yet.

## 1. Faces: highest priority for build 9

- The faces of the primary character Ray, along with the faces of all of the NPCs and in-game characters, are laughably bad.
- They are super low detail. There is no texture to their face. It just looks like a Roblox face.
- It is really bad, and we have to make improvements here for build 9. This is the highest priority item.
- We need a visual style and sort of flair to how we design the human faces.
- It needs to look like the reference photo. It needs to look as close to the reference photo as possible.
- Right now Ray's face is laughably not even close. It looks bad, so please fix it.

## 2. Controls: add swappable control profiles

- The controls are still a problem.
- Matt got feedback from a play tester who is not Matt, and that play tester recommended one control system (see Kasey's settings below).
- Matt still does not see an option to switch between different control styles.
- The ability to completely remap the controls to whatever you want is in there, which is cool, and Matt would like to keep that.
- On top of the remapping, add settings that are like profiles that you can swap between:

### Profile 1: Skate settings (Skate 3 mode)

- The Skate settings Matt asked for from Skate 3 (see build 3 feedback, point 6).
- Matt would love to just be able to turn on Skate 3 mode and those are the controls now, and it feels like he is in Skate 3 but on a surfboard in a hurricane.

### Profile 2: Default

- The default controls that are already hooked up right now.

### Profile 3: Kasey's settings

- From the play tester (Kasey). These are basically making the left trigger the charge and jump button, so you can keep your right thumb on the analog sticks for tricks.
- Kasey also said that frankly, keeping all of the major game functions to LT, RT, LB, RB might be the way to go, so that you can always be manipulating the sticks.
- Reason over those notes and implement them as this profile.
- Addition from Matt, dictated later in the same session: when you pull back the left or right (stick), you do deeper cuts and sharper turns. That should be part of Kasey's settings.

### Profile 4: 1080 mode

- Research the game 1080 from Nintendo 64 (1080 Snowboarding). It was an awesome snowboarding game.
- Matt wants a 1080 mode that is their control system implemented as a profile.
- Research note: see 1080-CONTROL-PROFILE-RESEARCH.md, filed alongside this feedback.

## 3. Flamingo hitch disconnects too easily

- Matt tried to hitch up to the large flamingo.
- He stayed connected for a very short while, and then came disconnected very easily.
- For whatever that mission is, it is still way too easy to become disconnected.
- It should require some real failure to become disconnected.

## 4. Photos off the honeymoon suite jump show the face problem too

- In the photos that you take when you go off the jump underneath the honeymoon suite, the face looks so bad.
- This is the same face problem as point 1, showing up in the photos.

## 5. Rider animations are not dynamic enough

- The rider animations are not dynamic enough. The rider stays in the same position at all times.
- There need to be different variations of how she rides based on different context in the game.
- At certain times she should have a wider, more athletic stance.
- At other times, if she is just going around slowly, she walks to the front of the board and does little old school surfing tricks.
- Those animations need to be really cool and fun.
- We might even want to look at adding dance moves and things like that in the future, or dance animations.

## 6. Radio station feature

- Add a radio station with different music to toggle through.
- We should think about the Surfrider having headphones on, and maybe a cord going into her pocket or something.
- Or maybe it is just some waterproof headset unit of the future that does not require anything in her pocket.
- Music should be a cool part of the game.
- Eventually Matt is going to put his own tracks in the game that you can swap between.

## 7. Environment art: take the detail to the next level

- The environment art is starting to look much better, but we still need more detail.
- Up close, Matt would like to be able to see textures and wood grains and things like that on some of the buildings.
- He would like to see more texture to the sidewalk.
- The detail is getting better and better, but we have to take it to the next level.
- Look at AAA game quality in terms of finishes and details, particularly character faces and rigging and animation and how they move and look, and figure out how we go from what Matt would say is a very early build right now to more of a quality polished build, particularly with regards to NPC and main characters' faces.
- The AAA character face and rigging part of this point is the same push as point 1.

## 8. Dynamic lighting via Windows Dynamic Lighting

- Matt would like dynamic lighting integrated, so the game works with the Windows Dynamic Lighting feature.
- It needs to work on the ASUS Ally, Ally X, and X20 Ally. That is what Matt is going to be playing on, so he wants it to work on that.
- It also needs to work on the Windows build if there is a device connected that supports Windows Dynamic Lighting.
- It needs to support the LampArray work that is implemented in that.
- In-game events need to trigger lighting on the device itself, and there needs to be very little latency between that, so that it feels like the device is reacting to the game.

## 9. Pink flamingo archway and jump design tweak

- The design of the pink flamingo needs a little bit of a tweak. It does not look realistic.
- Right now there is an archway and a jump, and the jump is only like half the width of the archway.
- The jump should take up most of it, or the full width, so that if you are going to go off the jump you are forced to go through the archway.
- Matt acknowledges there might be a path in the waterway around it, but he feels like the jump should take up the full width of the archway.
- He thinks that would look better.
- The archway should be more connected to the building. Maybe it is more of a high rise with another floor attached to that, so it does not just look so disjointed from the rest of the hotel.

## 10. Menu fonts

- Update the fonts used in the menu. The font in the menu is a little too bold.
- Matt wants something that fits the world and canon of our design, but is still easy to read.
- The menu itself looks pretty good, so keep that. Just change the font, a little bit.

---

## Filing notes (not Matt's words)

- Build check: the repo record confirms build 8 is the current build. The Build 8 handoff (OPS-007, Design/Build8/README.md) is the latest character work on main, and no later build is recorded.
- Reference photo, open question: the repo does not pin one single face reference photo by name. The closest pinned reference is Art/Concept/build-07/rider-front.png (CR-015-A), filed in Design/Build8/inputs.json under the role "suit_and_glasses," and the Build 8 handoff directs refining Rae's face, tied-back wet hair, fingers and bare feet using only the first two panels of that sheet for the suit. Whether the reference photo Matt means is that sheet, or a different photo, is not settled in the record and needs Matt to confirm before anyone builds to it. Note the earlier Rider.md casting sheet (Design/Characters/Rider.md) is marked retired in the repo, with a pointer to Rae in the Build 8 handoff, so it should not be treated as the reference without Matt saying so.
- Name spelling: Matt dictated "Ray." The repo record spells the rider "Rae." Kept as dictated above; the repo spelling is Rae.
- Play tester name spelling: the play tester is Kasey, spelled K-A-S-E-Y. Matt corrected this explicitly mid-dictation. An earlier draft of this file used a different spelling for the name; corrected everywhere, including Profile 3.
- Controls check: nothing in the repo record shows a control profile system as built. The Build 8 handoff says to keep board response, camera, and game rules intact, and the Skate 3 gamepad spec drafted Dec 15 was never pushed to the repo. Matt's report stands as the current state: full remapping exists, profile switching does not.
- Numbering note: Matt's Kasey addition (deeper cuts and sharper turns on pull back) was dictated as its own item but belongs inside Profile 3, so it is filed there and not numbered as a separate point. The dynamic lighting and pink flamingo points follow as points 8 and 9. The archway-to-hotel connection belongs with the flamingo design, so it is filed in point 9, and the menu fonts are point 10.
- Radio cross-reference (point 6): see MUSIC-SFX-RESEARCH.md in this same staging folder, which covers free music sources, SFX libraries, and this radio design. That research was presented to Matt on 2026-12-16 and he has not yet said push it.

---

*Source: Matt's live dictation after playing build 8, Dec 16, 2026. He asked that this be documented and put on GitHub so Codex and his other agents can read it.*
