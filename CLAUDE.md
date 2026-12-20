# Mizan
Spec: docs/SPEC.md (source of truth). Decisions: docs/adr/.
## Commands
make dev | make test | make lint | make eval SPLIT=dev
## Rules
- One phase at a time; plan first; stop at the phase's acceptance criteria.
- Never show a quote that has not passed verify/check_quotes.py.
- All Arabic matching goes through text/arabic.py; never normalize ad hoc.
- Outcome decisions (answer / ask / refuse) are plain code, not prompts.
- Never use the eval test split for tuning; never call real LLMs in unit tests.
- User contracts are private: no logging of full text, no use in evals.
## Working style
- The owner is building this to learn: explain non-obvious choices, surface decisions with a recommendation, and wait for their call.
- Python 3.12, managed by uv (services/core). Web: Next.js + pnpm (apps/web).
- Each phase adds its own Alembic migration; don't create tables ahead of the phase that needs them.
