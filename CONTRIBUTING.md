# Contributing to NEXUM (`awesome-autonomus-ai-agents`)

Thank you for helping keep **NEXUM** the most accurate, well-structured directory for autonomous AI agents, frameworks, protocols, and production MCP servers.

## Inclusion Criteria (The NEXUM Standard)

Before opening a pull request, ensure your addition satisfies all four pillars:

1. **Autonomy Tier**: Demonstrates multi-step reasoning, goal decomposition, or autonomous tool execution.
2. **Modern Protocol Support**: Supports or integrates with modern agent standards (MCP, A2A, AP2, x402, AG-UI, or VLA).
3. **Community Velocity**: Active repository or production service with clear documentation and verifiable usage.
4. **Operational Safety**: Follows least-agency practices, guardrails, or OWASP ASI Top 10 alignment.

## Formatting Rules

Add your entry to the matching section (or sub-category in **§3.8 Production MCP Servers & Registry**) using this exact format:

```markdown
- **[Tool Name](https://clean.url/without-tracking)** `License` `Tag` — Concise, factual description of what it does and how agents use it.
```

### Required Checks

- **Use an em-dash (`—`)**, not a hyphen (`-`), between the badges/title and the description.
- **No tracking parameters**: Strip `?ref=`, `?utm_source=`, and similar referral query strings from URLs.
- **Valid Markdown**: Ensure all `[label](url)` links are properly closed.
- **Keep the footer last**: Never append entries after the closing `</div>` at the bottom of `Readme.md`.
- **One entry per tool**: Avoid duplicating an already-listed project.

## Local Validation

Run the zero-dependency validation script before pushing:

```bash
python scripts/validate_registry.py
python scripts/verify_links.py --only-new
```
