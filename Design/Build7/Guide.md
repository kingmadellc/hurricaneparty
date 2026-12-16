# Hurricane Party · Build 7

> **Build 7 design history.** Follow [Build 8](../Build8/README.md) for the active baseline and scope. Reuse the character and encounter details below. Earlier milestones and test hypotheses describe the last handoff.

## One more pass

**Biscuit spots things you might miss. The Big Float takes you places you might miss.** Both should make a rider change course for the sheer pleasure of trying something. Keep the board responsive enough that a solo run is still worth playing.

*King Made · 2026-12-15 Pacific · Starting point is the original Build 6. Target is Build 7. Tuning and story beats are proposals until tested in play.*

### The first ride

Picture the starting dock. A room key drifts past the end of the planks. One ear turns. Then the other. A French bulldog in a red bow tie taps the rim of your basket, looks at the key, then looks back at you. The only prompt is **Ride with Biscuit**. You can also just hit the throttle.

- **Leave the pier.** Invite him and he hops into the forward seat of the floating collection basket. Angle just wide of the key. His weight drops the inside lip, the key tumbles in, and the brass tag rattles against the tray. Ride alone and line the same key up with the normal opening.
- **Take a picture.** Kip's gold airboat throws a wake toward the wet stairs of the Pink Flamingo. The lower aisle is wide open. Take either route. The chapel shutter fires late. The little print develops after the landing. Somehow Biscuit has managed to get his entire face in front of yours.
- **Follow the pink reflection.** Across the flooded parking lot, an enormous pair of sunglasses slides past the roofline. A loose gold tow loop clinks against a signpost. The vanes on the motel all fall still. You have time to tow the inflatable away from a bottleneck and line up a run.
- **Feel the line change hands.** The pennants snap toward the pier. The huge shoulder rounds out. Suddenly the float is towing you. Lean across the pull and let go toward the wake. The float keeps sailing. Your board keeps its speed. Somewhere behind you, a very small dog is sitting perfectly upright.
- **Go back for a better one.** Try the other floor, thread a pickup on the outside of a turn, or line up the shutter just as the giant bird passes behind the motel. Len will keep the photo you choose. You can also spend the entire run riding.

These beats follow the rider's position and the weather. No one has to sit through the list. In the short test, let the first print take about 25 seconds and offer another line by 60 seconds. Test the wind change separately from a saved Eye start. Keep the real storm clock intact.

### What changes in this pass

| Area | Build 7 direction |
|---|---|
| Opening | Biscuit is the first character you meet during play, before any other playable encounter, story prompt, announcer or rival. Move the prior solo-only opening and late companion unlock out of the critical path. Preserve the solo route. |
| Companion | He rides inside the towed collection basket. A fitted orange seat borrows Tangerine's look. Keep the three tube designs available as cosmetic references. |
| Big Float | One wind-driven, persistent object. The same wind that changes the water changes who is towing whom. |
| Story | Replace static introductions with glimpses of locals at work. Use the same faces and props in play, dialogue and memories. |
| Default rider | Preserve the player’s existing **white woman** in Build 6. Refine her face, wet hair, gear and weight on the board. The earlier A/B/C casting exercise does not define the default. |

## Biscuit · The first friend

![Biscuit, the collection basket and the Big Float](../../Art/Concept/build-07/first-friend.png)

### Meet him without stopping

Stage the dog on a dry launch ledge in the opening chase view, well inside the safe frame. His silhouette, the key and the basket make one little triangle. Put the first lightweight object on the natural path, the second just off it and a third on the next bend. Use an actual eligible local collectible if the room key is unavailable. No free currency for replaying the meeting.

| State | What the player sees | Rule |
|---|---|---|
| Waiting | Ear turn, paw tap, glance. A single action next to the seat. | Start in control. Reveal the optional action as soon as he is visible. Hold radio chatter, Kip's entrance and other story offers until the ride is chosen or the player crosses the exit marker. No minimum wait. |
| Boarding | He steps off the ledge into the basket and braces. | A tap reserves the seat immediately. Blend the hop over about 0.45 s using a moving landing target. If the player accelerates, resolve him safely to the seat. Never stall the board. |
| Riding | Paws on the orange lip, nose working. | The companion follows the rider's actual tow state. Persist the choice across retries. Keep his seat out of the sale, bank, cargo and passenger manifests. |
| Solo | Biscuit stays on the dry ledge and watches you go. | No reminder, missed-quest text or sad bark. Offer the same prompt again at the next safe dock. Use one persistent character ID and move him only out of sight. |
| Resting | At a dock he hops out and settles on a folded towel. | A dock action switches modes without restarting. Restore the last deliberate choice on continue. A new profile always meets him there. |
| Recovering | On a wipeout the rider gets soaked. He stays composed. | Keep him seated in normal spills. For a hard separation, float his seat to a courtesy dock, reunite on safe respawn or at the next dock. No injury state, rescue timer or automatic sale of cargo. |

### Let him help without playing for you

Use the existing basket pickup behavior as the control case. **He helps with one plausible near miss at a time.** Earlier tests had weak pickup response. Fix ordinary basket contact first. If a solo player needs a dog just to collect things, the baseline is broken.

1. **Spot.** In the fixed simulation, project the actual trailing basket path about 0.8 s forward. Consider visible, unclaimed, small floating objects on the same open water, in free capacity and reachable from either side. Reject objects across walls, above a balcony, behind a barrier, in another tow or already in the normal swept mouth. Sort by time of closest approach, lateral miss and stable ID. Hold one choice to avoid head flicker.
2. **Tell.** Roughly 0.6 s before contact, his ear then nose turns to the item. One quiet tap comes from that side. For players who cannot see the basket, use a brief outward flick of the relevant rim or a small optional left/right paw glyph near the existing pickup cue. Captions can say “Biscuit taps left.” No repeated barking. Suppress this cue during jumps, grinds and a shutter flash.
3. **Commit.** Keep the ordinary carve going toward the indicated side for about 0.15 s. Match the direction in basket space. His paw presses down and a short soft scoop opens on that side for 0.35 s timed around the projected contact. Queue the lean until that window. Continue straight or steer away and ordinary collection still works. No extra command or automatic change to heading.
4. **Collect.** Sweep the moving scoop over the water between ticks, adding at most 0.35 m beyond the normal mouth on that side for that target. Show the item roll over the rim into the mesh. Claim it exactly once through the normal inventory path. Keep its original mass, value, banking and boost rules. The player keeps control of boost.
5. **Reset.** Close the scoop and let him sit up. Give it about 1.25 s to recover. If the item is lost, full, blocked or claimed first, cancel cleanly. Ordinary pickups remain active. Large cargo, quest props, passengers, the guitar and the giant bird never enter this assist path.

**A concrete turn.** The normal rim will miss a motel key by 24 cm on the left. Biscuit taps left. The player holds a gentle left lean and hears the tag land. A second key 60 cm outside the other rim still needs a real change of course. Neither gets pulled through a piling. Use measured basket-relative left and right for a skidding sled. At 50 mph the board covers about 18 m in 0.8 s. Sweep continuously and recheck the projected closest point each tick. When there is no fair reaction window, suppress the cue and leave ordinary collection alone.

### Make him belong in the world

- Use the selected cream French bulldog with a patch over **his left eye** (viewer’s right head-on), wide round-tipped bat ears, short muzzle, red bow with a golden knot and teal flotation vest. The bow flattens in a gust. His paws grip before impact and relax once the basket planes.
- Give him a protected forward recess, orange bumper with the square repair, low outer scoop and a separate open cargo pocket behind. Even full cargo leaves his face readable. At rest, his weight settles the front a little. Balance the hull so normal trim and capacity match solo play.
- If towing can be switched off, confirm the local behavior. A stowed companion folds into a visible passenger cradle on the retained basket base, with collection disabled. Where the whole basket detaches, use the courtesy-dock routine instead. Never leave a hidden dog on an absent mesh. Warn at a dock before a job that needs a different rig.
- The helicopter’s String Bag takes freight only. The Henderson job recognizes a Biscuit already on board and changes its opening line. It cannot spawn another dog or confiscate the player's companion. Len can keep a print while Biscuit stays with you.
- On a clean landing he rises an inch to pose for the shutter. On a miss he follows the drifting object once with his eyes. In the quiet Eye, use one snuffle and let the weather go silent. Keep expressive gestures rare enough to notice.

## Big Float · You tow it. Then it tows you.

Palmetto Key bought a three-story inflatable for tourism. It got loose in April. The town is still paying for the billboard. Let the player discover what a nine-metre inflatable can do in a hurricane.

### One object, four ways to use it

| Phase | What gives it away | Player choice and consequence |
|---|---|---|
| Outer bands | A pink head drifts above the motel roof. A moving pink stripe crosses the water. | It is a landmark. Follow the reflection to the open parking lot or take the shorter motel route. Introduce it after the dog, with no interruption. |
| Surge | The broad ring shoulders around a corner. Foam peels off its leading side. | It is a moving obstacle and a wake. Skim the outside shoulder for a small lip or take the sheltered inside water for a pickup. Both exits stay open. |
| Eye | The flags drop, vinyl creaks and a yellow loop knocks against a bollard. | It is a towable load. Line up beside the tail and tap the existing context action. Move the loop past a light pole to point the next pull down either open lane. The quiet is part of the reward. |
| Back wall | Pennants and surface streaks reverse first. The shoulder fills, the tow line straightens and the pitch of the tether rises. | It becomes a sail. Give it room for speed or carve across the pull for an earlier exit. Release at any time. The loose bird continues seaward toward the pier. |

**For a sandbox without a full cycle**, give the test map a reproducible wind change using its existing water and wind system. Start at the still lot, show 3 seconds of shifting flags, then ramp the wind over about 1 second. A developer reset restores the same scene for another try. In a phase-locked free ride, let the player explicitly choose a gust test. Respect a locked Eye. Avoid changing the live storm schedule.

### Two lines a player can invent

**The service lane.** Park the tail by the outside row of lamps. Let the bird pull you along the open lot, cross its track and let go just before the curb ramp. Land toward the pier with enough time to rejoin the motel. The wide turn costs time but buys room to carry speed. A clean landing records a distance and a personal best using the existing trick system.

**The wedding photo.** Leave the bird farther outside, release earlier and steer through the lower motel aisle as its head crosses the opening in the background. The inflatable stays in the lot. The print might get a bird, a bow tie and the rider together. Save that actual image if the player chooses. Avoid a forced photo, a new ending or an invisible prerequisite.

The route up to the gym at Home Court stays a real uphill ride. The reversed current takes the bird toward the pier. The player must release and turn inland for the gym. Confirm the line against the actual Build 6 map and move the test lane to existing open water if the named landmarks differ.

### The tow problem

Keep the basket on the existing short, low yellow stern line. Put the **independent temporary bird tether** on a small swivelling side fitting forward of the rider’s leading foot. Its free end clips to the gold loop on the bird's tail. Lead it outboard on the side nearest the bird. Both lines stay visible. The carabiner clack, rising taut-line note and water drag explain attachment.

1. **Approach from alongside.** Offer a single context action in open water at roughly 4 m from the loop, below about half ordinary cruising speed, with a clear sweep and an available side. Allow a later catch of a slow drifting loop. Never attach on impact or when banking, grinding, midair or boarding Biscuit. Reserve a clear side lane so the loop can pass from aft quarter to forward quarter without crossing the basket.
2. **Draw it out.** Start with about 6 m of slack-adjusted line. The motor moves the rider, the offset pull gradually rotates the floating ring. Speed falls gently under load. Maintain steering, including a route away. If the rider cuts across the wrong side, give slack and release before the rope hits the rider or basket.
3. **Catch the reversal.** Use the existing wind field on the broad upper shoulder. As the inflatable passes alongside, line tension goes slack, then rises on the forward quarter. Delay the strongest pull until the loop leads the board. Ramp force with actual separation. If the bird never gets ahead the player gets no artificial launch.
4. **Choose a radius.** At first tautness allow a second context tap to pay out to about 10 m over a second. The longer line gives the float more room to accelerate before a broad swing. The short line changes direction sooner. No mandatory new buttons. If tests find the extra tap distracting, lock to the shorter length.
5. **Release.** The explicit release action targets the bird first and leaves the stern rig alone. End force on that tick. Preserve the board’s instantaneous velocity and let the normal ride, jump, grab, grind, landing and wipeout rules decide the outcome. The bird drifts on. A clean release has a low rope flick, a brief reduction of spray noise and no camera cut.

### Engineering boundaries

- **Body.** One persistent entity and one authoritative transform. Place buoyancy samples around the ring using the existing surface. Start with eight lightweight collision segments around the torus, a broad shoulder wind sample, a compliant neck and capped roll. Keep the broad patched ring visibly riding on the water. The small hooked head, orange dark-tipped bill, black shades, tape and gold loop should match Big Float B and the corrected B3 icon. Keep the open center legible. Yield at the rim and redirect a glancing contact. Never let the bird squash or trap the board.
- **Force.** Measure loop separation d, free length L, positive extension e = max(0, d − L) and relative separation speed v along the line. For e > 0, apply tension clamp(k × e + c × v, 0, limit) along the line and the opposite force at the loop. For slack, use zero. Start at a gentle pull limit equivalent to about 0.30 × normal cruise speed per second of acceleration. Taper positive work near 1.25 × cruise and preserve faster pre-existing trick speed. Measure masses and existing caps before tuning. A longer line or release adds zero impulse.
- **Wake.** Derive a small local crest outside the moving shoulder from the existing contact field, with a calmer lee inside. Fade with relative speed and distance. No water on upper floors. If the engine has no local wave support, validate the tow first and defer the extra wake until it has matching physical contact.
- **Safety.** Check swept space for the bird, both cables, the board and basket. In a threatened crossing, obstruction, tight cut, grind, jump, wipeout, overload or second tow request, detach the bird before any constraint can yank the rider. Give a short audible warning when possible. Never break the passenger link as a side effect. Ignore bird attachment for a short cooldown until the player releases the input. On a blocked drift, let the bird compress and slide toward valid broad water. Fold the neck and let the shades disappear last only for a real softening event. Recover out of sight if fully stuck.
- **Fallback.** If the live game only supports one constraint, implement an offset force-limited link to the float in the same simulation and render a simple taut or slack curve. If this cannot clear the basket in testing, ship the free-drifting obstacle and wake behind a test switch and keep towing in development. Never make a player dismiss Biscuit to test the bird.
- **No interference.** Keep one viable route past the bird at all times. No entry into the arch, bait cut or a narrow canal. No suction into the hole. Do not move it to the player on an invisible timer. When far away simulate its coarse drift on the same weather clock, restoring only on unobstructed water.

## First print · A reason to come back

The rider used to take the chapel pictures. She knows the shutter is late because she made it late. Biscuit sees the brass bell and sits up. Len, whose bow tie matches his dog's, has been trying to get one decent picture of him.

**Let the photo be evidence.** Trigger from the real course crossing, delay by the existing shutter offset, capture from the fixed chapel lens and keep the chase camera in control. Show the print at the edge after the landing. If the rider wipes out, keep the funny frame. Re-arm after the whole rig exits and comes back through the approach. A miss stays available. Crossing the same volume twice in one pass yields one print.

| Frame | Baseline draft treatment | What to verify |
|---|---|---|
| Water through the arch | Civil Ceremony · 10 | The lower opening should trigger as reliably as the balcony. |
| Air through the arch | Upstairs Reception · 30 | One base per pass. Ordinary jumps elsewhere still use normal tricks. |
| Guitar alone with rider out of frame | Solo Finish · 40 | Retain only if the guitar and this mode exist in the active project. |
| Biscuit’s nose inside the center square and visible | Top Billing · add 20 once | Use projected nose position and a visibility check at the flash. No points through a wall. |
| Top Billing with held lean at the flash | Add another 10 once | A clean airborne dog shot is worth 60. A centered dog alone with lean can earn 30 without a rider base. Use the actual lean state independently of pickup cooldown. |

Compare against the local score table before enabling. Keep separate bests for solo and companion photo categories. No repeat currency for identical re-entry. A bird in frame can earn an album caption. No points for a scripted bird. If there is no working capture path yet, log frame truth and defer the album UI.

**Len’s payoff.** On the first qualifying return, he opens his wallet. Let the player pin a favorite to replace the soggy print. He smooths it out with his thumb. On the next visit the chosen picture is still there. If the dog stayed at the dock, Len adjusts his own bow tie and slides the old print back in. He can offer the same photo outing later. Save the choice by print ID. A late-season challenge can ask for the harder timing without locking away the companion.

## Default rider · The gift and the finds

**Approved by King Made · 2026-12-16** · [Latest decision](../../Records/CR-016/decisions.md) · [Suit and glasses](../../Art/Concept/build-07/rider-front.png)

Rae receives one excellent plain black technical wetsuit. The rider can finish a storm having found nothing, or wearing a small history of Palmetto Key. Use the existing playable for her identity and movement. Retire the deep lunge in the earlier chase study.

![Signed Palmetto 05 jersey with optional green pack](../../Art/Concept/build-07/palmetto-05.png)

### One rider, three moments

| Moment | What you see | What the player does |
|---|---|---|
| 01 · The gift | Sleek, full length black surf suit, bare feet, tied-back hair. She runs a thumb along a bonded seam. | Start with free control on the pier in the suit. No shades or accessories yet. Biscuit is the first interactive character. |
| 02 · The shades | A palm tree and a floodlit fence reflected in a single outrageous pink, gold and orange lens. Acid-yellow speckled brow, pink temples. | Spot a glint in the fence by the flooded ball field. Approach on the water and use the existing pickup action. The rider can put them on during the next straight. |
| 03 · The jersey | A signed ivory Palmetto jersey with mint pinstripes, pink right sleeve, mint left sleeve, yellow trim and the flamingo patch. Keep the outlined pink 05 clear of any paw mark. The black sleeves and legs remain visible. | See a framed team photo hanging crooked beside the snack window. The matching shirt is about to wash out through a gap in the fence. Choose a line to recover it. Keep the signed front intact. |

The ball field and snack window are proposed staging. If the current map lacks a diamond, use the fence, glass display and flooded benches outside the gym. Both finds work in either order, independently of the dog. A separate optional find in a flooded waterfront home is a green belt bag with fine patterned canvas and gold hardware. It sits slightly forward on Rae’s left hip. It adds no cargo slots. Use a cleared textile for production.

### Oh for Five

Biscuit spent one night as Palmetto’s ball dog. He chased down five foul balls. He brought back zero. June scored the night “oh for five.” Len found all five planting petunias. The team signed a full-size 05 jersey for the clubhouse. That’s the shirt Rae saves.

The number also matches [Biscuit’s original casting sheet](../../Art/Concept/characters/05-biscuit.png). Keep the team autographs below the digits. No paw print.

**Optional staging.** Leave a scorebook open at the snack window and let five mud-stained baseballs peek out of Len’s flower bed. If June spots the shirt near Biscuit, she can say, “Found all five. We're still working on ‘bring it here.’” No lore screen, quest requirement or bonus.

### Why bother saving the shirt?

The shirt in the photograph is the **same shirt**. Let the player recognize a crooked row of autographs and a stitched patch from the image. On recovery, let the material shed water to reveal those details. A short press at rest shows the signature side. On a later visit June recognizes the jersey after a landing, touches her stopwatch and quietly says, “I had that whole team on one bus.” Play it once if the line fits the current story. A later chapel print can show Biscuit blocking the signatures. No lore card or extra cutscene.

**Let a miss create another line.** The jersey snags at a second reachable point downstream. If missed again, return it to the bench the next time the block loads. It cannot vanish permanently, expire with a timer or collide with the prop basket. Never take the shirt from a player who has already saved it. Biscuit may cue the find with an ear turn, but his scoop handles only ordinary small pickups. A player may save a keepsake without putting it on.

### Wardrobe rules for Codex

- **Gift.** Add one idempotent grant at the transition to playable control. While the cutscene is pending, on skip or when upgrading an older save, use that same grant. Retain the existing avatar and earned gear. Never sell the base suit, make it loot, or require a scene file to start a ride. The prepared opening should not be an invented cutscene.
- **Discover.** Use the current pickup and wardrobe services. Assign stable item IDs to the glasses, jersey and optional bag. A discovery changes ownership exactly once. The first wear prompt is optional. Apply it at rest or on a safe straight. Never interrupt an input sequence. A declined item stays available in the wardrobe.
- **Remember.** Persist owned items separately from equipped slots. Save the outfit and skin state with each real photo. An earlier print keeps the outfit from that moment. No extra score, jump power, speed, pickup reach, steering, hitbox or traction changes from clothing. Keep solo ownership local to each player.
- **Protect the ride.** Use head, torso and waist attachments on the existing skeleton. Keep the face and hair visible in the fitted garment. The glasses sit behind the ears with a low-profile retainer. Secure the jersey across both shoulders and simulate only its loose hem. Freeze cloth on a reset. Keep hardware outside the arms and off the tow lines.
- **Test.** Take both items in reverse order. Miss and recover the shirt. Pick it up solo, skip wearing it and reload. Try all eight combinations of glasses, jersey and bag. Check the shutter before and after a change and compare the same inputs against the unadorned ride at speed.

### Material and likeness lock

**The entire wetsuit is black.** Black collar, black cuffs, black zipper and pull, black seams and black side panels. No stripes, piping in another color, colored trim, branding or printed graphics. Shape comes from slim anatomically cut panels, black-on-black changes in roughness, a fine rib texture and flush bonded edges. Wet highlights respond to the scene. Keep the outline thin even over the shoulders. Distinguish the rider against an indigo storm using reflected light on the wet shoulders and spray against the lower leg. Keep the albedo neutral.

Use a tall, boxy, one-piece mirrored baseball shield with a rimless lower edge. Place the bright color on the **found glasses**. Use original temples, no eyewear branding. The lightweight team shirt carries its own vintage color and sleeve trim. Apply the lettering, abstract autographs and number to the jersey mesh alone. Keep the jersey, glasses and bag independently removable. Verify the 50+ mph chase view, a turn across glare, a wipeout and a quiet conversation. The eyes should feel alive in the close-up with the shades off.

**The default rider is the existing white woman.** Capture the actual Build 6 face and body before sculpting. Preserve her proportions, identity, age, complexion, hair color and build. The images guide material fidelity and performance. The original project is the likeness reference.


### Spend the detail where you play

1. **Rear chase view first.** Model the separation of skull, tied hair, nape, collar and shoulders. Shape the scapulae, deltoids, elbows, back of knee and ankle so the loaded side reads in silhouette. Build compression folds at the waist, real cuff thickness, panel seams and a functional closure. Anchor the shoulder seams and limit the travel of the jersey hem. Keep the main back design clear.
2. **Hair moves as one wet mass.** Tie the roots to the skull. Use a small number of broad overlapping clumps, a damped ponytail chain, limited twist, a collision proxy for the collar and two controlled temple wisps. Use velocity and lateral acceleration, clamp travel through a wipeout, and settle after one rebound. Reset the simulation on teleport. Check a pause, an abrupt 180 and spray against bright water for shimmer, stretching or loose spaghetti strands.
3. **Face in the story camera.** Preserve the skull, jaw and feature spacing. Sculpt upper and lower lids with actual thickness, a tear line, brow planes, nostril wings, lip corners and a soft asymmetrical cheek crease. Establish expression with gaze, lids and jaw before adding pores. Use restrained skin scatter and varied roughness at brow, temples and cheeks. Keep wet highlights localized. Subdue the eye whites and maintain a single believable catchlight. Avoid painted-on eyeliner, a fixed grin and exaggerated brows.
4. **Wet materials.** The black panel textures catch different amounts of light. The jersey absorbs water. The mesh takes on extra weight at the hem. Use a shared wetness signal with distinct material responses. Show the faded autographs and repaired placket in closer shots. Preserve the barefoot grip from the approved chase if consistent with Build 6.
5. **Put her weight on the deck.** Lock each bare foot to authored board contacts during a carve. Drive hips across the rail, compress the inside knee and rotate shoulders toward the exit. Reach toward the water only when the line would put her hand there. For a grab release only the required contacts and replant before the landing. On recovery let her blink water out and shake the ponytail once while input returns. Her gaze should find the next line, then occasionally check Biscuit on a straight.
6. **Protect the familiar ride.** Retain skeleton, board contacts, collision shape, animation timing, hit windows and movement tuning. Share the same face from gameplay through story close-ups. Preserve slots for future swaps of hair, features, gear and clothes. Avoid building six avatars to solve this one pass.

### Review in motion

Use matched before and after clips at normal chase distance, under the motel eaves, through rain, during a deep turn and at the flash. Then inspect a close still and a 64-pixel silhouette. Approve the change only if the player recognizes the same person, sees the weight shift in a one-second clip and can see the next gap past her hair. Keep the title splash on the storm environment, white wordmark and Big Float. No rider or dog portrait on the splash.

## Story entries · Catch them at work

The joke should land when you realize what someone is doing. Len and Biscuit wear the same bow tie. Kip is studying the line you just took. The announcer listening quietly to his headphones makes his next call matter.

### Replace the portrait treatment

- Inventory the story IDs, current portraits, meshes, props and voice triggers in the original game. Map each to an existing character. Preserve any newer approved casting or dialogue. Log unknowns for review. Never replace the default rider with an unselected casting-sheet option.
- For a story opened deliberately at rest, load a 2–3 second loop of the actual character at their location. Start with the prop already moving. Let the eyes follow the result. Leave a beat before the first line. Use an eye-height three-quarter composition and a moderate lens. Enough room for hands, a hint of weather and a large subtitle safe area. Keep action and story controls available on frame one.
- During riding, retain player camera and steering. In-world gestures, audio and captions are enough. On repeat encounters go straight to the new state. Offer skip, reduced motion and a still rendered from the same rig if a low-end device cannot run the scene. Keep high-contrast story text on a quiet surface. No comic mugshots, oversized teeth or full-screen cut on a jump.
- Save one small reaction state per job so people respond to what the rider did. Ground expressions in a blink, shift of balance or a hand working a prop. Match the current rain and time of day. Give a silent prop beat room alongside the score. Keep the Eye quiet.

![Len, June and Frankie](../../Art/Concept/build-07/first-stories.png)

![Kip, Jo and Paz](../../Art/Concept/build-07/shop-and-rival.png)

![Walt, Nia, Kit and Sol](../../Art/Concept/build-07/local-stories.png)

### Casting and performance list

| Person and reference | Model features that must survive | First beat and return beat |
|---|---|---|
| Len Henderson · 60 · A | Broad woven gardener’s brim, gray moustache, olive waistcoat, work boots, red bow tie | He blots a rain spot off a wallet print. On return, he smooths the player’s chosen photo into its place. |
| June Henderson · 62 · C | Strong build, silver bob, uniform, stopwatch, pencil and scoring board | Thumb freezes over the watch until the landing. She turns a page to the rider’s previous best before recording the new one. |
| Frankie Vale · 68 · C | Two white fans of hair, low readers, purple shell, microphone and weather map | He lifts one headphone at the sound of a tow line going taut. Later he moves a pin on the map to follow the drifting bird. |
| Kip · 22 · A | Precise side part, white polo, gold-rim shades and tailored vest, gold Franchise | He lifts his shades to study the last wake. After a good pass he traces the route on a damp brochure. Keep his wake predictable in the first ride. |
| Jo Bell · 32 · A study, open | Faded cap, salt-lightened hair, zinc on the nose, repaired board | She sights along the rail at eye level. After a clean balcony pass she dates her second signature beside the scuff. |
| Paz Vega · 40 · C | Worn cap, work shirt, tied coveralls, shop towel, spoon in the tool drawer | She tests a fitting with a spoon. When the rider returns she snaps the tow release once and checks for play. |
| Walt Reed · 69 · C | Floppy sun hat, readers, long apron, small cash box with a level | He steadies the box as a wake rolls through the bait cut. On a clean run he takes both hands away. |
| Nia Brooks · 36 · A study, open | Patterned red headwrap, hoops, teal diner uniform, long reach | She gauges a landing from the porch while rescuing a slice from a gull. On return the missing wedge becomes her score. |
| Kit Lane · 46 · B | Broad shoulders, copper forelock, burgundy stage coat and double-neck guitar | He tunes the second neck under the awning. Later two delayed notes answer the shutter. Use the player's recovered instrument state. |
| Sol Das · 52 · B | Balding, gray beard, station headphones, yellow shell and an ice bucket aerial | He adjusts the aerial by a few millimetres. On return, he holds the antenna still as the station clears. |

**Production sequence.** Build one shared expression and wetness setup, with individual heads, hair, silhouettes, age details, workwear and hand-to-prop contacts. Start with Len because his performance closes the dog loop. Test him next to the rider in the original lighting. Then apply the approved treatment to the other existing story entries. Keep Jo and Nia’s casting provisional. Load only the current story’s close-up assets. At normal play distance simplify facial geometry, tiny hardware and hair cards while preserving silhouettes. The concept panels are visual references. They should never appear as replacement portrait cards.

## Build order · First playable proof

### Before changing code

Start from the original tested Build 6 and preserve its working tree. Confirm the correct playable project and target Build 7. Record its branch, commit, launch command, engine, story list, map, save version and local changes. Respect ongoing work and repository instructions. Run it once. Save a small before reel showing start, basket pickup, tow on/off, both arch routes, hard turn, wipeout, one story and the rider. Locate the real water, board, inventory, score, input, save and camera owners. Use the current framework and assets. If this workspace only contains docs or the old shell, stop there and report the missing project.

### Checkpoint zero · Verify the handoff

Take a read-only inventory against the approved Build 6. Record which items below are present, partial or missing. Preserve mechanics already working. Stage the black suit, local finds and title assets behind the existing cosmetic selection, then test one save migration. Keep the playable branch separate from asset maintenance. Leave the future opening cinematic to King Made.

### Four playable checkpoints

| Checkpoint | Change | Play it before continuing |
|---|---|---|
| 1 · One key | Baseline solo sweep, Biscuit first encounter, seat and one side assist. Add voluntary leave/rejoin. | Start from a fresh profile. Ride with him, collect one deliberate near miss, go solo, collect it normally on reset. Verify both paths before adding story rewards. |
| 2 · One print | Actual shutter outcome, landing reveal and Len's two reactions. Add the rider's chase pass and Len’s story loop in a separate art change. | Make a lower print, try the balcony, choose a photo. Reload to see it in Len's wallet. Compare identical before and after clips of the rider. |
| 3 · One gust | Big Float drift and safe lane first. Then the side link, weather load and release. Use the test preset to repeat one wind change. | Run without the dog and with him. Intentionally aim at the tight cut, attempt a late release and ride away. Release must never detach the normal rig. |
| 4 · One connected run | Combine the three proofs, re-check the solo route and apply the tested story treatment across available characters. | A new player can decline both features, or take both, without an explanation. Record a normal run and one spontaneous retry. Make the next original-project playable available for local testing. |

**Determinism.** Keep the simulation on the project’s existing numerical contract. Run identical inputs and compare tick hashes in supported targets. Until parity holds, isolate the new tow and wake in local free ride.

**Scope guard.** Keep separate switches for companion, bird drift, bird pull and story visuals. Keep basic rider geometry and materials reversible. Start the float as a distant landmark in the first checkpoint if a safe asset exists. Defer extra unlocks, a new finale, full customization, a second economy and elaborate vinyl simulation. No factory refactor required for this proof.

### Contracts to fit to the live project

- **Input.** Preserve both the Default and Skate layouts, remappable keyboard/controller actions, grab, jump, flick and boost. Use the local interact and release verbs. If still applicable, show Y for context and B for release. Avoid stealing A, X, LB or the right stick. At a dock choose passenger or banking from one explicit prompt. When attached, release the bird before another tow. Consume each button edge once.
- **Ownership.** Reuse one ordered simulation. Sample weather, predict paths, process input, integrate board and both tethers together, sweep pickups, resolve story/photo events, then publish presentation. Follow real project ordering where it already exists. Use stable IDs and a seeded clock. Rendering, voice, particles and animation cannot award points, apply forces or duplicate pickups.
- **Records.** Save encounter seen, deliberate companion preference, pending safe rejoin, active basket ID, stable float ID and drift state, collected item IDs, print ID, best in each category and Len's selection. Restore relationships only if valid. Clear transient scoop, button edges and unsafe links on reload. Old saves keep progress and can meet Biscuit at the next dock without an intro replay. Do not rewrite a production save to run a test.
- **Instrumentation.** In a local debug trace capture tick, event, rider, basket, target ID, near-miss offset, assist side and result, cargo delta, wind, tether tension, velocity either side of release, safe-release reason, shutter result and return attempt. No personal data or server analytics. Record the build and seed with each trace.
- **Budget.** Compare frame time and hitches with the baseline in the busiest rain and both rigs active. Use existing platform targets, measure CPU, GPU and memory on the original machine. Pool spray and cue effects. Update the distant bird cheaply. Preload the active story actor, stream out after exit and avoid synchronous image writes during a landing.

### Playtest the fun before scaling

Give five fresh players the board with the same general instruction, “Ride wherever you want.” Observe privately for three minutes without teaching the dog, then load the same short gust setup. Ask what they think the dog did, what made the line tighten and which line they want to try next. Record the first voluntary repeat before suggesting anything.

| Proposed signal | If it falls short |
|---|---|
| Four of five identify Biscuit as optional and take or decline him without stopping to ask. | Fix the staging, gaze and prompt. Never lock the throttle to force attention. |
| Three of five deliberately use a second near-miss assist and can describe how. | Change timing or move the first pair of keys. Avoid enlarging the pickup radius first. |
| Four of five can release the bird intentionally after one attempt. Three of five try a different release on their own. | Make the wind reversal clearer, open the exit and simplify line length. Remove the extra input if it feels like work. |
| At least three voluntarily repeat a route for a better photo, pickup or landing. | Ask which moment was worth replaying. Shorten the return leg or strengthen the landing and photo reaction before adding rewards. |
| Everyone can finish solo, recognize the rider and exit story entry instantly. No one loses a passenger, gets trapped or duplicates a reward. | Treat any regression as a blocker. Disable the offending part until the same case passes. |

These are proposed small-session decision rules. There are no Build 7 test results in this packet. A fun surprise worth pursuing is a player heading back toward the motel to get Biscuit and a three-story flamingo in the same picture without being asked.

## Field notes · Source material

The owner specified the gift, black suit, found gear including the glasses, early Biscuit invitation, basket assist and more grounded character work. King Made approved the rider sheets including the signed Palmetto jersey. The exact locations, dialogue, durations and interaction tuning remain proposals. The key art preserves an earlier orange tube and wardrobe. For Build 7 the passenger recess belongs in the collection basket. The black suit is the rider’s base.

- [Original key art](../../Art/Concept/box-art/README.md) · [White master](../../Art/Brand/README.md) · [Icon](../../Art/Concept/icons/README.md).
- [Cast](../../Art/Concept/characters/README.md) · [Equipment](../../Art/Concept/props/README.md) · [District](../../Art/Concept/locations/README.md) · [First print](../../Art/Concept/cold-open/README.md).
- [Approved canon on main](../HURRICANE-PARTY-Canon.md) · [Draft 03 proposals](https://github.com/kingmadellc/hurricaneparty/pull/5) · [Build 3 feedback](../../PLAYTEST-FEEDBACK-BUILD-3-2026-12-15.md) · [Build 2 feedback](../../PLAYTEST-FEEDBACK-BUILD-2-2026-12-14.md).
- [Source register](../../Records/CR-015/assets.md) · [Ride checks](Ride-checks.csv).

Build 6 was the baseline for Build 7. Use the real running game to settle map, controller, timing and save details. These illustrations are AI-generated visual studies. They do not establish model completion or engine performance.
