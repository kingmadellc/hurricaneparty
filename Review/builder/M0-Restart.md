# Factory Zero · Windows handoff

12 December 2026 · [Decisions](../../DECISIONS.md) · [Plan](../../Design/Plan.md) · [First Print](../../Design/First-Print.md)

**Next evidence needed** — a configured Windows development machine. The last smoke check ran without explicit install paths. It could not find the compiler or Xbox CLI on PATH. An unset path and a missing installation look the same to this check. Check the existing installation before considering a download.

## What actually ran

| Work | Evidence | Count |
|---|---|---|
| Original product batch | [Builder report](M0.md) describes three local attempts. The hosted [first attempt](https://github.com/kingmadellc/hurricaneparty/actions/runs/49006453780) failed and the [second](https://github.com/kingmadellc/hurricaneparty/actions/runs/49006590660) passed. | 3 local + 2 hosted = 5 of 5 |
| Automatic run on merge of PR #2 | [Run 49007110265](https://github.com/kingmadellc/hurricaneparty/actions/runs/49007110265) on `0e760fe` ran the evaluator again. The original report predates this run. | 1 more, 6 known product attempts in all |
| [M0-004](https://github.com/kingmadellc/hurricaneparty/blob/62fbe46c428168dfc3e31f9b5c20abc8f97ad043/Factory/cards/M0-004.json) under D005 | [Builder](https://github.com/kingmadellc/hurricaneparty/blob/62fbe46c428168dfc3e31f9b5c20abc8f97ad043/Review/builder/M0-004.md) ran the suite, [independent reviewer](https://github.com/kingmadellc/hurricaneparty/blob/62fbe46c428168dfc3e31f9b5c20abc8f97ad043/Review/reviewer/M0-004.md) reproduced it with 12 probes, then the builder checked both targets on Windows. | 3 of 3 factory sessions, zero coordinator runs |
| Development workflow | [Latest checkout](https://github.com/kingmadellc/hurricaneparty/actions/runs/49020568014) verified `7663697`. All five Development jobs checked only the revision. | 0 evaluations |

The extra job passed 8 tests. All 240 ticks matched the [reference digest](../../Factory/reference.sha256), and the Blender marker, LOD and collision each measured 1 m on every axis. The scorecard returned no holdout verdict and no promotion. The [independent recheck](../reviewer/Recheck.md) covered two regressions only.

**Stop remains in place.** D005 allowed at most five additional attempts at zero additional spend. Three were used by M0-004. At most two remain under that ceiling before accounting for any other activity. The automatic run predates the recorded continuation. Keep it visible as an overrun. The weekly factory limit is exhausted. The product limit still applies and shared metering is missing. Reconcile private runs and the overrun with the owner before any new reservation. No spare credit is assumed.

The [fixture workflow](../../.github/workflows/fixture.yml) runs on qualifying pushes to `main` and `factory/zero`. All eleven drafts touch `Factory/`, including the creative cards. The [local coordinator](../../Factory/run.py) cannot stop a hosted job. Its [database](../../Factory/runner.py) is local to the state directory. Before merging qualifying changes, count the automatic run in the same budget and demonstrate that an exhausted or stopped batch cannot dispatch. Leave the existing stop state intact.

## Windows checklist for the next authorized session

Use a private, disposable Windows checkout. The diagnostic is in [draft #3](https://github.com/kingmadellc/hurricaneparty/pull/3) at `62fbe46c428168dfc3e31f9b5c20abc8f97ad043`. It is absent from the reviewed main revision. Use that exact source for inventory only. Keep SDKs, paths, output files and account details off GitHub.

1. Start Visual Studio Developer PowerShell with the Windows C++ toolchain enabled. Check that Python 3.11+, Git, Git LFS, `cl.exe` and the `xbox` command resolve locally. A standard terminal may miss the compiler. To get a separate checkout, use the commands below from a private parent directory with a free `hp-inventory` folder name. Stop if the clone fails.

```powershell
git clone --depth 1 --single-branch --branch factory/m0-004-preflight https://github.com/kingmadellc/hurricaneparty.git hp-inventory
if ($LASTEXITCODE -ne 0) { throw 'Checkout failed' }
Set-Location -LiteralPath ./hp-inventory
git rev-parse HEAD
git status --porcelain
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

## Scope of this review

Compared the main and preflight trees, actions history, job output and 11 draft file lists. The three shared paths were exactly the two logs and the asset ledger. The Linux workspace exposed Python 3.12, g++ 14, Git LFS and Blender 4.3.2. The preflight, its tests and the project descriptor matched all three SHA-256 values in the independent report. No validation session, new fixture job, Unreal build, rendered capture or controller test was performed here. Private session history, Windows configuration and actual compute costs remain unverified.
