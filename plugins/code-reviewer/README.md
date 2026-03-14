# code-reviewer

Senior-engineer-quality code reviews with severity levels, line references, fix snippets, and security checklists.

## What it does

Produces structured, actionable code reviews — not vague commentary. Every issue includes a severity level, exact file:line location, and a concrete fix suggestion.

## Output format

- Severity-ranked issue table (Critical → Informational)
- Before/after refactor suggestions with diff blocks
- "What's working well" section with specific praise
- Security checklist for sensitive code
- Summary dashboard with verdict (Ship as-is / Ship with fixes / Needs revision)

## Supported languages

JavaScript/TypeScript, Python, Go, Rust, Java/Kotlin, C/C++, Ruby, PHP, Swift, SQL, Shell scripts, Infrastructure (Terraform, Dockerfile, YAML).

## Install

```bash
claude plugin marketplace add github:alissonlinneker/claude-skills
claude plugin install code-reviewer@alas
```

## Usage

```
> review my code
> check this PR
> find bugs in this file
> roast my code
```

Or invoke directly: `/code-reviewer`

## License

MIT
