# Private Windows builds

**Run on the machine that has the original playable.** The public game repository contains instructions and art. Keep the Windows ZIP, private source, credentials and release links off public branches. The publisher is a local post-build step. It has no access to another PC.

## Codex handoff

Give the Codex session on the build PC this instruction.

> Follow the Build 8 handoff on kingmadellc/hurricaneparty main using the original Build 7 playable. Verify the character changes in the packaged game before private upload.

Read the guide and run these scripts from a separate checkout of main if the original working tree has local changes. Keep that checkout separate from the playable source and its revision.

Locate the original Hurricane Party project on this PC. Preserve local changes. Preserve the Build 7 baseline and inventory existing launch-tested Windows packages. Use the original source revision or a reproducible hash of the source snapshot for each. Never label a different prototype or this public engineering shell as a playable. If the original revision cannot be established, report the gap.

For each package, use an isolated output folder. Check that it contains only the game files and required runtime dependencies. Exclude logs, saves, crash dumps, private keys, environment files, editor caches, source and personal data. Create a ZIP of the complete output outside the checkout. **Launch the game from a clean extraction and reach gameplay.** Inspect the archive and record the exact internal path to the launcher, with forward slashes. Stop on a failed smoke test.

## One-time setup

Install Python 3.11 or newer and GitHub CLI on both PCs. On the build PC, sign in to github.com as the repository owner. Run this command from the root of the checkout containing this guide.

```powershell
python Distribution/builds.py setup
if ($LASTEXITCODE -ne 0) { throw 'Private setup failed.' }
```

Setup checks the signed-in owner, repository name and private visibility. Only a 404 on the repository lookup triggers a private creation attempt. The first run may print that 404 before the success message. Setup leaves an existing repository unchanged. If GitHub denies access, stop and check the owner's GitHub CLI permissions. Keep the repository private and restrict write access to trusted publishers.

## Build 8 only

Run the [private comparison procedure](../Design/Build8/README.md#private-comparison) before using `--publish` for Build 8. Keep the JSON review and gameplay clips outside both the ZIP and Git. The publisher checks them locally and sends only the package parts and checksum. Local integrity checks remain available without the comparison. Other build numbers follow the existing process.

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

Sign in with GitHub CLI using an account with read access to the private repository. From the root of a checkout containing this guide, run the following once Build 8 has been published. Substitute 7 to retrieve the previous build if it was published.

```powershell
python Distribution/builds.py get 8
```

The command selects a published Windows release for that build, joins any numbered parts and checks the ZIP against the release tag and full SHA-256. If there are multiple matches, add `--tag` followed by the exact tag from the publisher's link. Drafts and prereleases are excluded.

The verified ZIP goes to `$HOME\Downloads`. To change the folder, add `--output` followed by an unused directory path. Choose an NTFS volume with space for two copies of a multipart build. Existing files are never replaced. The command leaves extraction and launch to you.

For the live test, extract everything and run the same launcher. Confirm the expected build number and reach gameplay with the build PC offline. Verify anonymous access to the release is denied. Record the results privately.

## Tests

Run `python -m unittest discover -s Distribution` for offline checks using temporary fixtures and a simulated GitHub CLI. They never upload a file.
