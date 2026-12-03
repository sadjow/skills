---
name: explain-pr-at-high-level
description: Explain one or more pull requests to the person in the conversation in plain language, so they can decide what to do with each one. Covers the problem a pull request solves, what the fix changes, its risk and how it was checked, how it relates to its issue, and the state of its review. Use for requests such as "explain each PR at a high level", "what is this pull request about", or "brief me on these PRs before I review them". It answers in the conversation and posts nothing. It does not write the pull request's description, and for a full review use review-with-specialists.
---

# Explain PR At High Level

The person asking has to act on a pull request they have not read: review it,
approve it, merge it, or answer its author. They know the product and not this
change. Explain each pull request so that one minute of reading tells them
what was wrong, what the change does about it, and what you recommend. They
read the code afterwards, or not at all.

The explanation is an answer in the conversation. It posts nothing, changes
nothing, and approves nothing. Wait for the person's decision before any
comment, review, or merge.

When the request also asks for an action, as in "explain it, then approve
it", show the explanation first. Take the action only when your review found
nothing that blocks it. Otherwise say what you found and ask again.

The studies and guides behind each rule, and how strong each one is, are in
[references/sources.md](references/sources.md). Read it to change this skill,
not to write an explanation.

## Read the pull request at its source

Explain from what the pull request contains now, not from its title or from
what you remember of it.

- **The change.** Read the description, the commits, and the whole diff, and
  note its size in lines and files. When the diff is too large to read in
  full, say which parts you read.
- **The reason.** Read the linked issue, error report, or discussion. Note
  whether the cause of the problem was shown, for example by a reproduction
  or a log, or was only inferred.
- **The evidence.** Note which tests the pull request adds or changes, the
  result of its checks at its last commit, and what the author says they
  tried by hand.
- **The review so far.** Read the existing reviews and open threads. Use the
  findings of a review already made in this conversation, after checking
  that each one still holds at the current commit.

Compare the description with the diff. Descriptions written by an agent
claim changes the code does not make often enough that a description is
evidence of intent only. Report a change the description does not mention as
a bullet under "The fix", and a claim the diff does not support as a concern
under "My review".

## Write one block for each pull request

```markdown
### [#<number> <title>](<link>)

**In short.** <What the pull request does, in a few words, and the decision
you recommend.>

**The problem.** <What a user or operator saw go wrong, and why it happens.
Link the evidence. Say how sure the cause is.>

**The fix** (<size>).
- <One behavior that changes, as a user or operator would notice it>
- <…two to four bullets in all>

**Risk and checks.** <What else the change could break. How it was checked:
tests, check results at the last commit, trials by hand. What was not
checked. How it can be undone when that is not a plain revert.>

**Link to <issue>.** <Which part of the issue this pull request covers, what
it leaves open, and which decision stays with the reader.>

**My review.** <The verdict and the review decision it leads to: approve,
request changes, or comment. What the verdict rests on.>
- **Blocking:** <a concern that must be resolved before approval>
- **Question:** <a possible concern you could not settle from the code>

Optional suggestions:
- <A change that would improve the pull request and does not block it>
```

- **The recommendation comes first, in one line.** A reader who stops after
  "In short" still knows what you would do. The reasoning stays in "My
  review", so the line carries no argument.
- **The problem comes before the fix.** Nobody can judge a fix for a problem
  they do not know, and the reason for a change is what reviewers most often
  lack. Write the problem as someone affected by it would describe it, then
  give the cause in one or two sentences.
- **State how sure the cause is.** "A likely cause, not a proven one" changes
  what the reader does next: they may merge the fix and keep the issue open.
  Write "fixes" only when the pull request shows the failure and then shows
  it gone.
- **Name the "Link to" section after what stands in for the issue**, such as
  an error report or a discussion. When nothing does, leave the section out
  and say under "The problem" that no issue or report is linked.
- **Give the size in the label**, such as "13 lines in 2 files" or
  "+386/-39 lines, mostly tests". Say when most of the lines are tests,
  generated, moved, or deleted, and when a small change is spread across many
  files. Size tells the reader how long their own reading takes.
- **Describe behavior, not files.** "A failed save now keeps the form open
  with the typed values", not "updates `form_controller` and `save_service`".
  Name a file or function only when it is the one place worth reading. When
  the author chose between two approaches, say which one and why in a bullet.
- **Name each purpose of a mixed pull request.** When one pull request makes
  unrelated changes, say so, give each purpose its own bullets, and say
  whether asking for a split is worth the delay.
- **State what the verdict rests on.** After a review made in this
  conversation, give its verdict and keep the label that review gave each
  finding. After one reading of the diff, say "from one reading, not a full
  review", give what you noticed, and offer the review.
- **Report other reviews that change the decision** under "My review": an
  approval given before the last commit, a change someone requested, or a
  thread still open. When another reviewer gave a concern a different label
  than you would, give their label and yours, with your reason.
- **When the person asking has already reviewed the pull request, start from
  their review.** Say what changed since it, and recommend the next action:
  merge, wait for a change they asked for, or review again.
- **Label each concern.** "Blocking" means you would not approve until it is
  resolved. "Question" means you could not settle it from the code. Anything
  else goes under "Optional suggestions". A reader takes an unlabeled concern
  as a condition for approval.
- **Leave out a section that would be empty**, except "Risk and checks". When
  nothing was checked, that is the finding.
- **For a merged pull request, the decision is to keep it, revert it, or
  follow up.** Recommend one of those. Say whether the change is already
  released and whether later changes build on it, because both decide what a
  revert costs.
- Keep each block to about one screen. The explanation replaces a first
  reading of the pull request, not the pull request.

## Explain several pull requests together

Before the blocks, say in a sentence or two how the pull requests relate:
which one must merge first, which ones touch the same code, and which one
makes another unnecessary. Order the blocks by what the reader should handle
first, which is usually the one that unblocks the others or carries the most
risk. When that order differs from the order the person gave, say why in the
opening sentences.

## Example

```markdown
### [#212 Keep the cart when the session token refreshes](https://example.test/shop/pull/212)

**In short.** Stores the cart under the shopper's account so a token refresh
no longer empties it. I recommend approving.

**The problem.** Some shoppers reported an empty cart after leaving the app
open for about an hour ([issue #198](https://example.test/shop/issues/198)).
The app requests a new session token every 60 minutes, and the cart was
stored under the old token. This is a likely cause, not a proven one: the
timing matches the reports, and nobody has reproduced the empty cart on a
device.

**The fix** (41 lines in 3 files).
- The cart is stored under the shopper's account and no longer under the
  session token, so a token refresh leaves it in place.
- A cart saved under an old token is moved to the account the next time the
  shopper opens the app.

**Risk and checks.** The move of old carts runs once for each shopper and has
no test, and the author did not try it on a device. Two new tests cover a
token refresh with items in the cart, and all checks pass at the last
commit. Reverting the pull request after release would hide carts already
moved to the account.

**Link to issue #198.** The pull request covers the token refresh. The issue
also mentions carts emptied after an app update, which this change does not
touch. Whether the issue closes when this merges is your decision.

**My review.** From one reading, not a full review: the fix matches the
problem and I found nothing that blocks approval.
- **Question:** what happens to a cart when two devices are signed in to the
  same account? The diff does not say which cart is kept.

Optional suggestions:
- Add a test for the move of an old cart, because a failure there would empty
  the cart the change is meant to keep.
```

## Stay inside the job

Each skill named below is an optional companion. When one is not available,
tell the person that the request is outside this explanation, and handle it
as an ordinary request that posts nothing they have not approved.

- A request to write or update the description on the pull request belongs
  to `commit-push-and-open-pr`, or to `describe-pr-in-one-paragraph` when
  the person names that skill.
- Each block is written for the person asking. When they want the
  explanation posted for other readers, rewrite it for those readers, leave
  out the recommendation addressed to the person, and post only the text
  they approve.
- A request for a full review belongs to `review-with-specialists`. To post
  comments or approve after the person decides, use
  `review-pr-collaboratively` or `review-pr-autonomously`. When none of them
  is available, say what the explanation did not examine and ask before
  posting anything.
- For the wording, apply `make-wording-precise` when it is available.
  Otherwise check that each sentence has one possible reading and that each
  claim states the case it covers.
- To explain something other than a pull request, use `explain-and-present`
  when it is available.
