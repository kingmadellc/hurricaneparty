# CR-017 · Character animation handoff

> **[Build 8](../../Build8/README.md) targets the real Build 7 rider.** Preserve the tested build. Never start again from an old baseline.

Run this in the local project that launches the current playable Hurricane Party build. Keep the active build, local edits and saves intact. If the public repository is a separate checkout, read these files from its main branch without switching the playable project to it.

**Start with [Blender-Prompt.txt](Blender-Prompt.txt).** Follow the full prompt with the [riding study](Riding-Study.md) beside it. Use the [approved Palmetto 05 sheet](../../../Art/Concept/build-07/palmetto-05.png) for wardrobe and the [Build 7 guide](../Guide.md) for character behavior.

1. **Identify Rae.** Trace the running game to its player renderer, actual mesh or procedural model, animation inputs, board and camera. Record the build and a repeatable baseline ride. If the real asset is unavailable, report the missing dependency. Never substitute a mannequin or the export fixture.
2. **Fix the ride first.** Check the original in-game pose against the imported pose before changing the source. Correct Rae’s stance, turns and landings on a reversible working copy. Preserve handling and character identity.
3. **Check the cast.** For Build 8, keep Rae as the only selectable rider. Verify existing NPCs and Biscuit in context. Defer alternate playable models. Biscuit needs his own quadruped controls.
4. **Show the result.** Compare the same ride from the same gameplay camera before and after. Keep footage and editable files private. Report changed assets, test results and rollback instructions.

The [costume decision](../../../Records/CR-016/README.md) covers the jersey and left-hip pack. The illustrated bag pattern still needs rights review. The timing examples in the study are starting points for the animator.
