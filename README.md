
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
│   └── kb/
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
├── app/
├── ui/
├── eval/
├── tests/
├── sql/
│   └── queries/
├── docs/
├── reports/
│   └── figures/
├── scripts/
├── practice/
│
├── .env.example
├── .gitignore
└── README.md
```

## Development Roadmap

The project is planned across 62 development days.

| Phase | Focus | Days |
|---|---|---|
| 1 | Python foundations | 1–5 |
| 2 | Data science and EDA | 6–12 |
| 3 | Machine learning and forecasting | 13–19 |
| 4 | Natural Language Processing | 20–25 |
| 5 | PostgreSQL and databases | 26–31 |
| 6 | Retrieval-Augmented Generation | 32–38 |
| 7 | AI agent development | 39–44 |
| 8 | Backend API and frontend | 45–53 |
| 9 | Testing and evaluation | 54–56 |
| 10 | Deployment and documentation | 57–62 |

## Current Development Status

**Current stage:** Day 1 – Project setup and environment configuration.

- [x] Initial repository structure created.
- [x] Git repository connected.
- [x] Python virtual environment created.
- [ ] Day 1 configuration and verification.
- [ ] Python foundations.
- [ ] Data analysis and subsequent development phases.

No machine learning, RAG or AI-agent functionality is claimed to be implemented at this stage.

## Dataset

The project plans to use the public Olist Brazilian E-Commerce dataset for its data analysis and machine learning components.

Dataset preparation and exploration will be carried out in the data science phase.

## Development Philosophy

- Build incrementally.
- Keep the code modular and maintainable.
- Validate numerical results using Python and SQL.
- Protect credentials and sensitive configuration.
- Test functionality before considering a feature complete.

---

**Project:** AI E-commerce Intelligence Platform
**Status:** In Development
