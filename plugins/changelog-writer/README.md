# changelog-writer

Generate CHANGELOG.md, GitHub Release notes, and Slack summaries simultaneously from git history, PRs, or free-form descriptions.

## What it does

Transforms messy git history into polished release documentation. Produces multiple output formats in a single pass — all ready to paste with zero editing.

## Output formats

- **CHANGELOG.md** — Keep a Changelog format, suitable for committing
- **GitHub Release** — user-friendly narrative with highlights
- **Slack summary** — one-paragraph internal notification
- **Email/newsletter** — customer-facing release announcement
- **Package registry** — npm, PyPI, Cargo release notes

## Features

- Automatic conventional commit detection and categorization
- Semver bump recommendation based on change analysis
- Breaking change detection and prominent callouts
- Monorepo support with path-based filtering
- Contributor acknowledgment generation
- Existing CHANGELOG.md validation and update

## Install

```bash
claude plugin marketplace add github:alissonlinneker/claude-skills
claude plugin install changelog-writer@alas
```

## Usage

```
> write the changelog
> create release notes
> summarize these commits
> bump the version
```

Or invoke directly: `/changelog-writer`

## License

MIT
