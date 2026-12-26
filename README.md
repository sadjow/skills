# Skills

Reusable agent skills for engineering, interface design, code reviews, and agent
workflows. Each folder in `skills/` is independently installable and includes its
supporting references, scripts, and assets.

## Install

Use the [Skills CLI](https://github.com/vercel-labs/skills) to choose skills and agents:

```sh
npx skills add sadjow/skills
```

List available skills, install one in a project, or install globally:

```sh
npx skills add sadjow/skills --list
npx skills add sadjow/skills --skill web-ui-design
npx skills add sadjow/skills --skill web-ui-design -g -a codex
```

The installer uses npm to run the existing CLI. This collection does not require
a separately published npm package. You can also copy an individual skill folder
into your agent's skill directory. Reload the agent if needed for discovery.

For groups of related skills, see [optional plugins for Codex and Claude](docs/plugins.md).
Keep one installation of each skill per profile to avoid duplicate suggestions.

## Collection

### UI and product design

- [web-ui-design](skills/web-ui-design/SKILL.md)
- [expressive-ui-design](skills/expressive-ui-design/SKILL.md)
- [enterprise-backoffice-ux](skills/enterprise-backoffice-ux/SKILL.md)
- [accessible-web-interactions](skills/accessible-web-interactions/SKILL.md)
- [reorderable-list-ux](skills/reorderable-list-ux/SKILL.md)
- [locale-aware-web-inputs](skills/locale-aware-web-inputs/SKILL.md)
- [role-aware-product-ux](skills/role-aware-product-ux/SKILL.md)
- [business-workflow-ux](skills/business-workflow-ux/SKILL.md)
- [web-interaction-resilience](skills/web-interaction-resilience/SKILL.md)
- [flutter-text-scaling-accessibility](skills/flutter-text-scaling-accessibility/SKILL.md)

### Frameworks, testing, and performance

- [elixir-otp-engineering](skills/elixir-otp-engineering/SKILL.md)
- [clojure-development](skills/clojure-development/SKILL.md)
- [phoenix-ui-architecture](skills/phoenix-ui-architecture/SKILL.md)
- [phoenix-liveview-interaction-resilience](skills/phoenix-liveview-interaction-resilience/SKILL.md)
- [phoenix-liveview-perceived-performance](skills/phoenix-liveview-perceived-performance/SKILL.md)
- [playwright-reactive-ux-testing](skills/playwright-reactive-ux-testing/SKILL.md)
- [playwright-responsive-ui-testing](skills/playwright-responsive-ui-testing/SKILL.md)
- [diagnose-web-performance](skills/diagnose-web-performance/SKILL.md)
- [algorithmic-complexity-optimization](skills/algorithmic-complexity-optimization/SKILL.md)

### Reviews and communication

- [review-with-specialists](skills/review-with-specialists/SKILL.md)
- [review-pr-autonomously](skills/review-pr-autonomously/SKILL.md)
- [review-pr-collaboratively](skills/review-pr-collaboratively/SKILL.md)
- [leave-code-review-comments-collaboratively](skills/leave-code-review-comments-collaboratively/SKILL.md)
- [refute-claims-before-posting](skills/refute-claims-before-posting/SKILL.md)
- [external-code-review-prompt](skills/external-code-review-prompt/SKILL.md)
- [explain-and-present](skills/explain-and-present/SKILL.md)
- [explain-pr-at-high-level](skills/explain-pr-at-high-level/SKILL.md)
- [github-team-delivery-review](skills/github-team-delivery-review/SKILL.md)
- [github-media-attachments](skills/github-media-attachments/SKILL.md)
- [commit-push-and-open-pr](skills/commit-push-and-open-pr/SKILL.md)
- [review-dependency-supply-chain](skills/review-dependency-supply-chain/SKILL.md)
- [describe-pr-in-one-paragraph](skills/describe-pr-in-one-paragraph/SKILL.md)
- [address-pr-review-comments](skills/address-pr-review-comments/SKILL.md)
- [watch-pr-until-ready](skills/watch-pr-until-ready/SKILL.md)
- [watch-pr-until-merged](skills/watch-pr-until-merged/SKILL.md)
- [draft-and-post-team-updates](skills/draft-and-post-team-updates/SKILL.md)
- [make-wording-precise](skills/make-wording-precise/SKILL.md)
- [communicate-as-servant-leader](skills/communicate-as-servant-leader/SKILL.md)
- [write-standup](skills/write-standup/SKILL.md)
- [ui-comparison-evidence](skills/ui-comparison-evidence/SKILL.md)
- [cold-ux-review](skills/cold-ux-review/SKILL.md)

### Agent workflows and operations

- [evolve-agent-harness](skills/evolve-agent-harness/SKILL.md)
- [improve-project-agent-harness](skills/improve-project-agent-harness/SKILL.md)
- [agent-skill-content-research](skills/agent-skill-content-research/SKILL.md)
- [skill-creator](skills/skill-creator/SKILL.md)
- [name-agent-skills](skills/name-agent-skills/SKILL.md)
- [upgrade-agent-skills](skills/upgrade-agent-skills/SKILL.md)
- [browser-harness](skills/browser-harness/SKILL.md)
- [rex-project-services](skills/rex-project-services/SKILL.md)
- [tmux-project-services](skills/tmux-project-services/SKILL.md)
- [hand-off-to-new-rex-session](skills/hand-off-to-new-rex-session/SKILL.md)
- [rex-agent-session-coordination](skills/rex-agent-session-coordination/SKILL.md)
- [next-step](skills/next-step/SKILL.md)
- [project-workstream-coordination](skills/project-workstream-coordination/SKILL.md)

The focused interaction and LiveView skills can be installed separately from the
broader design and framework skills. Choose the narrowest workflow that fits the
task; installing every overlapping skill is optional.

## Choosing a skill

| Task | Start with | Add when needed |
| --- | --- | --- |
| General web interface work | `web-ui-design` | `expressive-ui-design` for visual craft; `accessible-web-interactions` for interaction accessibility |
| Context-free usability review with persona agents | `cold-ux-review` | `web-ui-design` for the heuristic pass; `accessible-web-interactions` for the accessibility guard |
| Manual list ordering or drag and drop | `reorderable-list-ux` | `web-interaction-resilience` for save timing and conflicts; `phoenix-liveview-interaction-resilience` for LiveView patches and focus |
| LiveView UI implementation | `phoenix-ui-architecture` | `phoenix-liveview-interaction-resilience` for timing, forms, uploads, recovery, and its reconnect helper |
| LiveView flicker, late state, stutter, or slow mount | `phoenix-liveview-perceived-performance` | `diagnose-web-performance` for framework-neutral measurement; `phoenix-liveview-interaction-resilience` when input is lost or duplicated |
| Slow or unsteady web journey in any stack | `diagnose-web-performance` | `playwright-reactive-ux-testing` for temporal regressions; a framework specialist once the layer is known |
| Reactive UI testing | `playwright-reactive-ux-testing` | `playwright-responsive-ui-testing` for the bundled viewport and capture starter kit |
| Responsive layout testing | `playwright-responsive-ui-testing` | `playwright-reactive-ux-testing` when a failure depends on event ordering or recovery |
| Review of a change or a document, reported in the conversation with a verdict | `review-with-specialists` | `review-pr-autonomously` to post the findings on a pull request; the subject skills for each lens |
| Pull-request review that posts its comments, follows up, and approves, or fixes the findings on your own pull request | `review-pr-autonomously` | `review-with-specialists` for the review itself; `watch-pr-until-merged` to take your own pull request to the merge |
| Pull-request review where you approve each comment | `review-pr-collaboratively` | `leave-code-review-comments-collaboratively` when turning findings into approved comments |
| A drafted comment, reply, or update whose claims must be settled before it is posted | `refute-claims-before-posting` | The review skills call it for the drafts that need it; `make-wording-precise` for the wording of what survives |
| What a pull request fixes and what to do with it, explained in the conversation before you read the code | `explain-pr-at-high-level` | `review-with-specialists` for a full review; `review-pr-collaboratively` to post the comments you approve |
| Check that a dependency update is the genuine release and carries no malicious change | `review-dependency-supply-chain` | `commit-push-and-open-pr` to open the pull request once it passes |
| Commit, push, and open a pull request | `commit-push-and-open-pr` | `github-media-attachments` for screenshots or video in the description |
| One-paragraph pull request description, by explicit invocation | `describe-pr-in-one-paragraph` | `commit-push-and-open-pr` when the pull request does not exist yet |
| Review feedback on your own pull request | `address-pr-review-comments` | `commit-push-and-open-pr` to push the fixes; `draft-and-post-team-updates` to tell reviewers |
| Watch your pull request, assess and fix valid review comments and CI without merging | `watch-pr-until-ready` | `address-pr-review-comments` for verifying and answering each comment; `refute-claims-before-posting` before declining a human comment |
| Watch your pull request, handle its reviews and CI, and merge it when ready | `watch-pr-until-merged` | `address-pr-review-comments` for verifying and answering each comment; `commit-push-and-open-pr` to push the fixes |
| Status update or notification for a team channel or tracker | `draft-and-post-team-updates` | `explain-and-present` for the update's structure; `make-wording-precise` for its wording |
| Wording that readers can take two ways, or text to shorten while it stays exact | `make-wording-precise` | `explain-and-present` when the content or its order is the problem; `draft-and-post-team-updates` to post the result |
| Feedback, a correction, a refusal, a disagreement, recognition, or an apology that must keep both the standard and the relationship | `communicate-as-servant-leader` | `make-wording-precise` for its wording; `draft-and-post-team-updates` to post it |
| Your stand-up from your own recent pull requests and issues | `write-standup` | `draft-and-post-team-updates` to post it; `github-team-delivery-review` for whole-team delivery |
| Before/after UI screenshots or scrolling video | `ui-comparison-evidence` | `github-media-attachments` for uploads; `flutter-text-scaling-accessibility` for Flutter scaling checks |
| Where a work session stands and what to do next | `next-step` | `explain-and-present` when the answer needs a longer briefing |
| Move work into a new Rex terminal session that runs a coding agent you choose, started with a brief, or delegate one task to such a session and receive its report | `hand-off-to-new-rex-session` | `rex-agent-session-coordination` for several delegated sessions; `rex-project-services` for the project's servers and workers |
| Coordinate several Rex sessions that each run a coding agent, with one queue of actions that wait for your approval | `rex-agent-session-coordination` | `hand-off-to-new-rex-session` to start each session and receive its report |
| Coordinate several workstreams of one project across conversations, agents, or machines, with instructions and results passed in both directions | `project-workstream-coordination` | `next-step` for one session; `rex-agent-session-coordination` when the workstreams are Rex sessions that report in files |
| Agent harness maintenance | `improve-project-agent-harness` | `evolve-agent-harness` when retaining a lesson from concrete feedback |
| Name, rename, or split a skill | `name-agent-skills` | `skill-creator` for the rest of the skill; `upgrade-agent-skills` for a collection audit or migration |
| Create or refine one skill | `skill-creator` | `agent-skill-content-research` for domain knowledge gaps |
| Audit or upgrade a collection | `upgrade-agent-skills` | Fresh official research is part of every audit |

The [organization notes](docs/organization.md) explain the layout and link to the
current specification and installer documentation.

The [rename map](skill-renames.json) records retired identifiers and their
current replacements. See the [upgrade review](docs/skill-upgrade-review.md)
for scope changes, research, and migration guidance. Install the replacement
before removing an old installation; preserve any local customizations.

## Prerequisites

Markdown-only skills need no runtime. Executable helpers describe their own
requirements: Python 3 for review and complexity tools, Git and GitHub CLI for
GitHub operations, Rex or tmux for service management, and ffmpeg/ffprobe for frame
extraction. Browser and API workflows need the relevant configured
tools and user-provided authentication. Installing a skill does not install those
tools or authorize an external action.

[Upstream skills and customized dependencies](UPSTREAMS.md) retain their own
sources and licenses. Plugin-bundled skills remain installed through their plugins.

## Home Manager

Consume a pinned repository revision without running npm during activation:

```nix
inputs.skills = {
  url = "github:sadjow/skills";
  flake = false;
};
```

Pass the input to your Home Manager module and use
`home.file.".agents/skills/web-ui-design".source = "${skills}/skills/web-ui-design";`.
Other agents can consume the same source. Update the `skills` input in the
consumer's lockfile when adopting changes. Edit this repository, not read-only
installed files in the Nix store.

## Contributing

See [contribution instructions](CONTRIBUTING.md). Run `npm ci` and `npm run check`
for metadata, packaged resources, syntax, validator tests, and TypeScript assets.
Node.js 22 and Python 3 are tested in CI. The package manifest is private to prevent
accidental npm publication; GitHub is the distribution source.

The [resilient UI instruction block](agent-instructions/resilient-ui.md) can be
adapted into a project's own instructions. Keep project-specific details there.

## License

Original content is [MIT licensed](LICENSE). Customized third-party content keeps
its upstream license and notices; see [provenance](UPSTREAMS.md).
