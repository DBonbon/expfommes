# Context Management

- Do not rely on chat history.
- Reload relevant artifacts before each pass.
- Compress after each pass.
- Keep evidence traceable.

## Context budget

- Maximum ~50 files read per pass.
- On reaching the budget: stop, summarize findings into the target Discovery artifact, discard raw file contents from working context, then continue with a fresh pass if more remains.
- A pass that would require reading more than 50 files should be split into multiple Work Packages before it starts, not mid-pass.
- Rationale: the repository becomes a hierarchy of summaries rather than one large context.
