# AI E-commerce Intelligence Platform

An AI-powered e-commerce analytics platform designed to transform raw business data into meaningful insights, forecasts and evidence-based answers.

## Project Overview

The platform aims to work as an intelligent data analyst for e-commerce businesses. Users will eventually be able to ask business questions in natural language and receive answers supported by actual data analysis, machine learning and customer review information.

The project is being developed incrementally as a learning and portfolio project.

## Project Objectives

- Analyse e-commerce sales, customers, products and orders.
- Identify business trends and patterns.
- Forecast weekly revenue across product categories.
- Analyse customer reviews and sentiment.
- Retrieve relevant information from business documents.
- Answer natural-language business questions using reliable data.
- Generate visualisations and actionable insights.

**Core principle:** Python and SQL perform calculations. The AI model explains the results rather than inventing numerical answers.

## Planned Technology Stack

| Area | Technologies |
|---|---|
| Programming | Python |
| Data analysis | Pandas, NumPy |
| Visualisation | Matplotlib, Plotly |
| Machine learning | Scikit-learn |
| NLP | Hugging Face Transformers |
| Database | PostgreSQL |
| Vector database | ChromaDB |
| Backend | FastAPI |
| Frontend | Streamlit |
| AI orchestration | LangChain |
| Cache | Redis |
| Testing | Pytest |
| Deployment | Docker |

## Planned System Architecture

The intended architecture will follow this general flow:

1. Users interact with the Streamlit interface.
2. FastAPI handles application requests.
3. The AI agent identifies the appropriate task.
4. Python, SQL, machine learning and retrieval tools perform the required operations.
5. The language model explains the results.
6. The application presents answers and visualisations.

PostgreSQL will store structured business data, while ChromaDB will support retrieval from unstructured documents.

## Repository Structure

```text
ecom-intelligence/
│
├── data/
│   ├── raw/
│   ├── processed/
│   ├── kb/
│   ├── sample_orders.csv
│   └── test_orders.csv
│
├── notebooks/
│
├── src/
│   ├── ml/
│   ├── nlp/
│   ├── db/
│   ├── rag/
│   └── agent/
│
├── scripts/
│   └── stage1_summary.py
│
├── output/
│   └── summary.json
│
├── practice/
├── app/
├── ui/
├── eval/
├── tests/
├── sql/
│   └── queries/
├── docs/
├── reports/
│   └── figures/
│
├── .env.example
├── .gitignore
└── README.md
```

## Implemented Features

### Revenue Summary Analysis

A Python-based revenue analysis script processes e-commerce order data from CSV files and generates a structured JSON summary.

**Metrics calculated:**

- Total revenue across all order rows.
- Average order value based on unique order IDs.
- Top five products ranked by revenue.
- Monthly sales grouped by year and month.
- Units sold per product.

**Implementation details:**

- CSV processing using Python's `csv.DictReader`.
- Revenue aggregation using `collections.defaultdict`.
- Product unit counting using `collections.Counter`.
- Date parsing and monthly grouping using `datetime`.
- JSON output generation using Python's `json` module.
- Input validation and error handling.

### How to Run the Revenue Summary Script

Run the script using the default sample dataset:

```powershell
.\.venv\Scripts\python.exe scripts\stage1_summary.py
```

Run it using the five-row test dataset:

```powershell
.\.venv\Scripts\python.exe scripts\stage1_summary.py data\test_orders.csv
```

The generated summary is saved to:

```text
output/summary.json
```

The output contains the following keys:

- `total_revenue`
- `avg_order_value`
- `top_products`
- `monthly_sales`

## Development Roadmap

The project development is organised into the following phases:

| Phase | Focus |
|---|---|
| 1 | Python foundations |
| 2 | Data science and exploratory data analysis |
| 3 | Machine learning and revenue forecasting |
| 4 | Natural Language Processing |
| 5 | PostgreSQL and database management |
| 6 | Retrieval-Augmented Generation |
| 7 | AI agent development |
| 8 | Backend API and frontend development |
| 9 | Testing and evaluation |
| 10 | Deployment and documentation |

## Current Development Status

**Status:** Active Development

- [x] Initial repository structure created.
- [x] Git repository connected to GitHub.
- [x] Python virtual environment configured.
- [x] Python fundamentals and practice exercises.
- [x] CSV and JSON data processing.
- [x] Basic Python classes and modules.
- [x] Revenue summary analysis script.
- [x] Total revenue and average order value calculations.
- [x] Top product and monthly sales analysis.
- [x] Test dataset verification.
- [x] JSON output generation and validation.

**Upcoming development areas:**

- Data cleaning and exploratory data analysis.
- Statistical analysis and visualisation.
- Machine learning and revenue forecasting.
- NLP and customer sentiment analysis.
- Database integration.
- RAG pipeline and AI agent development.
- API, frontend and deployment.

The complete AI-powered application is still under development. Planned features are not presented as completed functionality.

## Dataset

The project plans to use the public Olist Brazilian E-Commerce