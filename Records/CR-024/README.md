2026-12-18 · CR-024 · File the Build 12 NPC hands, faces, and character detail study

[Study](../../Design/Build-13-Character-Hands-Faces-Overhaul.md) · [Interactive study page](https://cursor.com/canvas/store-4f43aa89-856b-45e7-95c9-b0be76362f89/e2a3ec4b-83e5-4d84-84a5-23ae14cd004c) · [Decisions](decisions.md) · [PR](https://github.com/kingmadellc/hurricaneparty/pulls?q=is%3Apr+CR-024+in%3Atitle)

The owner asked for an investigation of how to improve the NPC hands, a plan to raise character detail, and further face work, after the Build 12 playtest found NPC hands colliding with held props or looking like they were missing fingers, faces looking creepy, and characters drifting from their reference images. The selected artifact is the study itself, filed in full. It is proposed Build 13 direction. It is not clearance to remodel a character, change the playable, publish a build, or spend.

## Evidence

- `Design/Build-13-Character-Hands-Faces-Overhaul.md` is the study. Part 1 audits NPC hands and held props, the face and skin pipelines, and per-character alignment with the reference images. Part 2 proposes four tracks, a unified five-finger hand with prop-grip sockets, face, eye, and skin realism, per-character reference alignment, and an automated visual QA gate. Part 3 lays out a four-phase Build 13 roadmap.
- The study traces the hand defects to the `limb()` builder used by town NPCs, which has no handedness, and to held props centered on the hand with no grip clearance. It traces the face look to a split head pipeline, where only Mae, Len, and June use the sculpted head, and to cavity darkening, large pupils, and rigid gaze.
- The only edits to the study text are one added line linking the interactive study page and the removal of a local working-folder path. This commit is Markdown only. No binary, `.blend`, concept image, secret, or game source is included.
- `python3 -m unittest discover -s .github/scripts` is the local convention check for this text-only change.

## Gaps

- Owner review of the study remains the gate before any implementation. No hand rig, face shader, head sculpt, or character change is cleared.
- This public shell has no `FirstPrint` sources. The Build 12 file and line citations in the study describe the private playable track and are recorded as the study's claims, not re-verified here.
- The study proposes giving Mae light strawberry blonde hair. The dual cast of Rae with Biscuit and Mae with Finley is proposed separately in the Build 13 gameplay polish plan. Live canon still names the rider Rae and the dog Biscuit, and this filing does not rename them.
- The interactive study page is hosted outside this repository. Its availability is not controlled by this filing.
- Live canon, the Build 8 handoff, the character reference sheets, and earlier records are unchanged.
- Factory Zero still gates game changes in this public shell. Direction is recorded. Nothing here authorizes an account, a spend, a publish, or a game edit.
