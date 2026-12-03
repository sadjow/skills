# Sources

Checked 2026-12-03. Each quotation below was read on the linked page or in
the linked paper on that date. The guides are written for authors and
reviewers, and the studies observe them. No source tests an explanation that
a third party writes for someone who has to approve a change, so applying
these findings to that explanation is this skill's inference throughout.

## The reason for a change comes first

| Rule in the skill | Source says | Source |
| --- | --- | --- |
| Explain the problem before the fix | "the rationale of a change is regarded as the most important information for change understanding" | [Tao et al., How Do Software Engineers Understand Code Changes?](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/07/howdosoftwareengineersunderstandcodechanges_fse2012.pdf), FSE 2012 |
| Explain the problem before the fix | "code and change understanding is the key aspect of code reviewing". A participant names "the biggest information need in code review: what instigated the change". | [Bacchelli and Bird, Expectations, Outcomes, and Challenges of Modern Code Review](https://web.eecs.umich.edu/~weimerw/2018-481/readings/codereview.pdf), ICSE 2013 |
| A missing reason costs the reader time | "The most frequent reasons for confusion are the missing rationale, discussion of non-functional requirements of the solution, and lack of familiarity with existing code. Developers report that confusion delays the merge decision, decreases review quality, and results in additional discussions." | [Ebert et al., Confusion in Code Reviews](https://felipeebert.github.io/publication/ebert-saner-2019/ebert-saner-2019.pdf), SANER 2019 |
| Link the issue or report | An interviewee says that sometimes "the commit message just says "Yes, fix these things." And you say "Why? Was it broken? Is there a bug report information?"". Interviewees found an attached ticket very useful for understanding why a patch was needed. | [Pascarella et al., Information Needs in Contemporary Code Review](https://repository.tudelft.nl/file/File_e2d4d920-510a-4cf8-b1bb-c6357483e3ce), CSCW 2018 |
| Write the problem as the people affected saw it, in plain words | "Convince the reviewer that there is a problem worth fixing and that it makes sense for them to read past the first paragraph." and "Describe user-visible impact." | [Linux kernel, Submitting patches](https://docs.kernel.org/process/submitting-patches.html), read at 7.4.0-rc |
| Say why this approach, and what it leaves open | "brief description of the problem that's being solved, and why this is the best approach" and "If there are any shortcomings to the approach, they should be mentioned." | [Google Engineering Practices, Writing good CL descriptions](https://google.github.io/eng-practices/review/developer/cl-descriptions.html) |

Limits: the studies are interviews, surveys, and coded review comments from
Microsoft, three open-source projects, and Android. They show what reviewers
ask for, not that supplying it changes the outcome of a review.

## The recommendation in one line at the top

| Rule in the skill | Source says | Source |
| --- | --- | --- |
| "In short" states the change and the recommended decision | "Put the most important information at the beginning." and "Include background information (when necessary) toward the end." | [Digital.gov, Organize the information](https://digital.gov/guides/plain-language/principles/organize) |
| A reader can stop after the first line | "Readers can stop reading at any point on the page and still come away with the main point" | [Nielsen Norman Group, Inverted Pyramid](https://www.nngroup.com/articles/inverted-pyramid/), 2018 |
| A reviewer starts by building context | "These strategies typically begin with a context-building phase" | [Wurzel Gonçalves et al., Code Review Comprehension](https://arxiv.org/abs/2503.21455), abstract |
| A reviewer's first question is whether the change makes sense | "Look at the CL description and what the CL does in general. Does this change even make sense?" | [Google Engineering Practices, Navigating a CL in review](https://google.github.io/eng-practices/review/reviewer/navigate.html) |

The author guides above put the problem first, and the plain-language guides
put the conclusion first. The skill keeps both: one line with the
recommendation, then the problem. No source compares the two orders with
code reviewers. This order is a judgement.

## Size, mixed purposes, and risk

| Rule in the skill | Source says | Source |
| --- | --- | --- |
| Give the size, and the spread across files | "100 lines is usually a reasonable size for a CL, and 1000 lines is usually too large, but it's up to the judgment of your reviewer." and "A 200-line change in one file might be okay, but spread across 50 files it would usually be too large." | [Google Engineering Practices, Small CLs](https://google.github.io/eng-practices/review/developer/small-cls.html) |
| Size predicts the reader's effort | "the median number of lines modified is 24". The paper cites earlier studies for "the number of useful comments decreases" and "the review latency increases" "as the size of the change increases"; those studies were not read for this record. | [Sadowski et al., Modern Code Review: A Case Study at Google](https://storage.googleapis.com/gweb-research2023-media/pubtools/4476.pdf), ICSE-SEIP 2018 |
| Name each purpose of a mixed pull request | "Solve only one problem per patch" (kernel guide above). "Understanding a composite change requires non-trivial efforts." (Tao et al., above). An interviewee in Pascarella et al., above: "It's always better to have 10 small reviews than one big review". | Linked above |
| State the risk, what was checked, and what was not | "it is difficult to acquire important information needs such as a change's completeness, consistency, and especially the risk imposed by it on other software components" | Tao et al., linked above |
| Say how the change can be undone | The guide lists "Simpler to roll back" among the reasons for small changes. | Google Engineering Practices, Small CLs, linked above |

The size figures describe what one company's reviewers accept. The skill
reports the size and sets no threshold. The wording of "Risk and checks", and
the rule to say whether the cause of a problem is proven or likely, have no
source that prescribes them. They follow from the need the studies report.

## The description is not the change

| Rule in the skill | Source says | Source |
| --- | --- | --- |
| Compare the description with the diff | In 23,247 pull requests written by coding agents, 406 (1.7%) had a description that strongly disagreed with the code. Among the kinds of disagreement, "descriptions claim unimplemented changes was the most common issue (45.4%)", and "high-MCI PRs had 51.7% lower acceptance rates (28.3% vs. 80.0%)". | [Gong et al., Analyzing Message-Code Inconsistency in AI Coding Agent-Authored Pull Requests](https://arxiv.org/html/2601.04886v2), version 2 |
| Check your own explanation the same way | "Always review and assess the accuracy of a generated summary before saving or publishing your pull request" | [GitHub Docs, Responsible use of Copilot pull request summaries](https://docs.github.com/en/copilot/responsible-use/pull-request-summaries) |
| A generated explanation can help | In 18,256 pull requests, those with descriptions partly written by Copilot "require less review time and have a higher likelihood of being merged". | [Xiao et al., Generative AI for Pull Request Descriptions](https://arxiv.org/abs/2402.08967), abstract |

All three results are correlations in open-source projects.

## Blocking concerns apart from suggestions

| Rule in the skill | Source says | Source |
| --- | --- | --- |
| Label what blocks | "Consider labeling the severity of your comments, differentiating required changes from guidelines or suggestions.", because otherwise "authors may interpret all comments as mandatory" | [Google Engineering Practices, How to write code review comments](https://google.github.io/eng-practices/review/reviewer/comments.html) |
| "Blocking" and "Question" as labels | A blocking comment "should prevent the subject under review from being accepted, until it is resolved". "Questions are appropriate if you have a potential concern but are not quite sure if it's relevant or not." | [Conventional Comments](https://conventionalcomments.org/) |
| Name the review decision | Approve "Signals that the changes are ready to merge." Request changes "Flags feedback that the author should address before merging." | [GitHub Docs, About pull request reviews](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/about-pull-request-reviews) |
| Approve an imperfect change that improves the code | A reviewer should approve a change that "definitely improves the overall code health" of the system "even if the CL isn't perfect". | [Google Engineering Practices, The standard of code review](https://google.github.io/eng-practices/review/reviewer/standard.html) |

## What the evidence does not show

- [Pirouzkhah et al., The Value of Effective Pull Request Description](https://arxiv.org/html/2602.14611v1)
  (version 1) analysed 80K pull requests in 156 projects. For most elements
  of a description, "the effect sizes were generally negligible with several
  exceptions". The exceptions: pull requests whose description explains the
  code are "approximately 12–20% more likely to be merged", and "stating the
  desired feedback type best predicts change acceptance and reviewer
  engagement". The skill's line on which decision stays with the reader is
  the nearest equivalent of the second, and that mapping is an inference.
- No source measures the length of an explanation or the number of bullets.
  "Two to four bullets" and "about one screen" are judgements.
- Sources that could not be opened and are therefore not cited: the United
  States Army's guidance on putting the bottom line up front (AR 25-50), and
  the intelligence community's standard on expressing uncertainty (ICD 203).
