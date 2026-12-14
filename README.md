# Open Health Analytics

> 🚧 Work in progress — built in public, step by step.

An analytics platform for Brazilian **open health data** (OpenDataSUS — SINASC, live births):

- **ETL pipeline:** downloads, cleans and loads public CSV files into a **PostgreSQL star schema**
- **REST API:** serves health indicators (prenatal care, birth weight, C-section rate, maternal age…) by municipality and period
- **AI Data Analyst Agent:** answers questions in natural language using **read-only SQL through controlled tools**, and shows the SQL and the data behind every answer

## Tech stack

Node.js · TypeScript · Express · Zod · PostgreSQL · Anthropic Claude API (tool use) · Vitest · GitHub Actions

## Roadmap

- [ ] **Phase 0:** data source and star schema design
- [ ] **Phase 1:** idempotent ETL pipeline
- [ ] **Phase 2:** indicators API with tests and CI
- [ ] **Phase 3:** AI Data Analyst Agent (`POST /ask`) with safety guardrails and an evaluation set
- [ ] **Phase 4:** demo and deployment

## Data

This project uses only public, anonymized data from the Brazilian Ministry of Health (OpenDataSUS). It contains no personal or confidential data.
