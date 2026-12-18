# Security Policy

## What "security" means for Veritas

Veritas is a verification **protocol** (a Markdown skill) plus one small
executable component: `scripts/veritas_log.py`, a standard-library-only
Python tool that appends to and summarises a CSV registry. There is no
server, no network access and no credential handling in this project.

Security-relevant problems here are therefore things like:

- a crafted CSV or command-line input that makes `veritas_log.py`
  execute unintended code, corrupt the registry, or write outside the
  registry file it was pointed at;
- a defect that lets an **invalid grade** enter the registry (the tool
  exists to keep the record trustworthy — silently accepting a made-up
  grade is a data-integrity bug, not a cosmetic one);
- misleading protocol text that would cause an agent to treat an
  unverified claim as verified.

## Supported versions

| Version | Supported |
|---|---|
| 3.x (current release: v3.0.0) | ✅ Yes |
| < 3.0 | ❌ No — the protocol and the registry format changed in v3 |

## Reporting a vulnerability

**Do not open a public issue with the details.** Report privately
through this repository's **GitHub Security Advisories**
(*Security → Advisories → Report a vulnerability*), so the problem can
be fixed before it is disclosed.

Please include: what you found, the exact input or steps that trigger
it, and the effect you observed. If the issue is in the protocol text
rather than the tool, quote the passage and explain the action it would
wrongly sustain.

## Response expectations

Veritas is maintained by one person on a best-effort basis. The goal is
to **acknowledge a private report within 7 days** and to agree on a
disclosure timeline with the reporter — this is an aspiration, not a
guaranteed SLA. Critical integrity problems in the registry tool take
priority over everything else.

## A note on scope

Veritas grades confidence in claims; it does not certify that a verified
claim makes an action *safe* — only that the claim passed its primary
source at the recorded date and scope. Using the protocol never replaces
your own judgement about the action itself.
