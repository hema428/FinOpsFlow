# FinOpsFlow – Week 1 Dataset Documentation

## 1. Overview

The Week 1 module focuses on preparing four datasets for the FinOpsFlow project. These datasets contain cloud billing information from AWS, Azure, and GCP, along with daily active user information.

## 2. Dataset Details

| Dataset | File Format | Number of Records |
|---|---|---:|
| AWS Cost and Usage Report | Parquet | 3,504,000 |
| Azure Billing | Parquet | 3,479,424 |
| GCP Billing | Parquet | 3,528,576 |
| Daily Active Users | CSV | 5,475 |

## 3. Dataset Storage

All four input files are organized inside the `finops_ready_data/` folder.

## 4. Database Details

The datasets are loaded into the persistent DuckDB database named `finopsflow.duckdb`.

The following raw staging tables were created:

- `raw_aws_billing`
- `raw_azure_billing`
- `raw_gcp_billing`
- `raw_daily_active_users`

## 5. Data Ingestion and Verification

Python and DuckDB were used to load the datasets.

The row counts of all four tables were verified successfully.

**Total records loaded: 10,517,475**

## 6. Week 1 Outcome

All four datasets were successfully loaded into DuckDB as raw staging tables. The database and ingestion scripts provide the foundation for the next stage of the project: FOCUS 1.0 normalization.