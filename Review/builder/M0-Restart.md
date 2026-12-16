# Factory Zero · Windows handoff

> **Historical record.** Snapshot of the engineering fixture and early Windows checks. Build 7 is now in private playtest. Do not switch an active playable checkout to these old commits or take the old attempt counts as current authorization.

2026-12-12 · [Decisions](../../DECISIONS.md) · [Plan](../../Design/Plan.md) · [First Print](../../Design/Archive/M0-005-First-Print.md)

**Next evidence needed** — a configured Windows development machine. The last smoke check ran without explicit install paths. It could not find the compiler or Xbox CLI on PATH. An unset path and a missing installation look the same to this check. Check the existing installation before considering a download.

## 2026-12-13 · After repository hygiene

The [OPS-001 merge](https://github.com/kingmadellc/hurricaneparty/pull/18) triggered [another successful fixture evaluation](https://github.com/kingmadellc/hurricaneparty/actions/runs/49196543705) on `3aa0e69`. Together with the three reported local attempts and three earlier hosted runs, this brings the known product count to **at least seven**. The [Development run](https://github.com/kingmadellc/hurricaneparty/actions/runs/49196543676) checked the revision only. Reconcile private activity and both automatic runs before authorizing another attempt. The Windows inventory below stays pinned to the reviewed source as branches change.

The [creative index](../../Design/Creative-Index.md) records the latest selections. The owner chose [CR-013-A-05](https://github.com/kingmadellc/hurricaneparty/pull/17), the white master, after the original shortlist. Keep that artwork private. The [earlier choices](#2026-12-12--what-carries-forward) below describe the original handoff.

## 2026-12-12 · Original run history

| Work | Evidence | Count |
|---|---|---|
| Original product batch | [Builder report](M0.md) describes three local attempts. The hosted [first attempt](https://github.com/kingmadellc/hurricaneparty/actions/runs/49006453780) failed and the [second](https://github.com/kingmadellc/hurricaneparty/actions/runs/49006590660) passed. | 3 local + 2 hosted = 5 of 5 |
| Automatic run on merge of PR #2 | [Run 49007110265](https://github.com/kingmadellc/hurricaneparty/actions/runs/49007110265) on `0e760fe` ran the evaluator again. The original report predates this run. | 1 more, 6 known product attempts in all |
| [M0-004](https://github.com/kingmadellc/hurricaneparty/blob/62fbe46c428168dfc3e31f9b5c20abc8f97ad043/Factory/cards/M0-004.json) under D005 | [Builder](https://github.com/kingmadellc/hurricaneparty/blob/62fbe46c428168dfc3e31f9b5c20abc8f97ad043/Review/builder/M0-004.md) ran the suite, [independent reviewer](https://github.com/kingmadellc/hurricaneparty/blob/62fbe46c428168dfc3e31f9b5c20abc8f97ad043/Review/reviewer/M0-004.md) reproduced it with 12 probes, then the builder checked both targets on Windows. | 3 of 3 factory sessions, zero coordinator runs |
| Development workflow | [Latest checkout](https://github.com/kingmadellc/hurricaneparty/actions/runs/49020568014) verified `7663697`. All five Development jobs checked only the revision. | 0 evaluations |

The extra job passed 8 tests. All 240 ticks matched the [reference digest](../../Factory/reference.sha256), and the Blender marker, LOD and collision each measured 1 m on every axis. The scorecard returned no holdout verdict and no promotion. The [independent recheck](../reviewer/Recheck.md) covered two regressions only.

**Stop remains in place.** D005 allowed at most five additional attempts at zero additional spend. Three were used by M0-004. The original estimate of two remaining attempts excluded subsequent activity. The automatic run predates the recorded continuation. Keep it visible as an overrun. The weekly factory limit is exhausted. The product limit still applies and shared metering is missing. Reconcile private runs and the overrun with the owner before any new reservation. No spare credit is assumed.

The [fixture workflow](../../.github/workflows/fixture.yml) runs on qualifying pushes to `main` and `factory/zero`. All eleven drafts reviewed on 2026-12-12 touch `Factory/`, including the creative cards. The [local coordinator](../../Factory/run.py) cannot stop a hosted job. Its [database](../../Factory/runner.py) is local to the state directory. Before merging qualifying changes, count the automatic run in the same budget and demonstrate that an exhausted or stopped batch cannot dispatch. Leave the existing stop state intact.

## Windows checklist for the next authorized session

Use a private, disposable Windows checkout. The diagnostic is in [draft #3](https://github.com/kingmadellc/hurricaneparty/pull/3) at `62fbe46c428168dfc3e31f9b5c20abc8f97ad043`. It is absent from the reviewed main revision. Use that exact source for inventory only. Keep SDKs, paths, output files and account details off GitHub.

1. Start Visual Studio Developer PowerShell with the Windows C++ toolchain enabled. Check that Python 3.11+, Git, Git LFS, `cl.exe` and the `xbox` command resolve locally. A standard terminal may miss the compiler. To get a separate checkout, use the commands below from a private parent directory with a free `hp-inventory` folder name. Stop if the clone fails.

```powershell
$reviewed = "62fbe46c428168dfc3e31f9b5c20abc8f97ad043"
git clone --no-checkout --single-branch --branch factory/m0-004-preflight https://github.com/kingmadellc/hurricaneparty.git hp-inventory
if ($LASTEXITCODE -ne 0) { throw 'Checkout failed' }
Set-Location -LiteralPath ./hp-inventory -ErrorAction Stop
git switch --detach $reviewed
if ($LASTEXITCODE -ne 0) { throw 'Reviewed commit unavailable' }
$revision = git rev-parse HEAD
if ($LASTEXITCODE -ne 0 -or $revision -ne $reviewed) { throw 'Unexpected revision' }
$changes = git status --porcelain
if ($LASTEXITCODE -ne 0 -or $changes) { throw 'Cannot confirm a clean checkout' }
$revision
```

2. Stop on a different revision, local changes or a missing diagnostic. Set the following process variables privately. Supply full file paths for both headers. Leave an unknown value unset and record the missing marker.

| Variable | Expected value |
|---|---|
| `HP_UE_ROOT` | Folder containing `Engine`. Check `Engine/Build/Build.version` for major 5 and minor 8, and `Engine/Binaries/Win64/UnrealEditor.exe`. |
| `HP_WINDOWS_HEADER` | Full path to the active SDK’s `Windows.h` |
| `HP_GDK_HEADER` | Full path to the authorized GDK’s `XGameRuntime.h` |

3. Only after the owner reconciles the budget and authorizes the next check, run the [documented diagnostic](https://github.com/kingmadellc/hurricaneparty/blob/62fbe46c428168dfc3e31f9b5c20abc8f97ad043/README.md) once from that clean checkout.

```powershell
python -B Factory/preflight.py --target windows
$LASTEXITCODE
```

| Result | Next decision |
|---|---|
| 1 | Record the false Windows markers. Check shell setup for `cl.exe` and `xbox`, header paths for `sdk` and `gdk`, the engine folder for `editor` and `ue58`, and the descriptor for `project`. Stop before another attempt. |
| 2 or invalid output | Check command usage, interpreter and revision. Discard partial results. |
| 0 with valid JSON | The selected markers exist. Retain the private report. Empty files can satisfy several checks, so a real build still needs separate verification. |

**Return only** the source revision, exit code, false Windows marker names and which variables were configured as yes/no. Keep the three private values local. The first Xbox CLI invocation, when authorized, is `xbox --skill`. The owner handles sign-in. Use installed help for one documented read-only JSON query and keep its output private.

## Evidence still needed before board work

| Owner | What closes the gap |
|---|---|
| Build lead | Confirm plugin IDs for Water and Niagara, generate the UE 5.8 project, build `HurricanePartyEditor` and `HurricaneParty` without warnings, verify local MCP and produce a GDK PC package on an authorized worker. |
| Art and simulation leads | Import the metre marker in UE within 1 mm, check pivot, normals, collision and LOD. Compare capsule and rising water against reference within 5 cm. Check ten identical input replays, rendered parity, corrupted input rejection and [frame timings](../../Design/Plan.md). |
| Factory engineer and independent custodian | Prove shared reservations, cancellation and remote stop across local and hosted work, isolate holdout evidence, then demonstrate reviewed promotion, interrupted promotion and rollback with the last verified artifact intact. |
| Owner and independent reviewer | Resolve the MindQuests and standalone optimizer source gaps by authorized source, documented equivalence or explicit exception. Recheck the [reuse map](../../Design/Reuse-Map.md) and [factory](../../Factory/FACTORY.md), review target evidence and explicitly release the stop before M1. |

## Scope of the original review

Compared the main and preflight trees, actions history, job output and 11 draft file lists. The three shared paths were exactly the two logs and the asset ledger. The Linux workspace exposed Python 3.12, g++ 14, Git LFS and Blender 4.3.2. The preflight, its tests and the project descriptor matched all three SHA-256 values in the independent report. No validation session, new fixture job, Unreal build, rendered capture or controller test was performed here. Private session history, Windows configuration and actual compute costs remain unverified.

## 2026-12-12 · What carries forward

[D005 and D006](../../DECISIONS.md) are copied from [the preflight ledger](https://github.com/kingmadellc/hurricaneparty/blob/62fbe46c428168dfc3e31f9b5c20abc8f97ad043/DECISIONS.md). Each source below points to the reviewed revision. Later choices within a draft supersede older studies for the same subject. Creative selections set direction only. [Canon 02](../../Design/HURRICANE-PARTY-Canon.md) and the [engineering plan](../../Design/Plan.md) remain the approved baseline.

| Draft | Recorded direction | Still open at that revision |
|---|---|---|
| [#3](https://github.com/kingmadellc/hurricaneparty/pull/3) · [M0-004](https://github.com/kingmadellc/hurricaneparty/blob/62fbe46c428168dfc3e31f9b5c20abc8f97ad043/Review/builder/M0-004.md) | Publish the inventory diagnostic in draft. Its independent review covers manual inventory only. | [Windows and factory evidence](#windows-checklist-for-the-next-authorized-session), budget review and any merge. |
| [#4](https://github.com/kingmadellc/hurricaneparty/pull/4) · [CR-000](https://github.com/kingmadellc/hurricaneparty/blob/83e0d2cc9852258b5f46bff2e89786f5bd78dae6/Creative/Preamble.md) | Parallel creative pre-production. Later drafts explored the chapel, Biscuit, Frankie and the Eye. | The later drafts cover the initial choice of subject. |
| [#5](https://github.com/kingmadellc/hurricaneparty/pull/5) · [CR-001](https://github.com/kingmadellc/hurricaneparty/blob/2c4a362fbd9c213640c94bb502ce0c0ebb9498f2/Design/Canon-03-Changes.md) | R2–R6 and R8–R11 accepted for writing. Keep the chapel, Kip’s useful wake, the four phases and the couch challenge. | Draft 03 approval, merchant, ending, badge and any draft 02 material to restore. |
| [#6](https://github.com/kingmadellc/hurricaneparty/pull/6) · [CR-002](https://github.com/kingmadellc/hurricaneparty/blob/2dc8a7989ea19a94fb2c0e7747e876f03f4c2b9f/Design/Art-Direction.md) | D lighting, B surface wear, A waves. E-surf board with a second battery hidden beneath a continuous deck. | Check the Eye tower, right-edge boat, foam and flag reversal before adopting M4 targets. |
| [#7](https://github.com/kingmadellc/hurricaneparty/pull/7) · [CR-003](https://github.com/kingmadellc/hurricaneparty/blob/c2f7a5edf41232ad5c4ee25c5c7bc1c3382bac29/Art/Concept/characters/README.md) | Frankie C, Kip A, June C, Len A, Paz C, Walt C, Kit B, Sol B. Biscuit A is the cream French bulldog from the four-breed round, with the dark eye patch and red bow. | Revised Jo, Nia and starting rider. Sheet 13 letters refer to bows. |
| [#8](https://github.com/kingmadellc/hurricaneparty/pull/8) · [CR-004](https://github.com/kingmadellc/hurricaneparty/blob/98548ce62d33749032a944af63d7f5e85753ded7/Art/Concept/locations/README.md) | Storm Aerial B. Pier to canals, southern diner loop, ridge finish. Prototype the Pink Flamingo stairs and chapel exit, Walt’s bait shop cut and the gym ramp. | Measure sightlines, landings and clearance in the engine. |
| [#9](https://github.com/kingmadellc/hurricaneparty/pull/9) · [CR-005](https://github.com/kingmadellc/hurricaneparty/blob/489fb6784c99eacfdf0dce263ef1fe11e3bb9369/Art/Concept/props/README.md) | Twin Fin C, all six shop finishes and all three compact solo tubes. Franchise C, Big Float B, String Bag B and Home Court A. | Unlock timing, sizing and physical handling. Keep handling consistent across finishes. |
| [#10](https://github.com/kingmadellc/hurricaneparty/pull/10) · [CR-008](https://github.com/kingmadellc/hurricaneparty/blob/54d3812b7325464e1727e386fcfee45220a154d0/Design/Audio-Direction.md) | 120 Frankie calls and three original all-clear sketches prepared. Keep five seconds clear between ignition and rumble. | Delivery, signature and priority table reads with footage. |
| [#11](https://github.com/kingmadellc/hurricaneparty/pull/11) · [CR-006](https://github.com/kingmadellc/hurricaneparty/blob/862f62f916045ddc7fc9dc5b31a896d4081f708e/Art/Concept/box-art/README.md) | Composition A revised to chase Kit’s amber, parallel-neck guitar on the wave. Keep the bell, arch, coral vest, dark sleeves, olive bottoms and Biscuit in tow. | Concept only. No store or shipping approval. |
| [#12](https://github.com/kingmadellc/hurricaneparty/pull/12) · [CR-009](https://github.com/kingmadellc/hurricaneparty/blob/86e035204b760291a65f6e1168b227b7682090a1/Art/Concept/cold-open/README.md) | Revised visual approved. Kip’s wake reaches the foot of a rain-wet luggage ramp. No upstairs waterfall. Use the current wardrobe. | [First Print](../../Design/Archive/M0-005-First-Print.md) is the working M1 proposal. Geometry and fun still need a controller test. |
| [#13](https://github.com/kingmadellc/hurricaneparty/pull/13) · [CR-007](https://github.com/kingmadellc/hurricaneparty/blob/881ca09e8b88b435ba7e01fcb65db18c104aadea/Art/Concept/brand/README.md) | Six title treatments and eight sets of local identities prepared. | Lead title, one sign per row and separate trademark and similarity review before public use. |

**Equipment detail from [CR-005](https://github.com/kingmadellc/hurricaneparty/blob/489fb6784c99eacfdf0dce263ef1fe11e3bb9369/DECISIONS.md).** Use 05 C, 09 C, 10 B, 11 B, 12 B and 13 C across their full sheets. The six additional loads are 01 soda, 02 shade, 03 transmitter, 06 topiary, 08 Love Birds and 12 photo booth. Keep the other six in reserve.

**Keep the prototype small.** In draft 03 a missed promise leads to a favor. The current M3 plan puts style points at risk. Resolve this difference and passenger rules explicitly before changing the plan. The six-storm story, album, second boat and expanded economy remain outside the first minute.

### Original shortlist

These were recommendations on 2026-12-12. The owner subsequently selected the white master in CR-013-A-05. The title row below is historical.

| Decision | Suggested first choice | What to check |
|---|---|---|
| [Merchant, ending and badge](https://github.com/kingmadellc/hurricaneparty/blob/2c4a362fbd9c213640c94bb502ce0c0ebb9498f2/Design/HURRICANE-PARTY-Canon.md) | Jo A · Honest to a fault. Ending A · Room for One More. Remy Rook A. | Jo waxing around the balcony scratch remembers the ride. Len and Biscuit finally share a frame on the easy line. Try “Rook” in a close finish. |
| [Jo](https://github.com/kingmadellc/hurricaneparty/blob/c2f7a5edf41232ad5c4ee25c5c7bc1c3382bac29/Art/Concept/characters/06-jo.png), [Nia](https://github.com/kingmadellc/hurricaneparty/blob/c2f7a5edf41232ad5c4ee25c5c7bc1c3382bac29/Art/Concept/characters/09-nia.png) and [rider](https://github.com/kingmadellc/hurricaneparty/blob/c2f7a5edf41232ad5c4ee25c5c7bc1c3382bac29/Art/Concept/characters/12-riders.png) | Jo B · Glassing bay. Nia A · Breakfast referee. Rider A · Express wedding. | Jo’s palm on a repair tells us who built the board. Nia’s long reach helps the scoring pose read. Keep the rider’s framing gesture and apply the latest wardrobe. |
| [Frankie](https://github.com/kingmadellc/hurricaneparty/blob/54d3812b7325464e1727e386fcfee45220a154d0/Design/Table-Read.md) and [Kit](https://github.com/kingmadellc/hurricaneparty/blob/54d3812b7325464e1727e386fcfee45220a154d0/Art/Concept/audio/b-side-entrance.wav) | A dry, matter-of-fact delivery, softer with Len. B · Side Entrance for Kit’s six notes. | Listen for room to anticipate the reply. Hold the 20 priority reads until matching footage exists. |
| [Title](https://github.com/kingmadellc/hurricaneparty/blob/881ca09e8b88b435ba7e01fcb65db18c104aadea/Art/Concept/brand/in-frame-proof.png) | C · Storm Pop. Compare A · Vacancy at tile size. | Keep the lettering clear of the guitar and bell. Check the [small-size proof](https://github.com/kingmadellc/hurricaneparty/blob/881ca09e8b88b435ba7e01fcb65db18c104aadea/Art/Concept/brand/title-test-proof.png) separately. |

**[Town signs](https://github.com/kingmadellc/hurricaneparty/blob/881ca09e8b88b435ba7e01fcb65db18c104aadea/Art/Concept/brand/sign-test-proof.png) · proposed comparison.** Try 01 B broadcast ripples, 02 B fan, 03 B heart, 04 D shaped deck, 05 A pie, 06 A shrimp, 07 B vacant perch and 08 C bell. Use the heart as the chapel landmark. Keep the launch identity on ground signage only. All eight choices and clearance checks remain open.
