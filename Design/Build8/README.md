# Build 8 · Rae in motion

**Start with the original Build 7 under playtest on the Alienware.** Follow the [owner’s Build 7 feedback](../../PLAYTEST-FEEDBACK-BUILD-7-2026-12-16.md). **Rae is the only selectable rider for Build 8.** Hide alternate rider selection while retaining gear swapping. Preserve alternate assets and saved IDs. Resolve an older selection to Rae for this session without overwriting its stored ID. Keep the board response, camera, game rules and existing saves intact. Deliver a separate Windows candidate and a matched gameplay comparison for King Made.

## Start here on the build PC

1. Read the instructions in the playable project. Take a separate checkout of `kingmadellc/hurricaneparty` main for these references and tools. Record its commit and run `python Distribution/build8.py inputs` there. Never pull the public shell into the working game.
2. Follow the launch shortcut to the real Build 7 executable. Trace the spawned rider, model, animation, material slots, camera, LOD and export or generation steps to the source that built it. Record the actual game revision or a reproducible source snapshot digest including uncommitted work. Preserve the original installation, branch, saves and local edits. Work in a private copy.
3. Record a short reproducible ride in Build 7 before editing. If the game or its source cannot be identified, report the missing path or revision and stop. A replacement prototype, stand-in rig or illustration cannot establish the baseline.
4. Apply the [CR-017 prompt](../Build7/Animation/Blender-Prompt.txt) and [movement study](../Build7/Animation/Riding-Study.md) to that runtime. The playtest narrows the prompt’s scope. Finish Rae first, verify Biscuit and existing NPCs in context and defer all other playable model work. Follow the real asset pipeline, including any procedural or baked renderer. Rebuild, package and test from a clean extraction.

## What the player should see

| Moment | Direction and source | Reject the candidate if |
|---|---|---|
| Starting dock | Preserve adult Rae’s existing identity as a white woman. Refine her face, tied-back wet hair, fingers and bare feet. The gifted technical wetsuit has black seams and hardware. Use only the first two panels of [suit and shield](../../Art/Concept/build-07/rider-front.png). The owner is handling the opening film separately. | A new game starts in the full outfit, the suit has bright trim, or a clothing layer replaces Rae. |
| First choice | [Biscuit A](../../Art/Concept/characters/05-biscuit.png) is the first interactive character. Cream French bulldog, dark patch, red bow tie. A glance and paw tap lead into the optional hop to the orange seat in the collection basket. Show his weight shift on a close pickup. Test a solo departure too. | He rides as cargo, floats in a separate tube, appears twice, forces a stop or comes after another encounter. |
| Finds | The loud mirrored shield, signed jersey and optional bag are independently wearable finds. [CR-016](../../Records/CR-016/decisions.md) and the [approved 05 sheet](../../Art/Concept/build-07/palmetto-05.png) govern the jersey and bag. Ivory, mint pinstripes, pink right sleeve, mint left, yellow trim, flamingo patch. Outlined pink 05, autographs below, no paw. Forest green patterned bag with gold hardware slightly forward on **her left** hip. Use an original cleared textile. | The pack is centered, the number is obscured at speed, a copied brand pattern appears, or an accessory clips the thigh in a deep turn. |
| Chase view | Both feet supported in board space. Compress through ankles, knees and hips, turn through the torso, look toward the line, let the arms balance asymmetrically. Show release, impact and recovery. Test both edges, high speed, jump and tow release. | A leg splits away, a knee flips, a foot slides under load, the jersey hides the stance, or steering lags behind the input. |
| Story close-up | Keep the existing NPC models. Use their own props, eye lines and a short action on entry. Use the [first](../../Art/Concept/build-07/first-stories.png), [local](../../Art/Concept/build-07/local-stories.png) and [shop](../../Art/Concept/build-07/shop-and-rival.png) sheets for acting cues. Keep unresolved casting open. | A generic posed portrait replaces the in-world character, or face, rig or costume changes across a cut. |

The [live canon](../HURRICANE-PARTY-Canon.md) carries “Oh for Five” and the town’s runaway flamingo. Preserve the independent side tow and wind reversal where present. Keep any missing mechanics explicit in the results. Use the [prior guide](../Build7/Guide.md) for encounter details. Earlier milestone scopes, archives, alternate costumes and key art remain history. Keep the [white master](../../Art/Brand/White/HP-White-transparent.png) and [B3](../../Art/Concept/icons/B3.png) unchanged.

## Other Build 7 feedback

Work through these after the default rider. Keep each change independently testable. Report what made the package and what remains. Exact staging and tuning below are implementation suggestions.

| Request | Test in the same sandbox |
|---|---|
| A town under water | Run a route past a stilt house with stairs vanishing below the surface, a sidewalk or curb and a partially flooded playground. Check the waterline, route clearance and collision. Enter through a landing where safe. |
| Obvious rescues | Show an actionable signal and distinct gesture on a stranded neighbor beside a bystander, readable without color. Clear the signal on pickup, completion and reload. Only eligible people offer rescue. |
| Varied search items | Choose reachable placements for required finds per run. Retain the chosen locations across reload, record the seed for replay and check multiple seeds for variety, duplicates and stranded objectives. Preserve authored introductions and earned items. |
| Optional time trial | Test an opt-in menu mode for finding items and moving people against a countdown. Leave it off by default. Verify timeout, restart and return to normal free play with progress intact. Keep this experiment separate from the storm clock. |

The [water study](../../SEA-OF-THIEVES-WATER-STUDY.md) is research. Leave changes to the water simulation and [multiplayer](../../MULTIPLAYER-VISION-2026-12-15.md) for separate decisions.

## Private comparison

Make the change easy to see. Supply a **disposable test profile or repeatable in-game route** with all three finds equipped. Also test a fresh start and a copy of an existing save. Never grant gear to the owner's real save. Compare the same starting mark, speed, weather, camera and input sequence. Show at least 10–15 seconds of riding in each package, including a turn on each edge and a landing. Add a close shot of the face, jersey, hip and Biscuit, plus the CR-017 diagnostics. Report performance changes and any defects.

Keep the ZIP, captures and local review outside both repositories. Use Python 3.11+ from the public checkout. Set `$zipPath` to the clean Windows ZIP, `$build7Revision` and `$sourceRevision` to the distinct game source hashes, `$runtimeModel` to the loaded rider's identifier, and `$beforeClip` and `$afterClip` to the two private gameplay video paths.

```powershell
python Distribution/build8.py prepare $zipPath --baseline $build7Revision --revision $sourceRevision --model $runtimeModel --before $beforeClip --after $afterClip
if ($LASTEXITCODE -ne 0) { throw 'Comparison setup failed.' }
```

Review the footage and the extracted game. Change each corresponding `checks` value in the adjacent `<zip>.build8.json` from `false` to `true` only after observing the result. Leave unresolved checks false and report what failed.

| Check | Evidence |
|---|---|
| `actual_playable` | Launch path, source, selected rider and active runtime model verified in both packages. |
| `wardrobe` | Fresh suit and complete found outfit shown in game, including the clear 05 and left hip. |
| `stance_and_landing` | Loaded feet, both turns, jump, recovery and high-speed camera reviewed in motion. |
| `cast_and_biscuit` | Story transition, first encounter, basket assist and solo choice verified. |
| `handling_and_saves` | Rae only in the menu, gear swaps intact, unchanged handling and progress, safe reload of a copied alternate-rider save. |
| `matched_cameras` | Baseline and candidate clips reproduce the same ride from the gameplay camera. |
| `clean_launch` | Clean extraction launches the correct candidate and reaches controllable play. |

```powershell
python Distribution/build8.py check $zipPath --revision $sourceRevision
if ($LASTEXITCODE -ne 0) { throw 'Build 8 review incomplete.' }
```

The check detects changed files and incomplete declarations. It cannot judge footage. Show the two clips and exact launch path to King Made for playtest review. A changed candidate needs a fresh comparison in its own output folder. Use the [private distribution procedure](../../Distribution/README.md) only when authorized to publish.

## Maintaining this handoff

The [input list](inputs.json) pins file contents and roles. If a choice changes, record the superseding decision, update affected live guidance, update the corresponding reference and digest, and run the PR tests together. Retain original records. A merge records direction. Only a tested game package can demonstrate delivery.
