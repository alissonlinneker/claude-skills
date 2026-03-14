# Design: alas — Claude Code Skills Marketplace

**Date:** 2026-03-14
**Author:** Alisson Linneker

## Decision

Multi-plugin marketplace monorepo (trailofbits/skills pattern) in the `alissonlinneker/claude-skills` repository.

## Context

- Marketplace name: `alas`
- Repository: `github.com/alissonlinneker/claude-skills`
- Each plugin is independent and individually installable
- Shield remains in its own repo (`shield-claude-skill`)

## Architecture

```
claude-skills/
├── .claude-plugin/
│   └── marketplace.json          ← lists all plugins
├── plugins/
│   ├── code-reviewer/
│   │   ├── .claude-plugin/plugin.json
│   │   ├── skills/code-reviewer/SKILL.md
│   │   └── README.md
│   ├── resume-optimizer/
│   │   ├── .claude-plugin/plugin.json
│   │   ├── skills/resume-optimizer/SKILL.md
│   │   └── README.md
│   ├── sql-assistant/
│   │   ├── .claude-plugin/plugin.json
│   │   ├── skills/sql-assistant/SKILL.md
│   │   └── README.md
│   └── changelog-writer/
│       ├── .claude-plugin/plugin.json
│       ├── skills/changelog-writer/SKILL.md
│       └── README.md
├── README.md
├── LICENSE
└── docs/plans/
```

## Installation

```bash
claude plugin marketplace add github:alissonlinneker/claude-skills
claude plugin install code-reviewer@alas
```

## Initial Skills

| Plugin | Audience | Differentiator |
|--------|----------|----------------|
| code-reviewer | Developers | Structured report with severity, fix snippets, and "what's working well" section |
| resume-optimizer | Any professional | ATS score + complete rewrite ready to send |
| sql-assistant | Devs, analysts, PMs | Goes beyond "write query": optimizes, converts dialects, generates dbt |
| changelog-writer | Developers | 3 simultaneous formats (CHANGELOG.md, GitHub Release, Slack) |

## Pattern Followed

Multi-plugin marketplace model (same as `trailofbits/skills`):
- Single `marketplace.json` at root listing all plugins
- Each plugin has its own `.claude-plugin/plugin.json`
- Plugins reference skills at `skills/<name>/SKILL.md`
- Users install individual plugins via `@alas`

## Alternatives Considered

1. **Individual repositories** — discarded: fragments discovery, more repos to maintain
2. **Single-plugin (superpowers pattern)** — discarded: skills are independent, don't form a cohesive workflow
3. **Multi-plugin monorepo** — chosen: best combination of centralized discovery + granular installation
