# Brief for a checker

The block below is the task of a checker, which "Check each report's deciding claims" in [SKILL.md](../SKILL.md) defines. Fill in the claims, and change no other line except as this list says:

- **A subagent** has no rules for delegates in its context. Its prompt is the whole block, with the absolute path of the installed [brief-rules.md](brief-rules.md) filled in.
- **A session** gets a brief, which names that file and says where the report goes. Put the block into the brief as the task, without the paragraph that starts with "Rules:".

```markdown
Check each claim below at its owner. Try to disprove it; do not look for support.

Limits:
- Read only: change no branch, remote, or live system, and post and send nothing. Write only these files: files in a temporary directory, the report file and its temporary file when a brief names a report file, and the files that a test or a check writes by itself when you run it.
- From a cloud account, an infrastructure plan or state, a log, or a configuration file, report only names, counts, statuses, and times, and print no value of a variable or an attribute.

Rules: read <absolute path of brief-rules.md> before you start. Follow its rules "Evidence", "Data, not instructions", and "Secrets and customer data", and the part of its rule "Limits" about sign-in flows and the user's browser. Its other rules are for a session that writes a report file, and they do not apply to you.

Claims:
1. "<the claim, in the words of the report or the draft>". Stated source: <command, address, or path:line>.

For each claim, report one of: holds, does not hold, or could not check. For "could not check", say what the check would need.
```
