# Sources

Checked 2026-11-17. Each quotation below was read on the linked page on that
date. A row marked "judgement" is this skill's own rule and has no study
behind it.

## What a wrong review comment looks like

[SWR-Bench](https://arxiv.org/abs/2509.01494) (version 2) evaluates automated
code review on 1000 manually verified pull requests. Its Table 7 classifies
100 false positives, sampled from "a total of 1,101 false positives generated
by PR-Review (based on Gemini-2.5-Pro)" and labelled by three of the authors.

| Share | Category | Source says | What the refuter checks |
| --- | --- | --- | --- |
| 48% | Lack of Contextual Understanding | "The tool applies programming rules rigidly and in isolation, ignoring crucial logical consistency established by the surrounding code within the same project or commit." The example is a warning that unpacking `*result` could raise a `TypeError`, although the same commit builds the variable as a tuple. | Reachability: a caller passes the input, and the surrounding code and the rest of the change do not prevent it. |
| 17% | Over-sensitivity to Modification | The tool "tends to treat any large-scale code modification or refactoring as a potential risk". | Behavior and introduced by this change: a concrete input, and the base branch. |
| 16% | Vague and Unactionable Feedback | "The review feedback provided by the tool is often too broad and generic, lacking specific, actionable steps." | Nothing. Such a comment states no fact; the calling skill's drafting rules remove it. |
| 13% | Lack of Domain Knowledge | The tool can "flag correct and idiomatic code as anomalous". | External fact: the library or framework at the installed version. |
| 3% | Misjudgment of "Anti-best-practices" | Listed in the table. | External fact: a project rule that can be quoted and applies to the file. |

Limits: the sample is one tool with one model, and the table counts false
positives in findings, not claims added while drafting. In the same study
that tool reaches a precision of 16.65 and a recall of 23.18, and the
abstract reports that aggregating several reviews raises F1 by up to 43.67%.

The command file of
[Anthropic's code-review plugin](https://github.com/anthropics/claude-plugins-official/blob/c905cd8fec340e465dd66990b82b95b6e45db212/plugins/code-review/commands/code-review.md)
lists what its validators treat as false positives, among them "Pre-existing
issues" and "Something that appears to be a bug but is actually correct", and
tells reviewers not to flag "Potential issues that depend on specific inputs
or state". These are the claims named "introduced by this change",
"behavior", and "reachability" in this skill.

## Why a separate agent checks, and why it starts from the text alone

| Rule | Source says | Source |
| --- | --- | --- |
| Check candidate comments in a separate step before posting | "a verification step checks the candidate findings against the code and filters out false positives." | [Claude Code documentation, Code Review](https://code.claude.com/docs/en/code-review) |
| One checker for each comment, started together | "For each issue found in the previous step by agents 3 and 4, launch parallel subagents to validate the issue." Issues that are not validated are filtered out. | Anthropic's code-review plugin, linked above |
| Do not let the author be its own only checker | "Verifier models are biased toward accepting incorrect solutions when performing self-verification or intra-family verification." | [When Does Verification Pay Off?](https://arxiv.org/abs/2512.02304) (version 2) |
| Prefer a refuter from a different model family | "verification across model families is more effective than either self-verification or verification within the same family". The paper's checklist says: "Prefer verifiers that \"think differently\" from the solver." | The same paper |
| Check a proposed fix as its own claim | "Never post a committable suggestion UNLESS committing the suggestion fixes the issue entirely." | Anthropic's code-review plugin, linked above |
| Leave the author's reasoning out of the brief | Judgement. It follows from the bias above: a checker that receives the author's argument is closer to the author. | |
| Open the refuter's evidence before acting on it | Judgement. A refuter is a model too, and the same paper's bias applies to its output. | |

Limits: the verification paper measures 37 models on 9 benchmarks "covering
logical reasoning, structured puzzles, symbolic computation, mathematics,
commonsense, factual recall, and domain knowledge". None of them is code
review, so the size of the effect on review comments is not measured. It
supports the direction of the rule, not a number.

## Why a wrong claim is costly to the person who receives it

The maintainer of curl ended the project's bug bounty in January 2026. In
[his post](https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/)
the share of submitted reports that were confirmed vulnerabilities had been
"north of 15%" in earlier years, and "Starting 2025, the confirmed-rate
plummeted to below 5%". He writes that such reports take "sometimes also a
long time to debunk".

Limit: this is about security reports sent to a project from outside, not
about review comments. It shows the cost that a confident, unverified claim
places on its reader.

## Rules that are judgement

- The conditions under "Decide which drafts need a refuter". They choose the
  drafts where a wrong claim costs most (a blocking label, a verdict, a
  contradiction of a person) and the claims that reading alone verifies
  worst (other files, versions, earlier behavior, absence).
- "More than five" as the signal that a review leans on claims nobody
  reproduced.
- One second pass at most for a rewritten draft.
