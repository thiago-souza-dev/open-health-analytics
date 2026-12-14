# CLAUDE.md

## What this project is

**Open Health Analytics**: a public portfolio project built with Brazilian open health data (OpenDataSUS — SINASC, live births).

1. **ETL**: download the CSV, clean it and load it into a PostgreSQL star schema. The load is idempotent and logged.
2. **API**: a REST API that serves health indicators, with filters by municipality and period.
3. **AI agent**: `POST /ask` answers questions in natural language. It reaches the database only through controlled tools and runs read-only SQL.
4. **Demo**: a simple web page or CLI, deployed, with an English README.

The roadmap is in `README.md`. The detailed plan is kept in the owner's private planning notes.

## Stack

Node.js 22 + TypeScript, Express, Zod, `pg` with SQL written by hand, SQL migrations in `db/migrations/`, `csv-parse`, the Anthropic TypeScript SDK for the agent, Vitest + Supertest, and GitHub Actions.

Local database: the PostgreSQL 17 Windows service, since Docker is not installed. CI database: a `postgres:17` service container.

## Rules for Claude

- **The owner writes the core code**: ETL, schema, endpoints and tests. Claude reviews it, explains decisions in Portuguese and proposes small challenges. Claude may write boilerplate (configs, CI) and teaches the agent part in pairs. Do not generate large features without being asked.
- The owner codes in Node.js/TypeScript. Do not switch to Python.
- Code, comments, commits, README and issues are written in **English**: simple and clear, because it is also English practice.
- **Data**: only open or synthetic data. Never use data from employers or clients.
- **Secrets** live only in `.env`, which is never committed. Keep `.env.example` up to date.
- **Agent safety**: the agent uses a read-only DB role, allows only `SELECT` statements, never runs several statements at once, and has a statement timeout and a row limit. Every question, the SQL generated, latency and cost are logged.
- Before writing code that uses the Claude API, check the `claude-api` skill for current model names and prices.
- Every change comes with tests. `npm test` must pass before a commit.
