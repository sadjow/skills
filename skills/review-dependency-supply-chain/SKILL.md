---
name: review-dependency-supply-chain
description: Check that each package version a dependency update adds is the genuine release, built from its public source, and that its code diff carries no malicious behavior. Use before merging or opening a pull request that changes a lockfile, a vendored package, or a pinned CI action, and when asked whether an update could be a supply-chain attack. It does not choose versions or judge compatibility; the project's dependency workflow owns those.
---

# Review Dependency Supply Chain

A fixed vulnerability, a passing audit, and green tests show that an update
works. They do not show that the package is what its maintainers released. A
compromised publisher account, a tampered registry artifact, or a malicious
commit can each ship code that passes every functional check. Review each new
version for those three failures before the change is proposed for merge, not
after a reviewer asks.

## Handle downloads as untrusted

Download each artifact or source archive into its own new, empty directory.
Do not install, build, or run anything from it. Run your own scripts from a
different directory and pass the downloaded paths as arguments; run Python
with `-I`. A package manager's installed copy is acceptable as input when the
project already installed it, but compare it, do not execute it again.

## 1. List what the update adds

Read the lockfile diff and list every package whose version is new, including
transitive packages, packages that a new version starts to depend on, and
packages that a dependency removal leaves behind. Each new package gets the
whole review; a dependency that disappears needs none.

## 2. Confirm the artifact is the published release

Hash the artifact that the package manager downloaded and compare it with the
hash the registry publishes for that version, or with the integrity field the
lockfile records. A mismatch stops the review: report it and do not proceed.

When the registry offers signed provenance or trusted-publishing attestations
for the version, verify them. A valid attestation that links the artifact to a
build of the source repository is stronger evidence than step 3, but its
absence is not a finding unless earlier releases had one.

[ecosystem-commands.md](references/ecosystem-commands.md) lists the commands
for common registries.

## 3. Compare the artifact with its source

Fetch the source archive for the release tag and compare every file in the
artifact with it, byte for byte. Report:

- each file that exists only in the artifact
- each file that differs from the tag
- generated or minified files, which cannot match the source; compare them
  with a local build from the tag when the project can build it, or name them
  as unverified

A clean comparison proves the artifact matches the tagged source. It does not
prove the source is benign; step 6 covers that.

## 4. Check the publisher and the release history

- The registry owners or maintainers are the same accounts as for the old
  version.
- The release is not yanked or deprecated, and its date matches the tag and
  changelog.
- Unusual release traits, such as unsigned release commits, a new publishing
  account, or an out-of-band version, count only when they differ from the
  project's own earlier releases. Check that baseline before reporting one.

## 5. Find code that runs at install time

Report every mechanism that runs code while the package installs or builds:
install scripts, native extensions, build scripts, setup hooks, executables
added to the path, and new runtime dependencies. Each one is a reason to read
its code in full in step 6.

## 6. Read the diff between the old and new versions

Diff the old and new artifacts and read the whole diff, not only search
results. Search first to direct attention, then read every changed line for:

- process execution, dynamic evaluation, or deserialization of untrusted data
- new network endpoints, hosts, or telemetry
- reads of environment variables, credential files, keychains, or tokens
- encoded or compressed blobs, obfuscated identifiers, and hidden Unicode
  control or bidirectional characters
- behavior gated on dates, hostnames, CI variables, or specific users
- bundled data, such as certificate bundles or binaries; compare each with
  its named upstream rather than trusting the label

When the diff is too large to read in full, such as a major upgrade, read the
install-time code, entry points, and security-sensitive modules in full, and
state which parts you sampled.

## 7. Report the verdict

Give one verdict per package: no sign of tampering, a finding to resolve, or
not verified. For each check, state what you compared and the result, so a
reviewer can repeat it. Name the limits: which files you could not verify, and
that a clean review lowers the risk of a malicious release but does not rule
out a vulnerability or a malicious change hidden in code you only sampled.

Do not add a version to the change, or propose the change for merge, while a
finding is unresolved. Tell the person and let them decide.
