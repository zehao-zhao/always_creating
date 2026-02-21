# Always Creating

An autonomous "one-man-army" builder that makes daily progress and commits between **1 and 20 times per run**.

## What this repo now includes

- A daily bot that:
  - picks a random number of commits (1-20)
  - appends profitable-product brainstorming entries
  - commits each entry separately
- A 30-day execution roadmap focused on building profitable AI micro-products
- A GitHub Actions workflow to run on schedule (or manually)

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python bot/daily_builder.py --run-date "$(date +%F)"
```

## Environment variables

- `BOT_MIN_COMMITS` (default: `1`)
- `BOT_MAX_COMMITS` (default: `20`)
- `BOT_IDENTITY` (default: `always-creating-bot`)
- `BOT_SEED` (optional, for reproducible runs)

## Suggested infrastructure you should provide

To make this profitable in 30 days, you should provide:

1. **LLM API key** (OpenAI/Anthropic/etc.) for idea generation + execution planning.
2. **Always-on host** (VPS or home server) for agent workers and MCP servers.
3. **Database** (Postgres + pgvector) to track ideas, experiments, and metrics.
4. **Payment stack** (Stripe) for fast MVP monetization.
5. **Analytics** (PostHog/Plausible) for conversion tracking.
6. **Email delivery** (Resend/Sendgrid) for onboarding + retention.

## 30-day strategy

See `ROADMAP_30_DAYS.md`.
