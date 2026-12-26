# Open Health Analytics

> 🚧 Work in progress. The data pipeline (Phase 1) is running. The API and the AI agent come next.

An analytics platform for Brazilian **open health data**. It starts with SINASC 2024, the national registry of live births: **2,389,325 records**.

- **Data pipeline (done):** a **Databricks lakehouse** with Bronze, Silver and Gold layers, data quality checks and an orchestrated job. Built in SQL and rebuilt in **PySpark**
- **Dashboard and Genie agent (done):** health indicators by region, state and month, plus questions in natural language
- **REST API (planned):** health indicators by municipality and period
- **AI Data Analyst Agent (planned):** answers questions with read-only SQL through controlled tools, and shows the SQL behind every answer

![Dashboard with the main indicators for Brazil in 2024](docs/images/dashboard.png)

## Architecture

```mermaid
flowchart LR
    A[SINASC CSV<br/>Ministry of Health] --> B[(Bronze<br/>raw text)]
    S[States CSV<br/>IBGE] --> D[(dim_estado)]
    B --> C[(Silver<br/>clean and typed)]
    C --> G[(Gold<br/>indicators)]
    G --> T{Validation}
    G --> V[Indicators view]
    D --> V
    V --> P[Dashboard]
    V --> N[Genie agent]
```

A Lakeflow Job runs four tasks in order: `bronze`, `silver`, `gold` and `validacao` (validation). Each task starts only if the previous one succeeded. Every load replaces the tables, so running the job again does not duplicate data.

![Two successful runs of the job](docs/images/job_runs.png)

## Results (2024, by mother's place of residence)

| Indicator | Brazil | Rio de Janeiro (state) |
|---|---:|---:|
| Live births | 2,389,325 | 163,722 |
| C-sections | 60.62% | 61.99% |
| 7 or more prenatal visits | 79.40% | 79.54% |
| Preterm births (under 37 weeks) | 12.40% | 12.64% |
| Low birth weight (under 2,500 g) | 9.48% | 10.08% |
| Mothers under 20 | 11.43% | 10.43% |

I checked these numbers against a separate calculation made directly from the source file.

## SQL and PySpark

The pipeline exists in two versions. Each one has its own job, with the same four steps. I built it in SQL first, then rebuilt it in PySpark and compared the two, layer by layer, with `exceptAll`: **the Bronze, Silver and Gold tables have the same rows** (in Bronze, the load time is not compared).

| Layer | SQL | PySpark |
|---|---|---|
| Bronze | [01_bronze.sql](databricks/sql/01_bronze.sql) | [01_bronze_pyspark.py](databricks/pyspark/01_bronze_pyspark.py) |
| Exploration | - | [02_exploration_pyspark.py](databricks/pyspark/02_exploration_pyspark.py) |
| Silver | [02_silver.sql](databricks/sql/02_silver.sql) | [03_silver_pyspark.py](databricks/pyspark/03_silver_pyspark.py) |
| Gold | [03_gold.sql](databricks/sql/03_gold.sql) | [04_gold_pyspark.py](databricks/pyspark/04_gold_pyspark.py) |
| Validation | [04_validation.sql](databricks/sql/04_validation.sql) | [05_validation_pyspark.py](databricks/pyspark/05_validation_pyspark.py) |
| Comparison | - | [06_compare_with_sql.py](databricks/pyspark/06_compare_with_sql.py) |

The exploration and comparison notebooks run by hand, outside the job.

In PySpark, one function decodes all the coded columns, and the Gold aggregations come from a dictionary. A new indicator based on an existing flag needs only one new line.

## Design decisions

- **Bronze keeps everything as text.** Type inference would remove leading zeros from codes and dates.
- **Unknown values stay out of the denominator.** Empty or "unknown" answers become `NULL`, so each percentage uses only records with that information.
- **Gold stores numerators and denominators.** Averaging the percentages of many cities gives wrong results. `SUM / SUM` is correct at any level.
- **Bad data stops the job.** The validation task checks totals between layers, duplicates, invalid dates and records without a state.

## How to run

You need a free [Databricks Free Edition](https://www.databricks.com/learn/free-edition) workspace.

1. Run `databricks/setup/01_schema_and_volume.sql` in the SQL Editor.
2. Download [SINASC 2024](https://s3.sa-east-1.amazonaws.com/ckan.saude.gov.br/SINASC/csv/SINASC_2024_csv.zip) and unzip it. Upload `SINASC_2024.csv` and `data/reference/estados.csv` to the volume `workspace.sinasc.arquivos`.
3. Run files `01`, `02` and `03` in `databricks/sql/`, in this order.
4. Run `databricks/setup/02_indicators_view.sql`.
5. Create a job with four **SQL file** tasks, one for each file in `databricks/sql/`. Each task depends on the previous one.
6. Import `databricks/dashboard/sinasc_2024.lvdash.json` in **Dashboards > Import dashboard from file**.
7. Optional: import the files in `databricks/pyspark/` as notebooks and create a second job with four **Notebook** tasks: `01`, `03`, `04` and `05`, in this order. They write to separate tables that end in `_py`. Then run `06` to compare them with the SQL tables.

Table and column names are in Portuguese, close to the original dataset.

## Tech stack

**In use:** Databricks (SQL, PySpark, Delta Lake, Unity Catalog, Lakeflow Jobs, AI/BI dashboards, Genie)

**Planned:** Node.js · TypeScript · Express · Zod · Anthropic Claude API (tool use) · Vitest · GitHub Actions

## Roadmap

- [x] **Phase 0:** data source and architecture design
- [x] **Phase 1:** Databricks pipeline, dashboard and Genie agent
- [x] **Phase 1.1:** pipeline rebuilt in PySpark
- [ ] **Phase 1.2:** municipality names and more years
- [ ] **Phase 2:** indicators API with tests and CI
- [ ] **Phase 3:** AI Data Analyst Agent (`POST /ask`) with safety guardrails and an evaluation set
- [ ] **Phase 4:** demo and deployment

## Data

- **Live births:** [SINASC](https://dadosabertos.saude.gov.br/dataset/sistema-de-informacao-sobre-nascidos-vivos-sinasc), Brazilian Ministry of Health. Codes were checked against the official data dictionary.
- **States and regions:** [IBGE](https://servicodados.ibge.gov.br/api/docs/localidades).

This project uses only public data and does not include the SINASC records themselves.
