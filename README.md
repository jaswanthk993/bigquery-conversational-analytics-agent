# Chat With Your Data using BigQuery Agents & Antigravity IDE

A conversational analytics layer over historical orders and customer-allergen data, answering natural-language business questions like 'top 5 products bought by customers with a dairy allergy' with generated SQL.

> Part 5 of 5 in the **Agentic Data Cloud** series (Froyo franchise case study),
> adapted from the Google Cloud codelab into a standalone, runnable local project.
> Original codelab: [Session 05: Chat With Your Data using BigQuery Agents & Antigravity IDE](https://codelabs.developers.google.com/data-agents-in-agy-and-bq)

## Series
1. [Turn Dark Data into Structured Gold](https://github.com/jaswanthk993/dark-data-to-structured-gold)
2. [Zero ETL Data Federation from BigQuery to AlloyDB](https://github.com/jaswanthk993/bq-alloydb-zero-etl-federation)
3. [Power Your Agentic System with HTAP in AlloyDB](https://github.com/jaswanthk993/froyo-agentic-htap-app)
4. [Agent Evaluation with Gemini Agent Eval API](https://github.com/jaswanthk993/agent-eval-pipeline)
5. [Chat With Your Data using BigQuery Agents & Antigravity IDE](https://github.com/jaswanthk993/bigquery-conversational-analytics-agent)

## Tech Stack
- Conversational Analytics
- NL-to-SQL
- BigQuery Agents pattern
- Python

## Architecture

```mermaid
graph LR
  A[Natural Language Question] --> B[Intent Matcher]
  B --> C[Generated SQL]
  C --> D[(orders / order_items / customer_allergen_data)]
  D --> E[Answer + Table]
```

## What it does
Adds historical `orders`, `order_items`, and `customer_allergen_data` tables (as the codelab does for its analytics finale) and a small NL-to-SQL layer that recognises a handful of business questions -- allergen lookups, top-N products for a given allergy segment, and a simple demand trend -- and answers them with both the generated SQL and the result table.

## Running locally

```bash
git clone https://github.com/jaswanthk993/bigquery-conversational-analytics-agent.git
cd bigquery-conversational-analytics-agent
pip install -r requirements.txt
python seed.py
python chat_with_data.py "top 5 products bought by customers with a dairy allergy"
```

## Production deployment note
Production version publishes a BigQuery Data Agent (Gemini Data Analytics) over the same tables, accessible from BigQuery Studio, the Antigravity IDE's Data Agent Kit, the Conversational Analytics API, and Data Studio dashboards.

## License
MIT — see [LICENSE](LICENSE).
