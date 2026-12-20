# Mizan (ميزان)

A citation-backed legal and contract auditor for a small, curated set of Egyptian laws.
It answers only with what the indexed documents support — quoted verbatim and cited to the
article — and refuses when they don't cover the question.

> This is an automated reading of the documents listed, not legal advice.

**Status:** Phase 0 (scaffold). See [docs/SPEC.md](docs/SPEC.md) for the full design.

## Run locally

Requirements: Docker, GNU make, uv, Node 20+ and pnpm.

```sh
cp .env.example .env
make dev        # postgres+pgvector, redis, api, worker, web
make test       # Python + web tests
make lint       # ruff, mypy, eslint, tsc
```

- API: http://localhost:8000/health
- Web: http://localhost:3000
"# ConsultMe" 
