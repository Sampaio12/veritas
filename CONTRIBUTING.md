# Contributing to Veritas

Thank you for your interest in Veritas — the pre-action claim-verification
protocol for AI agents. Veritas is not a library: it is a **protocol**
(`SKILL.md`) plus a small, standard-library-only Python tool
(`scripts/veritas_log.py`) that records verifications and measures their
effect. Contributions are welcome in both halves.

## Prerequisites

- **Python 3.9 or newer** — the log tool uses only the standard library,
  so there is nothing to install to *use* Veritas.
- **pytest** — only needed to run the test suite (it is the single
  dev dependency; the tool itself has zero dependencies).
- Any agent or editor that works with Markdown — the protocol itself is
  a document, and most contributions are document changes.

## Repository layout

| Path | What it is |
|---|---|
| `SKILL.md` | The protocol itself (in Portuguese — see *Language* below) |
| `scripts/veritas_log.py` | Executable verification registry (stdlib only) |
| `tests/test_veritas_log.py` | pytest suite for the tool (6 tests) |
| `registro/verificacoes.csv` | The live verification history |
| `references/guia-fontes.md` | Source-hierarchy guide |
| `references/banco-exemplos.md` | Worked-examples bank (≥ 2 per grade) |
| `TESTE-v3.md` | Protocol scenario battery (12 scenarios) |

## Running the tests

```bash
python3 -m pytest tests/
```

Expected: **6 passed**. If you change the protocol's behaviour, also walk
through the scenario battery in `TESTE-v3.md` (12 scenarios, including the
edge cases: unreachable primary source, conflicting official sources,
claims about the future, real urgency) and update it if your change alters
an expected outcome.

## How to contribute

This repository follows the maintainer's **D4 workflow** — nothing lands
on `main` without review:

1. **Branch** — create a branch from `main`, named after the change
   (e.g. `fix/grade-normalisation`, `docs/new-example`).
2. **Change** — keep the change small and focused. Protocol edits go to
   `SKILL.md`; tool edits go to `scripts/` **with** matching tests in
   `tests/`; new worked examples go to `references/banco-exemplos.md`.
3. **Test** — run `python3 -m pytest tests/` and, for protocol changes,
   the `TESTE-v3.md` battery. Paste the output in the pull request.
4. **Pull request** — open the PR against `main`, fill in the PR
   template, and wait for the maintainer's review and approval. PRs are
   merged only after explicit approval.

## Apply Veritas to your own contribution

This project grades claims for a living, so PRs here are held to the
protocol's own standard:

- Every factual claim in your PR description ("this fixes X", "the suite
  is green") should be backed by evidence you actually produced —
  command output, a link to the primary source, a line in the registry.
- If a claim in your change is an estimate or a third-party allegation,
  label it as such (🟡 PARTIAL / ⚪ UNVERIFIED) instead of stating it as
  fact. That is not bureaucracy; it is the entire point of this repo.
- Only the four official grades exist: ✅ VERIFIED · 🟡 PARTIAL ·
  ⚪ UNVERIFIED · 🔴 REFUTED. The log tool rejects any other grade —
  do not invent new ones in docs or code.

## Style

- **Tool code:** standard library only, no new dependencies, plain
  functions over frameworks. Match the existing style in
  `scripts/veritas_log.py`.
- **Documents:** Markdown, one idea per paragraph, examples before
  abstractions. Every rule in the protocol must be illustrated by a
  worked example somewhere in `references/`.
- **Language:** the protocol documents (`SKILL.md`, `references/`,
  `TESTE-*.md`) are written in **Portuguese**; the README leads with an
  English section. Keep each file in its established language.

## Reporting bugs and suggesting ideas

Use the issue templates (bug report / feature request). For a security
problem in the log tool, follow [SECURITY.md](SECURITY.md) instead of
opening a public issue.
