# CLAUDE.md

## What this project is

**Open Health Analytics**: a public portfolio project built with Brazilian open health data (OpenDataSUS — SINASC, live births).

1. **Data pipeline**: a Databricks lakehouse with Bronze, Silver and Gold layers, data quality checks, an orchestrated job, a dashboard and a Genie agent. Runs can be repeated without duplicating data.
2. **API**: a REST API that serves health indicators, with filters by municipality and period.
3. **AI agent**: `POST /ask` answers questions in natural language. It reaches the data only through controlled tools and runs read-only SQL.
4. **Demo**: a simple web page or CLI, deployed, with an English README.

The roadmap is in `README.md`. The detailed plan is kept in the owner's private planning notes.

## Stack

**Data:** Databricks Free Edition (SQL, Delta Lake, Unity Catalog, Lakeflow Jobs, AI/BI dashboard, Genie). PySpark is added step by step.

**API and agent:** Node.js 22 + TypeScript, Express, Zod, the Anthropic TypeScript SDK for the agent, Vitest + Supertest, and GitHub Actions.

How the API reads the Gold layer (SQL warehouse or an exported copy) is decided at the start of Phase 2. Free Edition has a daily quota, a single SQL warehouse and does not allow commercial use.

## Rules for Claude

- **The owner writes the core code**: endpoints and tests, and leads the Databricks work. Claude reviews it, explains decisions in Portuguese and proposes small challenges. Claude may write SQL and dashboards when the owner asks, and boilerplate (configs, CI) and teaches the agent part in pairs. Do not generate large features without being asked.
- The API and the agent are in Node.js/TypeScript. Python is used only for PySpark in Databricks.
- Code, comments, commits, README and issues are written in **English**: simple and clear, because it is also English practice.
- **Data**: only open or synthetic data. Never use data from employers or clients.
- **Secrets** live only in `.env`, which is never committed. Keep `.env.example` up to date.
- **Agent safety**: the agent has read-only access to the analytics views, allows only `SELECT` statements, never runs several statements at once, and has a statement timeout and a row limit. Every question, the SQL generated, latency and cost are logged.
- Before writing code that uses the Claude API, check the `claude-api` skill for current model names and prices.
- Every change comes with tests. `npm test` must pass before a commit.
