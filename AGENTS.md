# AGENTS.md

Guidance for AI coding agents (Claude Code, Codex, Copilot, Cursor and others) working in this repository.

## Purpose

CopperNick Vision is an AI-native cyclone impact and infrastructure vulnerability forecaster with a passive sky-scanning early-warning subsystem (Build with AI: Code for Communities, Google Cloud). It is deployed on Cloud Run.

## Repository map

- `src/coppernick/`: the package: agent, router, RAG corpus/store/retrieval, data sources (IBTrACS, Open-Meteo), camera ingest, night-sky subsystem
- `tests/`: pytest suites, one per module (`test_<module>.py`)
- `docs/ARCHITECTURE.md`: architecture
- `Dockerfile`, `.gcloudignore`: container and Cloud Run deploy
- `.env.example`: environment variable names. The app reads `os.environ` and does not load `.env` itself, so export the values into your shell (for example `set -a; . ./.env; set +a`) before starting it

## Commands

```bash
pip install -e ".[dev]"
pytest
```

## CI

CodeQL runs on pushes to `master`, on pull requests targeting `master`, weekly and by manual dispatch; pushing a feature branch alone does not trigger a scan. `ci.yml` runs pytest on every pull request and on `master`, from the hash-locked `requirements-dev.txt`; regenerate that file with the command in its header when `pyproject.toml` changes.

## Rules

- Keep secrets in `.env` (git-ignored) or Cloud Run settings; `.env.example` lists names only.
- External data sources are mocked in tests (respx); do not make tests depend on live APIs.
- Never commit secrets, tokens or `.env` files; document new variables by name only.
- Keep changes small and focused; match the style of the surrounding code.

## Further reading

- `docs/ARCHITECTURE.md`
- `README.md`: live URL and API docs
