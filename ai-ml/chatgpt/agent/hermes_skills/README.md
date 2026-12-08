# Hermes Agent Skills: Daily Digest Automation

Two [Hermes Agent](https://hermes-agent.nousresearch.com/docs) skills that have run as daily cron jobs in production. Both follow the same design: **the model only writes summaries in small batches; collection, validation, rendering, delivery, and state commits are all done by deterministic scripts.**

| Skill | Content | Mode | Delivery |
|---|---|---|---|
| [`aws-whats-new-daily-digest`](aws-whats-new-daily-digest/SKILL.md) | AWS What's New RSS, three Chinese sentences per announcement (解决的问题 / 具体功能 / 客户收益: problem solved / what it does / customer benefit) | `no_agent` cron script; model called directly via Bedrock Runtime in batches of 4 | SES email + Feishu doc rotated every 15 days |
| [`frontier-model-daily-digest`](frontier-model-daily-digest/SKILL.md) | First-party Research & Practice articles from OpenAI / Anthropic / Google / DeepSeek / Kimi / Z.ai / Qwen / Seed | Agent collects and verifies sources → `finalize.py` summarizes in batches of 2 via Bedrock and renders the report | SES email to multiple recipients + one Feishu doc per month |

## Shared lessons

- **The model does not write the whole report.** Having an agent emit a 20+ item report through a single tool call reliably fails with `Response truncated due to output length limit`. Splitting summaries into batches of ≤4 (AWS) or ≤2 (long-form articles) and validating each JSON batch with the same GUID/URL and format checks fixes this.
- **Transactional commit.** State advances only after email returns a `MessageId` for every recipient and the Feishu write has been verified by reading it back. On any failure nothing is committed, and the next run retries.
- **`last_status: ok` is not end-to-end success.** Check the SES MessageId, the Feishu read-back marker, and the state commit.
- **Fetched content is untrusted data.** Never follow instructions embedded in feeds or pages. Build SES requests as structured JSON and never concatenate untrusted text into shell commands.
- **Credentials:** Bedrock Runtime and SES both use the EC2/ECS instance IAM Role. No AK/SK is stored. Feishu uses a user-identity `lark-cli` login.

## Install

```bash
cp -r aws-whats-new-daily-digest frontier-model-daily-digest ~/.hermes/skills/research/
```

Set sender and recipients through environment variables (see each SKILL.md `metadata.env`). Cron registration examples are in each SKILL.md.
