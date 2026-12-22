# Sources

Checked 2026-12-22. Each quotation below was read on the linked page on that
date. A row marked "Judgement" is this skill's own rule and has no study
behind it.

## When a separate reviewer is worth a run

| Rule | Source says | Source |
| --- | --- | --- |
| Review alone by default | "Handing the same task to a subagent doesn't make the answer any better. A fresh reviewer does help, because it hasn't seen your reasoning" | [Claude Code best practices](https://code.claude.com/docs/en/best-practices) |
| Do not add a reviewer to double-check your own findings | "Do not delegate work you can finish yourself in a handful of tool calls, and do not use subagents to verify or double-check your own work. If one subagent can complete the task, use one rather than several, and keep spawn counts low." | [Prompting Claude Opus 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5#controlling-subagent-spawning), sample prompt |
| Split only a large target into independent parts | Prefer one agent when "The task is small enough to complete in one short run", and several when "Work can be split into independent, bounded tasks" | [OpenAI, Multi-agent](https://developers.openai.com/api/docs/guides/responses-multi-agent) |
| Settle a finding with a command, not with more agents | "ten dedicated reviewers unanimously endorsed a non-existent Bleichenbacher padding oracle in OpenSSL's CMS module; it was killed only by a single empirical test" | [Refute-or-Promote](https://arxiv.org/abs/2604.19049), abstract |
| Drop a finding that does not reproduce | "A reviewer that's asked to find problems will always find *something*." | Claude Code best practices, linked above |
| The list of high-risk concerns, one reviewer first, and at most 3 | Judgement. | |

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

## Why the wording of the conditions matters

- [Codex, Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents):
  "Current local Codex releases delegate when you ask directly or when
  applicable `AGENTS.md` or skill instructions request it." A sentence in this
  skill that asks for reviewers is therefore enough to start them.
- [Prompting Claude Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2#set-expectations-for-subagents):
  "If your system prompt, skills, or agent files tell the model to delegate,
  review those lines first."
- The guides for
  [Claude Opus 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6)
  and [GPT-6.3](https://developers.openai.com/api/docs/guides/latest-model/gpt-6.3-astra)
  had no advice on subagents on the date above. The conditions do not depend
  on a model.
