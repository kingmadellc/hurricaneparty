# Private Windows builds

**Run on the machine that has the original playable.** The public game repository contains instructions and art. Keep the Windows ZIP, private source, credentials and release links off public branches. The publisher is a local post-build step. It has no access to another PC.

## Codex handoff

Locate the original Hurricane Party project on this PC. Preserve local changes. Inventory existing launch-tested Windows packages, starting with Build 6. Use the original source revision or a reproducible hash of the source snapshot for each. Never label a different prototype or this public engineering shell as a playable. If the original revision cannot be established, report the gap.

For each package, use an isolated output folder. Check that it contains only the game files and required runtime dependencies. Exclude logs, saves, crash dumps, private keys, environment files, editor caches, source and personal data. Create a ZIP of the complete output outside the checkout. **Launch the game from a clean extraction and reach gameplay.** Inspect the archive and record the exact internal path to the launcher, with forward slashes. Stop on a failed smoke test.

## One-time setup

Use Python 3.11 or newer and GitHub CLI authenticated on github.com as the repository owner. Check the current login first. If the dedicated repository is absent, use the owner-authorized creation command once. An account that lacks creation rights must stop at this point.

```powershell
gh api user --jq .login
gh repo view kingmadellc/hurricaneparty-builds --json nameWithOwner,visibility
# Only if missing, as kingmadellc
gh repo create kingmadellc/hurricaneparty-builds --private --add-readme
```

Check that the owner, name and private visibility are correct. No public fallback is allowed. Keep the private repository private and restrict write access to trusted publishers.

## Post-build step

Set these PowerShell variables from the verified package and actual game revision. Run from the checkout containing this tool. The first command only tests the local ZIP and prints its SHA-256. The second explicitly requests upload.

```powershell
$inputs = @($zipPath, '--entry', $entryInZip, '--build', $buildNumber, '--revision', $sourceRevision)
python Distribution/publish.py @inputs
if ($LASTEXITCODE -ne 0) { throw 'Local checks failed.' }
python Distribution/publish.py @inputs --publish
if ($LASTEXITCODE -ne 0) { throw 'Private publication failed.' }
```

Use a positive build number and the source commit or source snapshot digest in hexadecimal. Starting with the next successful build, call the same step from the local packaging process after launch verification. Keep a failed build or unverified archive out of the upload step. Record the returned link in the private playtest log.

The publisher checks the destination, creates a new draft identified by build, revision and ZIP digest, downloads the draft assets and verifies the full SHA-256 before releasing. It does not replace an existing release. If a previous run stopped, inspect the draft and tag before retrying. Large ZIPs use numbered parts below the individual asset size limit. Allow free space for two full copies in the temporary directory.

## On the second PC

Sign in to the same private repository. Open Releases and download the attached Windows ZIP plus SHA256SUMS.txt. Skip GitHub's generated source-code archives. For multipart builds, download all numbered parts to one folder and use 7-Zip's Combine files action on .001 to restore the ZIP. Verify with Get-FileHash -Algorithm SHA256, extract everything and launch the same file. Confirm the expected build number with the build PC offline. Verify anonymous access is denied. A passing local simulation alone cannot certify these steps.

## Tests

Run `python -m unittest discover -s Distribution` for offline checks using temporary fixtures and a simulated GitHub CLI. They never upload a file.
