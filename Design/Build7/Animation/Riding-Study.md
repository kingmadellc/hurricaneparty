# Hurricane Party  /  How Rae carries speed

**Movement study for the original playable.** This is an analysis of coaching material, published landing research and the supplied chase illustration. It is not a motion capture or a comparison against a live game file. The real game camera and rider are the reference for implementation.

## Diagnose the image before touching the rig

In the supplied illustration the front knee approaches the ribs, the trailing leg extends out of frame and the rear hand reaches low. The photo crop removes the rear support point. The apparent pose could sell an instant of extreme compression or a recovery. Held as a fast glide, it leaves little room for the rider to absorb another bump. The picture cannot tell us which joint or animation control caused it. A single drawing cannot establish a bug in the game.

Film the same two seconds from the chase camera, side, overhead and along the nose. Hide spray for one diagnostic. Overlay a line between the heels, a pelvis marker and the chest facing direction. Check the following in order.

| Observation | First comparison | Action if confirmed |
|---|---|---|
| Only the chase view looks wrong | Camera offset, pitch, horizontal field of view, near clipping and speed zoom | Keep the original camera as baseline. Test a separate small camera adjustment before moving bones. |
| The original gameplay pose is good but Blender looks unlike Rae | Loaded LOD, bind/rest pose, transforms, material graph, textures, lighting and lens | Match the same frame unlit, then under the same light. Fix the first differing stage. |
| A Blender character is cubes, capsules or unrelated geometry | File provenance, object names and export target | Locate the actual source. A validation fixture cannot become Rae by adding detail. |
| All views show a split stance | Measure pad separation, leg lengths and hip height in a single unit system | Rule out import scale, then test both knees flexing over closer actual support points. |
| Feet behave in a still but drift on bank | Board-local markers before and after IK and postprocessing | Find the layer applying world or board motion twice. Track heel and ball independently. |
| The imported animation differs from the Blender viewport | Skin weights, joint limits, constraints, baked transforms, drivers and root extraction | Compare rest, one extreme pose and three transition frames at each export stage. |
| The unlit silhouettes match but the game looks flat | Texture coordinate set, normal orientation, scalar color space, missing shaders, wetness, hair opacity and light | Reuse the actual engine material instances. Preview shaders do not reproduce the final engine automatically. |

## What transfers between sports

| Riding condition | Source of load | What a player should see | What to keep separate |
|---|---|---|---|
| Surfboard on a wave | Wave face, gravity and changing rail pressure | Eyes seek the exit, shoulders open, the lower body compresses and then extends through the turn | No fixed hand anchor. Feet can reposition when unloaded. |
| Bound wakeboard behind a boat | Water edge and sustained line tension through the handle | A progressive edge, handle and hip relationship, a deliberate rise through the lip, soft absorption into the landing | Bindings and a hand tow create forces missing from Rae’s free ride. A full lean away from an imaginary boat reads wrong. |
| Strapless electric board | Propulsion through the board and water reaction at the hull | A small forward brace under drive, subtly aft pressure under lift-off, a quieter head and a long controlled arc | No paddling or permanent wakeboard pull. Separate foot movement from accidental slide. |
| Rae towing a basket | Drag through the stern fitting | A small adjustment as the line comes taut, then balance returns | Keep the rider’s arms available. Cargo strain does not freeze the shoulders. |
| Giant flamingo pulls Rae | Delayed off-axis load at the board's side fitting | Glance toward the changing line, load the opposing side through the hips, unwind after release | The bird and basket use separate lines. Preserve existing momentum and steering. |

## Establish a board-space pose

Mark nose, tail, pad boundaries, the board's working surface and each ankle projection. Define flexion from a straight knee as zero. Find the lead foot in the running project. Right-forward is goofy and left-forward is regular. Build both anatomically if supported. Keep the jersey’s right sleeve pink, left sleeve mint and the pack on the left when mirroring actions.

Begin near a comfortable athletic stance slightly wider than shoulders. Turn the front toes modestly toward the nose and the rear foot closer to transverse. Tune angles to the model and available grip area. Check that knees travel with the foot directions without forced inward collapse. A rear knee can aim subtly toward the nose through hip rotation. Let both ankles articulate. Keep the chest long and weight available to either leg. In trim the pelvis sits between the supported feet along the length of the deck. During a carve, the lateral line of support follows the turn and external load. A static vertical test is misleading under acceleration.

The supplied illustration shows the back of the jersey. The player reads intent from the separation of neck and shoulders, lean of the number, changing distance between belt and knees, direction of fingers and the relationship between both ankles and the board. Preserve these clues in the smallest LOD. Use a dry silhouette review before adding rain or motion blur.

## Shot and action study

| Beat | Legs and board | Spine, gaze and hands | Common error |
|---|---|---|---|
| Ready and idle | Soft knee bend, small ankle changes with water | Chin up, shoulders loose, settle after one breath | Repeating whole-body bounce |
| Acceleration | Compress a little and move pressure forward as thrust arrives | Head stays on the line, rear arm responds slightly later | Moving the torso back with the kick |
| Fast trim | Feet stay quiet while legs absorb irregular noise | Chest inclines slightly, relaxed bent elbows at different heights | Permanent squat or spread-eagle arms |
| Lift throttle | Ease pressure aft and soften both knees | Hands settle as the nose settles | Pitching over the nose or playing drive in reverse |
| Toe-side entry | Lower, pressure through the balls of the feet, hips move into the curve | Eyes lead and the trailing hand can guide the turn | Folding at the waist while pelvis hangs behind |
| Toe-side apex | Keep bend available in both legs while the rail holds | Near hand can skim low only in a deliberate deep carve | Every turn gets a hand drag |
| Change of rail | Rise enough to unload and cross the deck smoothly | Look toward the next exit before the end of the first arc | Reset to a still standing pose between turns |
| Heel-side apex | Knees flex and hips settle toward the heels | Open the leading shoulder and arm into the less visible exit | Mirrored toe-side pose with the head still facing the old line |
| Short chop | Ankles react before hips bottom out | Head stays much calmer than the board | Camera, ponytail and torso all move on the same frame |
| Load for wake | Set the line, compress through hips and knees | Look beyond the crest | Losing the edge early or crouching for an entire approach |
| Lip | Extend while support is still available, leave knees compliant | Keep arms balanced and avoid swinging them as artificial thrust | Extension begins after the board is airborne |
| Flight | Track the physical board and match the intended landing plane | Spot the landing, tuck only as the move requires | Legs magnetically tow a separated strapless board |
| Touchdown | Land over the usable board center, allow lead ankle dorsiflexion | Chest stays organized over support | Knee lock or hitting maximum squat before contact |
| Absorb and recover | Flex into the load and extend into the next line | Small delayed response in arms, wet hair and hem | One-frame impact or immediate neutral pop |
| Grab and grind | Transfer load to the actual remaining contact points | Reach a real target with independent hands. Let eyes find the exit | Identical hand gesture for all board sizes |
| Tether and release | Respond to actual line pull and slack at the rail fitting | Head anticipates the flag reversal, then returns to travel | Recoil creates a speed boost or drops the dog basket |
| Loss and recovery | Release the appropriate foot and hand constraints before separation | Brace, orient, recover once there is support | Hyperextended IK chain dragging the board through the rider |

## Timing worksheet for the local animator

Use the following as a 10-second rehearsal at 30 fps. The frame numbers are authoring examples. Do not run this as a canned clip over a player's controls. Anchor gameplay to contact, load and player input. Rehearse both lead feet if the playable supports them.

| Frames | Event | What to freeze |
|---|---|---|
| 1–34 | Trim, brace, drive | Compare belt and ankle positions at 1, 12 and 23. |
| 35–47 | One piece of chop | Compare the vertical movement of head and deck at 40. |
| 48–85 | Toe edge into release | View at 55, 68 and 85. Start the next glance before the board levels. |
| 86–123 | Heel edge and recovery | At 105 check the lead shoulder opening and the rear leg under load. |
| 124–148 | Approach, compress, extend | Compare preload at 140 and release from the lip at 148. |
| 149–172 | Air and contact | Check the sightline at 160 and available knee travel at 172. |
| 173–194 | Absorb and ride away | Contrast peak compression at 176 with touchdown. Recover progressively. |
| 195–240 | Off-axis pull and release | The line loads before 214 and releases at 224. No pose-driven boost. |
| 241–300 | Ease off and settle | Compare pressure shift at 250 with the first drive. |

Use identical input for both runs. Compare the same camera, weather, speed, zoom and outfit at full speed and quarter speed. A useful first test is whether another person can identify the next turn and the moment the board lands with the HUD, audio and spray turned off. Record reviewer observations separately from contact measurements.

## Sources and limits

1. [Barefoot Surf, The Proper Surfing Stance](https://tutorials.barefootsurftravel.com/articles/proper-surfing-stance/) covers stance width, mobility and looking through turns. Its cues are coaching guidance, not universal anatomical limits.
2. [Barefoot Surf, How To Do a Proper Bottom Turn](https://tutorials.barefootsurftravel.com/articles/proper-bottom-turn/) distinguishes frontside compression, release and opening the leading side on a backside turn. Surf frontside and backside describe facing the wave. Use toe and heel edge for the motorized flat-water rig.
3. [Awake Boards, Full Speed](https://www.youtube.com/watch?v=DVnsvgo5w2A), [Carving](https://www.youtube.com/watch?v=7_iY6kEAq0A) and [Strapless Carving](https://www.youtube.com/watch?v=GwaOok92SPw) provide powered-board cues for acceleration, slowing, gaze, rail transfer and foot freedom. The manufacturer's full-speed lesson discusses straps. Rae’s unbound high speeds are a fictional game condition.
4. [USA Water Ski & Wake Sports, Learn to Wakeboard](https://www.sacstateaquaticcenter.com/sites/main/files/file-attachments/learntowakeboard.pdf?1571357968) covers line handling, edge loading, takeoff and shock absorption. [Shaun Murray, How to Unlock Your Toeside Jumps](https://www.youtube.com/watch?v=9oI-ka69zmo) explains leaning against line tension and connecting the handle to the hip.
5. [Forsyth and colleagues, 2018](https://doi.org/10.1111/sms.13055) identified associations between successful professional frontside aerial landings, centering over the board and dorsiflexion of the lead ankle. Those observations do not prescribe an exact angle for an electric board.
6. Blender documentation for [IK constraints](https://docs.blender.org/manual/en/latest/animation/constraints/tracking/ik_solver.html), [Armature deformation](https://docs.blender.org/manual/en/latest/modeling/modifiers/deform/armature.html) and [Bake Action](https://docs.blender.org/manual/en/latest/editors/nla/editing/strip.html#bake-action). Use the installed Blender version's exporter and the project's actual skinning mode.
7. [Build 7 guide](https://github.com/kingmadellc/hurricaneparty/blob/main/Design/Build7/Guide.md) and [CR-016](https://github.com/kingmadellc/hurricaneparty/tree/main/Records/CR-016) establish the fictional tow, character and wardrobe requirements. No game model, game telemetry or Alienware Blender file was available for this study.
