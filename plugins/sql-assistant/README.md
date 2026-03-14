# sql-assistant

Write, explain, optimize, debug, and convert SQL across PostgreSQL, MySQL, BigQuery, Snowflake, SQLite, SQL Server, DuckDB, and dbt.

## What it does

Your SQL pair-programmer. Handles everything from basic SELECT queries to complex analytical workloads with window functions, recursive CTEs, and cross-dialect conversions.

## Capabilities

- **Natural language → SQL** — describe what you need, get production-ready queries
- **Explain** — paste a complex query, get a plain-language walkthrough
- **Optimize** — diagnose bottlenecks, rewrite queries, recommend indexes
- **Convert** — translate between 7+ SQL dialects with semantic awareness
- **Schema design** — tables, relationships, constraints, indexes as runnable DDL
- **Migrations** — write migration scripts with rollback, flag locking operations
- **dbt** — models, snapshots, macros, schema.yml with tests
- **Debug** — fix wrong results, duplicate rows, Cartesian products

## Install

```bash
claude plugin marketplace add github:alissonlinneker/claude-skills
claude plugin install sql-assistant@alas
```

## Usage

```
> write a SQL query for top customers by revenue
> optimize this query
> explain this SQL
> convert to PostgreSQL
> design a schema for a billing system
```

Or invoke directly: `/sql-assistant`

## License

MIT
