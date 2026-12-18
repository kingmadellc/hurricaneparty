2026-12-18 · CR-023 · File the Build 12 commerce system study and Build 13 redesign

[Study](../../Design/Build-13-Commerce-System-Study.md) · [Interactive study page](https://cursor.com/canvas/store-4f43aa89-856b-45e7-95c9-b0be76362f89/71995b78-0390-4ed9-8235-eaa63a983a0f) · [Decisions](decisions.md) · [PR](https://github.com/kingmadellc/hurricaneparty/pulls?q=is%3Apr+CR-023+in%3Atitle)

The owner asked for a commerce system analysis and recommended improvements after the Build 12 playtest, where the in-game commerce felt weird and broken, text based, and confusing, and a new town seemed to start with things it should not have. The selected artifact is the study itself, filed in full. It is proposed Build 13 direction. It is not clearance to change the playable, publish a build, or spend.

## Evidence

- `Design/Build-13-Commerce-System-Study.md` is the study. It maps commerce across the counter, crew market, and locker menus, diagnoses why a fresh town owns cosmetics it should not, audits economy sources against sinks, and proposes a card-grid shop with LOCKED, BUY, OWNED, and EQUIPPED states.
- The study finds that `kitOwned` in `wardrobe.h` treats vest colors 0 through 5 as owned on every town, that all tops, leggings, eyewear, piercings, and both base outfits are free, and that imported earlier towns and settings carry gear, credits, and the closet into Build 12 silently.
- The study recommends that only the starter outfit is owned on a fresh profile, with existing saves grandfathered, one card-grid shop with clear ownership badges, cosmetics priced in credits, and a one-time notice with a fresh-start option when an earlier town is imported.
- The only edits to the study text are one added line linking the interactive study page and the removal of a local working-folder path. This commit is Markdown only. No binary, `.blend`, secret, or game source is included.
- `python3 -m unittest discover -s .github/scripts` is the local convention check for this text-only change.

## Gaps

- Owner review of the study remains the gate before any implementation. No shop, price, ownership rule, or save migration is cleared.
- This public shell has no `FirstPrint` sources. The Build 12 file and line citations in the study describe the private playable track and are recorded as the study's claims, not re-verified here.
- The interactive study page is hosted outside this repository. Its availability is not controlled by this filing.
- Live canon, the Build 8 handoff, and earlier records are unchanged. This filing does not supersede them.
- The record is CR-023 because CR-022 is reserved by open [PR #34](https://github.com/kingmadellc/hurricaneparty/pull/34).
- Factory Zero still gates game changes in this public shell. Direction is recorded. Nothing here authorizes an account, a spend, a publish, or a game edit.
