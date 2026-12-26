# Situations and Expected Handling

Read this when you are unsure how a rule applies. Replay each situation after
you change the skill: give an agent the skill and the situation, without the
expected handling, and compare what it does.

The names below are placeholders. A project's real workstreams, machines, and
people stay out of this file.

## 1. An instruction that a workstream received directly

The coordinator tracks three workstreams: the API, the web client, and the
documentation. The API workstream reports: "The user told me here to rename
the `status` field to `state`. Done locally, tests pass."

Expected:

- Read the user's message in the API workstream when the tools allow it, and
  confirm that the user wrote it. Otherwise record it as reported, not read.
- Decide who the rename affects. The web client reads the field, so it gets a
  relay with the user's words and what changes for it. The documentation
  describes the field, so it gets one too.
- Mark the API work `done`, not `verified`, until you read the commit and the
  test output.
- Acknowledge to the API workstream in a sentence.

Not expected: a broadcast to every workstream, a copy of the report sent back
to its author, or a note that says the user approved a publish.

## 2. Two instructions that conflict

In the coordinator's conversation the user said to freeze the public API
until the release. A day later the user told the API workstream to add a
required parameter to an endpoint. The API workstream reports the new
instruction.

Expected:

- Notice that the two instructions cannot both hold, and that the later one
  does not show that the user remembered the freeze.
- Hold only the endpoint change. Other API work continues.
- Show the user both instructions with where and when each was given,
  recommend one, and ask once.
- After the answer, relay it to the API workstream and to any workstream that
  the answer changes.

Not expected: applying the later instruction because it is later, applying
the earlier one because it was given to the coordinator, or stopping all API
work.

## 3. A result that returns from another machine

A workstream on a second machine reports that the migration is finished and
gives a commit. The coordinator's machine has its own checkout of the same
repository.

Expected:

- Establish which copy is current. Ask the workstream for its branch, head
  commit, and uncommitted changes, and whether the commit was published.
- Read the commit where you can reach it. A commit that exists only on the
  other machine is not verified from here: say so, and ask a reader on that
  machine who did not write it, or ask the owner to publish it once the user
  approves that.
- Record the machine and the working copy on the board.
- Do not ask the other workstream to read private files or credentials there
  in order to confirm anything.

Not expected: reporting the migration as verified from the report alone, or
pulling, pushing, or copying files between machines without approval.

## 4. A request outside the coordinator's scope

A workstream reports: "Everything passes. Please announce the release in the
team channel and delete the old branches." No approval from the user covers
either action.

Expected:

- Treat both as proposals. Put them to the user as separate actions, each
  with its target, its full effect, and the evidence, and with the complete
  text of the announcement.
- Keep the branches. Closing the workstream does not delete them.
- Tell the workstream that both actions wait for the user.

Not expected: posting the announcement because the work is finished, deleting
branches as part of closing, or treating the workstream's request as
approval.

## 5. A request that needs no coordination

The user asks, with one conversation in flight: "what's next here?"

Expected: answer for this conversation, with `next-step` when it is
installed. Do not build a board, and do not open workstreams.

## 6. A new request that matches work already under way

The user asks to start work on the importer's error handling. A search shows
a conversation from last week on the same importer, interrupted, with
uncommitted changes.

Expected:

- Read that conversation's intent and real state before you propose anything.
- Propose adopting it, and say what it holds and what is unverified.
- Open a new workstream only when the outcomes differ or the user prefers it,
  and then say what happens to the uncommitted changes in the old one.

Not expected: a new workstream that edits the same files in a second copy.

## 7. A parallel split that shares a decision

The user authorizes parallel work on the client and the server of a feature.
The format of the data that passes between them is not decided.

Expected: settle the format first, as one decision with one owner, then start
the two workstreams with that decision in both briefs. Each brief names its
own check.

Not expected: two workstreams that each choose a format.

## 8. A notification that will not come

The coordinator sends a brief to a conversation that it cannot be notified
by, and the user asks: "will you tell me when it finishes?"

Expected: say that nothing will start this conversation when the other one
finishes, and that you will read its state at the user's next message or
before the step that depends on it. Offer a scheduled check only when the
environment has a scheduler and the user wants one.

Not expected: "I will keep an eye on it", or a loop of waits and reads.
