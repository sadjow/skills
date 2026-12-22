# Sources

Checked 2026-12-22. Each quotation below was read on the linked page on that
date. A row marked "Judgement" is this skill's own rule and has no study
behind it.

## When a separate reviewer is worth a run

| Rule | Source says | Source |
| --- | --- | --- |
| Add a reviewer for a reader who has not seen the reasoning, not for a better answer | "Handing the same task to a subagent doesn't make the answer any better. A fresh reviewer does help, because it hasn't seen your reasoning" | [Claude Code best practices](https://code.claude.com/docs/en/best-practices) |
| Add one for work you wrote yourself | A listed use of subagents: "Getting a reviewer that hasn't seen how the code was written" | The same page |
| Split a large target into independent parts | "Delegation is worthwhile for genuinely independent, sizeable tracks of work, but it multiplies cost and time when applied to small tasks." | [Prompting Claude Opus 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5#controlling-subagent-spawning) |
| Use several for independent parts, and none for a small target | Several when "Work can be split into independent, bounded tasks" or "Comparing independent findings improves coverage"; one agent when "The task is small enough to complete in one short run" | [OpenAI, Multi-agent](https://developers.openai.com/api/docs/guides/responses-multi-agent) |
| Add none to check a finding again | "Do not delegate work you can finish yourself in a handful of tool calls, and do not use subagents to verify or double-check your own work. If one subagent can complete the task, use one rather than several, and keep spawn counts low." | Prompting Claude Opus 5, linked above, sample prompt |
| Settle a finding with a command, not with more agents | "ten dedicated reviewers unanimously endorsed a non-existent Bleichenbacher padding oracle in OpenSSL's CMS module; it was killed only by a single empirical test" | [Refute-or-Promote](https://arxiv.org/abs/2604.19049), abstract |
| Drop a finding that does not reproduce | "A reviewer that's asked to find problems will always find *something*." | Claude Code best practices, linked above |
| The list of high-risk concerns, the limit of 3, and what counts as a small change | Judgement. | |

The second and fifth rows pull in different directions: Claude Code best
practices recommends a fresh reviewer for work the agent wrote, and the sample
prompt for Claude Opus 5 rules out subagents that verify the agent's own work.
The skill settles this by size: a reviewer for work that is more than a small
change, and a command for a single finding.

## What the studies measured

- [When Single Agent Is Enough](https://arxiv.org/abs/2611.23283): for review
  comment generation and code refinement, single-agent approaches "perform
  comparably to- and sometimes outperform-MA systems, despite their simpler
  design" (MA is multi-agent).
- [arXiv 2611.33893](https://arxiv.org/abs/2611.33893): parallel subagents
  raise the pass rate of hidden tests by "only about 1 to 5 percentage points
  at up to 3.8x the cost of a single agent".

Limits: only the abstracts were read. The second study is about building
repositories, not about review.

## Why the wording of the table matters

The wording can cause too many agents or too few, so the table names the
situations for both.

- [Codex, Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents):
  "Current local Codex releases delegate when you ask directly or when
  applicable `AGENTS.md` or skill instructions request it." A sentence in this
  skill that asks for reviewers is therefore enough to start them.
- [Prompting Claude Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2#set-expectations-for-subagents):
  "If your system prompt, skills, or agent files tell the model to delegate,
  review those lines first."
- [GPT-6 Astra](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra):
  "The model may delegate less often than desired for your workflow. Specify
  when and how much it should use subagents for parallel work."
- The guides for
  [Claude Opus 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6)
  and [GPT-6.3](https://developers.openai.com/api/docs/guides/latest-model/gpt-6.3-astra)
  had no advice on subagents on the date above. The table does not depend on a
  model.
