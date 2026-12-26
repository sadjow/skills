# Distribute selected skills as plugins

Keep authoring and installing individual skills from this repository. The
[selection](../plugins.yaml) groups a few of them for clients that support
plugins. See the [marketplace installation commands](https://github.com/sadjow/agent-plugins#readme)
or [download a plugin ZIP](https://github.com/sadjow/agent-plugins/releases/latest).
The marketplace name is `sadjow-plugins`. Use that name after `@` in the CLI.

| Plugin | When to install it | Invocation |
| --- | --- | --- |
| `personal-context` | Resume work, coordinate a project's workstreams or get an overview of a pull request | Automatic or explicit |
| `personal-writing` | Request a wording, explanation or feedback review | Explicit in Codex CLI and Claude Code |
| `web-quality` | Work on accessibility, asynchronous interactions and Playwright regressions | Automatic or explicit |

Use just one delivery path for a skill in each profile. A user who already
installed the individual skills can keep them. This selection changes no
standalone skill, package name, profile, project or Nix input.

## Preview a release

Use a full Git checkout with Node.js, npm, Python 3 and Git. The pinned
[client tools](../ci/clients/package.json) are for testing only. Set aside a
fresh output directory outside this repository.

```sh
npm ci
npm run check
npm run test:plugins
npm ci --prefix ci/clients
work=$(mktemp -d)
npm run build:plugins -- "$work/bundle"
PATH="$PWD/ci/clients/node_modules/.bin:$PATH" python3 scripts/check-plugin-clients.py "$work/bundle"
(cd "$work/bundle/release" && shasum -a 256 -c SHA256SUMS)
```

The [generator](../scripts/build-plugins.mjs) uses the selection on disk and
reads skills and the license from regular files committed at `HEAD`. Local
edits to skills are excluded. CI also requires the committed selection.
A local preview using a new recipe is for inspection only. Inspect
`marketplace/` for the complete Git tree and `release/` for the archives,
manifest, provenance and checksums. Use a fresh destination for each build.

Each selected skill must declare its mode. The generator checks the Codex
adapter, adds Claude's manual flag when needed and checks the complete
inventory against `SKILL.md`, `agents/openai.yaml` and the named Markdown
references. A new resource needs review. File links, executable helpers,
paths scoped to a project, connectors and hooks are outside this pilot.
Unselected skills stay available through the [standalone installer](../README.md#install).

The [client test](../scripts/check-plugin-clients.py) uses disposable homes,
no login, disabled telemetry and a disconnected proxy. It lists the
standalone catalog, checks a project and a global install byte for byte,
validates the marketplace, installs plugins, checks discovery, disables or
removes one plugin and opens each ZIP in Claude Code. It sends no model task.
Check account access, activation on a matching request and behavior on an
unrelated request separately in each hosted client.

## Enable publication once

1. Create an empty `agent-plugins` repository under the same owner. Leave it
   without an initial commit. Use a private target for an organization's
   internal work. Protect the source default branch and review the selection,
   client tools, workflow and publisher as release code.
2. Install a dedicated GitHub App with **Contents** read and write access
   only to that destination. In the source repository create the
   `plugin-release` environment, restricted to the default branch. Store
   `PLUGIN_APP_CLIENT_ID` as an environment variable and
   `PLUGIN_APP_PRIVATE_KEY` as an environment secret. Keep signing material
   out of repositories and local configuration examples.
3. Set the source **repository variable** `PLUGIN_MARKETPLACE` to
   `OWNER/agent-plugins`. The job condition runs before environment variables
   become available. An unset variable leaves publication off. Run the
   [CI workflow](../.github/workflows/ci.yml) manually on the default branch
   or merge a reviewed change. Check the target tree, tag, release downloads
   and import status before enrolling users.

[GitHub App tokens](https://github.com/actions/create-github-app-token)
limit the write job to the destination. The validation job has read access.
Pull requests run validation only. A default branch push or manual run can
publish its verified artifact. The workflow checks the current default
branch, tip and visibility, and [queues eligible jobs](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency)
to avoid overlapping writes. An outdated tip fails the check. Rerun only
the current tip. GitHub retains the build artifact for seven days.

## Verify, recover or stop

The [publisher](../scripts/publish-plugins.py) checks the source, file
digests, ZIP contents and destination before pushing. All plugins in a
release use `1.0.N`, where `N` counts first-parent commits to the source
revision. Keep default branch history intact. New versions require a higher
count. A single atomic Git push updates the target branch and its version
tag. A client watching the branch may sync before the GitHub Release is ready.

The publisher uploads missing assets to its draft and verifies the downloads
before publishing. A retry verifies an existing version, refuses unrelated
drafts and preserves conflicting assets or manual target edits for review.
A failed release step can leave the marketplace live. Check the target ref,
tag and draft first. Rerun the workflow on the same tip for an interrupted
upload. For a bad release, revert the source change in a new commit and
verify the newer version at the destination. Never force-push a rollback.

Remove `PLUGIN_MARKETPLACE` to stop future publishing. Check already queued
runs before relying on that change. Uninstall plugins or remove access in
each client separately. Removing an entry from Git cannot recall copies.

## Adopt the pattern in a team

Keep a separate reviewed source, client tests, selection, destination and
GitHub App for each owner. Give the marketplace a distinct name. Replace
the pilot's examples and standalone test fixture with the team's own,
preserve licenses and check visibility before the first release. A personal
experiment has no route into the team selection. Promote a reviewed,
sanitized copy only after the team accepts ownership. For mandatory project
workflows, commit the selected snapshot to the project and check it in CI.
