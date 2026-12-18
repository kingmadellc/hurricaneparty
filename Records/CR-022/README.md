2026-12-17 · CR-022 · Add the Mae and Finley pre-render gate to the cutscene roadmap

[Roadmap](../../Design/AAA-Cutscenes-and-Multi-Region-Roadmap.md) · [CR-021 plan](https://github.com/kingmadellc/hurricaneparty/pull/33) · [Decisions](decisions.md) · [PR](https://github.com/kingmadellc/hurricaneparty/pulls?q=is%3Apr+CR-022+in%3Atitle)

Adds a pre-render character lock to the AAA cutscene roadmap so an agent opening the Phase 0 opener PoC, shots `CS01_S06` through `CS01_S07`, sees the Mae, Finley, and Cora dependency before rendering. The selected artifact is that callout in [the roadmap](../../Design/AAA-Cutscenes-and-Multi-Region-Roadmap.md). It is a gate on proposed CR-021 direction. It is not clearance to rename, remodel, render, or record final VO.

## Evidence

- `Design/AAA-Cutscenes-and-Multi-Region-Roadmap.md` gains `### Pre-Render Character Lock (CR-021 Dependency)` immediately before Phase 0, with a pointer from the opener shot table and from the top of the file.
- The lock names three CR-021 steps. Step 0 renames Pelican Cut's angler from `Mae` to Cora in `fleet.h`, `locals.inl`, `lettering.inl`, `wardrobe.h`, `outskirts.inl`, `waterfront.inl`, and `README.md`. The protagonist rename is `Rae` to Mae in `cs01_opener_shotlist.json`, Blender rig exports, and UI strings. The dog rename and remodel is `Biscuit` to Finley, a silver-grey Labrador, including `biscuit.inl` to `finley.inl` and the Blender masters.
- `Design/Cinematics/cs01_opener_shotlist.json` is unchanged. Live canon, the Build 8 handoff, and the frozen historical ledgers are unchanged.
- `python3 -m unittest discover -s .github/scripts` is the local convention check for this text-only change.

## Gaps

- CR-021 ([PR #33](https://github.com/kingmadellc/hurricaneparty/pull/33)) is still open. `Design/World-Polish-Region-Unlocks-and-Rename-Plan.md` is not on main until that PR merges. This record does not approve that plan.
- Live canon and the locked shot list still name the rider Rae and the dog Biscuit. This filing does not rename them.
- The seven Build 10 files named in Step 0 are private-track sources. This public shell does not contain them, so the collision count is CR-021's claim and is not re-verified here.
- Direction is recorded. Nothing here authorizes a render, a final VO session, an account, a spend, a publish, or a game edit.
