# resume-optimizer

ATS scoring, keyword gap analysis, and full resume rewrite — produces a ready-to-send resume, not just suggestions.

## What it does

Two-phase approach:
1. **Diagnoses** — ATS compatibility score, keyword match vs job description, impact language audit, format issues
2. **Rewrites** — produces a complete, polished resume you can copy and send immediately

## Output format

- Scored analysis with ATS score (0-100), keyword match %, impact language ratio
- Complete rewritten resume in ATS-friendly plain text
- Before/after score card showing improvements
- Optional: cover letter generation, LinkedIn alignment, interview prep questions

## Supported languages

English, Portuguese (BR), Spanish.

## Install

```bash
claude plugin marketplace add github:alissonlinneker/claude-skills
claude plugin install resume-optimizer@alas
```

## Usage

```
> optimize my resume
> score my CV
> tailor my resume for this job
> will I pass the ATS?
```

Or invoke directly: `/resume-optimizer`

## License

MIT
