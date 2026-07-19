# alas — Claude Code Skills

Professional-grade skills for [Claude Code](https://docs.anthropic.com/en/docs/claude-code). Each skill is a standalone plugin you can install individually.

## Skills

| Skill | Description | Install |
|-------|-------------|---------|
| **code-reviewer** | Senior-engineer-quality code reviews with severity levels, line references, fix snippets, and security checklists | `claude plugin install code-reviewer@alas` |
| **resume-optimizer** | ATS scoring, keyword gap analysis, and full resume rewrite — produces a ready-to-send resume | `claude plugin install resume-optimizer@alas` |
| **sql-assistant** | Write, explain, optimize, debug, and convert SQL across 7 dialects + dbt | `claude plugin install sql-assistant@alas` |
| **changelog-writer** | Generate CHANGELOG.md, GitHub Release notes, and Slack summaries from git history | `claude plugin install changelog-writer@alas` |
| **hermes-tweet** | Hermes Agent X/Twitter setup, read workflows, and guarded actions | `claude plugin install hermes-tweet@alas` |

## Quick Start

```bash
# Add the marketplace
claude plugin marketplace add github:alissonlinneker/claude-skills

# Install the skills you want
claude plugin install code-reviewer@alas
claude plugin install resume-optimizer@alas
claude plugin install sql-assistant@alas
claude plugin install changelog-writer@alas
claude plugin install hermes-tweet@alas
```

## Usage

Each skill activates automatically when you use relevant trigger phrases:

```
# Code Reviewer
> review my code
> check this PR
> find bugs in this file

# Resume Optimizer
> optimize my resume
> score my CV
> tailor my resume for this job

# SQL Assistant
> write a SQL query for...
> optimize this query
> explain this SQL
> convert to PostgreSQL

# Changelog Writer
> write the changelog
> create release notes
> summarize these commits

# Hermes Tweet
> install Hermes Tweet
> add Twitter tools to Hermes Agent
> use tweet_read from Hermes
```

## Skill Details

### code-reviewer

Produces structured, actionable code reviews with a severity-ranked issue table, before/after fix snippets, security checklists, and a "what's working well" section. Supports every major language and framework. Output is designed to be screenshot-worthy.

**Invoke:** `/code-reviewer` or just paste code and ask for a review.

---

### resume-optimizer

Two-phase approach: first scores your resume (ATS compatibility, keyword match, impact language audit), then produces a complete rewrite you can copy and send immediately. Supports English, Portuguese, and Spanish.

**Invoke:** `/resume-optimizer` or paste your resume and a job description.

---

### sql-assistant

Your SQL pair-programmer. Writes production-grade queries from natural language, explains complex queries in plain terms, optimizes slow queries with index recommendations, converts between dialects (PostgreSQL, MySQL, BigQuery, Snowflake, SQLite, SQL Server, DuckDB), designs schemas, writes migrations with rollback scripts, and generates dbt models.

**Invoke:** `/sql-assistant` or just ask any SQL question.

---

### changelog-writer

Transforms messy git history into polished release documentation. Produces three formats simultaneously: CHANGELOG.md (Keep a Changelog), GitHub Release notes (user-friendly), and Slack summary (internal). Handles conventional commits, suggests semver bumps, and detects breaking changes automatically.

**Invoke:** `/changelog-writer` or paste a git log.

---

### hermes-tweet

Installs and operates Hermes Tweet as the Hermes Agent plugin for X/Twitter exploration, read workflows, and explicitly gated actions through Xquik. Documents the Hermes runtime install path, `XQUIK_API_KEY` setup, `tweet_explore` and `tweet_read` ordering, and the `HERMES_TWEET_ENABLE_ACTIONS` action gate.

**Invoke:** `/hermes-tweet` or ask to install Hermes Tweet, add Twitter tools to Hermes Agent, or use `tweet_read` from Hermes.

## Star History

<a href="https://www.star-history.com/?repos=alissonlinneker%2Fclaude-skills&type=date&legend=bottom-right">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/image?repos=alissonlinneker/claude-skills&type=date&theme=dark&legend=bottom-right" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/image?repos=alissonlinneker/claude-skills&type=date&legend=bottom-right" />
   <img alt="Star History Chart" src="https://api.star-history.com/image?repos=alissonlinneker/claude-skills&type=date&legend=bottom-right" />
 </picture>
</a>

## License

MIT
