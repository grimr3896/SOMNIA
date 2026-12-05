# SOMNIA Session Protocol

This protocol implements the project continuity rule. GitHub is the source of truth.

## At the start of every session

1. Read docs/CURRENT_STATE.md first.
2. Read docs/DECISIONS.md, docs/PROGRESS_LOG.md and this file.
3. Inspect the repository's latest commit and working branch.
4. Read the documents relevant to the task.
5. Reconcile chat context against repository state; the repository wins when records conflict unless a newer explicit decision has not yet been committed.

## After every material decision

A material decision includes research scope, formal definitions, architecture, language/runtime, experiments, governance, ownership, licensing, implementation scope and conclusions from prior-art review.

1. Explain the decision and its rationale in the conversation.
2. Update the relevant document.
3. Add a dated entry to DECISIONS.md when it changes or establishes a project decision.
4. Update CURRENT_STATE.md with the new state and next actions.
5. Commit the changes to GitHub when write access is available.
6. Verify the commit and resulting file contents before claiming success.

Do not erase decision history. Supersede old decisions explicitly.

## At the end of every session

Append a dated entry to docs/PROGRESS_LOG.md recording:
- Session objective.
- Documents and sources read.
- Research actually performed and evidence gathered.
- Work completed.
- Decisions made and rationale.
- Experiments/tests and results.
- Work not completed or claims not verified.
- Open questions and risks.
- Next concrete actions.
- Verified GitHub commit SHA(s).

Update docs/CURRENT_STATE.md with:
- Work completed.
- Decisions made.
- Documents changed.
- Unresolved questions.
- Next concrete actions.
- Latest verified commit SHA.

## Integrity rules

- Never claim a file was updated or committed unless GitHub confirms it.
- Never claim literature was reviewed if only search snippets or abstracts were seen.
- Never label a proposal as a result.
- Preserve negative findings and failed experiments.
- Record sources and access dates.
- Do not make background-work promises. Work occurs during active sessions.
- Mark items proposed, researching, specified, implemented, tested, verified, deferred or rejected. Code existing is not proof that an item is complete.
