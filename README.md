# Data Insight AI — Revision 1

## Status: superseded

This repository preserves an earlier implementation of the project now maintained as [Data Insight AI](https://github.com/Sembla/Data-insight-ai).

Revision 1 demonstrated the initial Streamlit interface and local/LLM question flow, but it did not provide the validation, privacy boundary or automated tests expected from the current portfolio version. It is retained as a transparent record of the project's evolution and is no longer presented as an active project.

The maintained repository now includes:

- A separated and testable analytics core.
- Schema and value validation with explicit errors.
- Deterministic local answers that work without an API key.
- An optional LLM adapter that receives aggregate metrics instead of raw transaction rows.
- Automated tests for KPI calculations, filters and privacy boundaries.
- A GitHub Actions workflow and complete execution instructions.

Continue to the maintained project:

**[Data Insight AI](https://github.com/Sembla/Data-insight-ai)**

> Both repositories use synthetic data. Neither should be treated as a production analytics or financial decision system.
