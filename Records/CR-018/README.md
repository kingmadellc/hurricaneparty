2026-12-17 · CR-018 · Lock the AAA cutscene roadmap and the opener shot list

[Roadmap](../../Design/AAA-Cutscenes-and-Multi-Region-Roadmap.md) · [Shot list](../../Design/Cinematics/cs01_opener_shotlist.json) · [Step 2 reader](../../Design/Cinematics/README.md) · [Decisions](decisions.md) · [Assets](assets.md) · [PR](https://github.com/kingmadellc/hurricaneparty/pulls?q=is%3Apr+CR-018+in%3Atitle)

Matt approved the AAA cutscenes and multi-region roadmap and asked for it in this repository, then for Step 1: the production shot list for the 52-second opener, locked before any 3D tool opens.

## Evidence

- `Design/AAA-Cutscenes-and-Multi-Region-Roadmap.md` records the approved plan with `[In Canon]`, `[In Canon · private track]`, and `[Proposed]` on each claim.
- `Design/Cinematics/cs01_opener_shotlist.json` locks seven shots, 1920×1080, 60 fps, 52.0 s, 3,120 inclusive frames.
- Frame ranges meet end to end: 420 + 480 + 480 + 660 + 480 + 360 + 240 = 3120. Shot 4's five beats sum to 660 frames. Shots 6 and 7 are the Phase 0 picture, 600 frames, 10.0 s.
- `python3 -m json.tool` accepts the shot list. The frame check in `Design/Cinematics/README.md` is the repeatable test.
- No `.blend`, video, bitmap, or private rig is in the commit. `Rae-10.blend` is named and stays on MattAW.

## Gaps

- Live canon and the Build 7 pier-start rule are unchanged. The 80 ms match-cut into `Ride::reset()` tick 0 needs a later owner decision before that guide moves.
- Biscuit barks on the pier in shot 6. The optional in-play meeting after a skip is unresolved.
- `cs02` through `cs07` have reserved ids and duration 0. Regions 4 and 5, the D3D11 seam, and the 164 BPM stem stay proposed.
- This public shell has no `FirstPrint` sources. The "no video decoder" premise is the approved plan's description of the private playable.
- Direction is recorded. Nothing here is a clearance to publish a frame, spend money, or open a 3D scene in CI.
