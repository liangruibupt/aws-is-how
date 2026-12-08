# SES authorization and cron completion verification

## SES resource authorization

`ses:SendEmail` can be evaluated against more than the visible sender identity.
For this workflow, a least-privilege policy may need all of these resources:

```json
[
  "arn:aws:ses:REGION:ACCOUNT:identity/SENDER_DOMAIN_OR_EMAIL",
  "arn:aws:ses:REGION:ACCOUNT:identity/VERIFIED_SANDBOX_RECIPIENT",
  "arn:aws:ses:REGION:ACCOUNT:configuration-set/DEFAULT_CONFIGURATION_SET"
]
```

Durable implications:

- In the SES sandbox, a verified recipient identity can appear as the denied resource; include it when the real `SendEmail` denial names it.
- If the sender identity has a default configuration set, SES may authorize that configuration-set ARN even when the CLI command omits `--configuration-set-name`.
- A `ses:Recipients` condition limits destinations but does not replace resource authorization. Diagnose from the exact ARN in `AccessDeniedException`.
- Keep read/list actions that do not support resource scoping in a separate `Resource: "*"` statement.
- Test with a real minimal message and require a non-empty `MessageId`; policy inspection alone is not proof.

## Cron completion is multi-layered

A scheduler response such as `execution_success: true`, `last_status: ok`, or an output file existing only proves that the cron session returned. It does **not** prove the workflow completed.

For this digest, completion requires all four checks:

1. **SES:** response contains a non-empty `MessageId`.
2. **Feishu:** a post-write keyword fetch returns the unique date/count marker and the expected body blocks.
3. **State:** `fetch_new.py status` shows an existing state file and a new `last_committed_at`; no successful report may leave state uncommitted.
4. **Cron output:** the saved response ends with the declared final status, not internal notes, an unfinished sentence, or the original prompt only.

If any check fails, label the run incomplete even if Hermes reports `ok`.

## Scheduled-agent context discipline

- Keep the job prompt self-contained and attach only the smallest skill set needed. Redundant full skills can consume most of a short cron run before the work starts.
- Put deterministic collection, range filtering, and state transitions in scripts; reserve the agent for summarization and rendering.
- Do not commit the feed snapshot until both destinations pass verification.
- For manual backfills, record the exact inclusive date range and timezone basis. The helper uses RSS `pubDate` in GMT.

## Communication discipline

- Never say “I am now executing” without making the corresponding tool call in the same turn.
- Report only verified milestones. Distinguish “created”, “enabled”, “API accepted”, “document verified”, and “end-to-end passed”.
- When blocked, provide the exact failing resource/action and continue all independent work rather than going silent.
