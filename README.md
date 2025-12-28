# Real Estate Listings Data Pipeline

This project demonstrates a production-style, configuration-driven data pipeline
for collecting, updating, and querying residential real estate listings data.

The pipeline is designed to:
- Collect property listings from Redfin (extensible to other sources)
- Track new listings and status changes over time (active, pending, sold)
- Store data in a query-friendly format
- Support daily automated runs without code changes

This repository is built as a portfolio project to showcase real-world
data scraping and data engineering workflows using a serverless-style architecture.

---

## High-Level Architecture (Conceptual)

- Configurations stored as CSV files
- Daily scraping job reads configs and collects listings
- Data is normalized and written to a staging layer
- Latest records are merged into a unified listings table
- Final data is queryable using SQL-style analytics

---

## Key Design Goals

- Configuration-driven (non-technical users can add searches)
- Idempotent updates using stable listing identifiers
- Clear separation between raw, staging, and final data
- Extensible to additional data sources

---

## Notes

This project mirrors a real-world AWS-based pipeline design
using services such as Lambda, S3, Glue, and Athena.

---

## Architecture Mapping (Local → AWS)

This project mirrors a real-world AWS serverless data pipeline design.
Below is a conceptual mapping between the local implementation and AWS services.

### Configuration Layer
- Local: `configs/search_configs.csv`
- AWS Equivalent: `s3://<bucket>/configs/search_configs.csv`
- Purpose: Allows non-technical users to control searches without code changes.

### Ingestion Layer (Scraping Simulation)
- Local: `dummy_collector.py`
- AWS Equivalent: AWS Lambda (Python)
- Purpose: Collect listings per config and normalize records.

### Staging Layer
- Local: `data/staging/dt=YYYY-MM-DD/region=.../listings.json`
- AWS Equivalent: S3 staging buckets with Parquet files
- Purpose: Append-only ingestion with date and region partitioning.

### Update & Insert Logic (Upserts)
- Local: `upsert_engine.py`
- AWS Equivalent: Apache Iceberg or Apache Hudi MERGE jobs (via Glue/Spark)
- Logic:
  - Primary Key: `listing_id`
  - Conflict Resolution: Latest `updated_at` wins
  - INSERT for new listings, UPDATE for existing ones

### Analytics Layer
- Local: In-memory final table
- AWS Equivalent: Amazon Athena + Glue Data Catalog
- Purpose: Query latest listing state using SQL.

---

## Key Engineering Concepts Demonstrated

- Configuration-driven ingestion
- Idempotent data processing
- Multi-run staging with append-only writes
- Update vs Insert (Upsert) semantics
- Partitioned data layouts for analytics
- Separation of raw, staging, and final layers

---

## Why Dummy Data?

Direct scraping of Redfin is intentionally replaced with a controlled
dummy data generator to:
- Avoid ToS violations
- Focus on pipeline architecture and data engineering logic
- Make the project safe, reproducible, and portfolio-ready

The same architecture can support real providers
(e.g., Redfin, Realtor.com, Zillow) by swapping the collector layer.

---

## How This Scales in Production

- Daily scheduling via EventBridge
- Horizontal scaling via config rows
- ACID-compliant tables using Iceberg or Hudi
- Schema evolution and backfills supported
- Cost-efficient analytics with Athena

---

## Status

This project is complete as a portfolio demonstration of a
production-style real estate data ingestion and analytics pipeline.
