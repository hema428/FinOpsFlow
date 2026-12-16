
import os
import time
import duckdb

# Find the project folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Find the dataset folder
DATA_DIR = os.path.join(BASE_DIR, "finops_ready_data")

# Database file location
DB_PATH = os.path.join(BASE_DIR, "finopsflow.duckdb")

# Input file paths
aws_path = os.path.join(DATA_DIR, "aws_cur_raw.parquet").replace("\\", "/")
azure_path = os.path.join(DATA_DIR, "azure_billing_raw.parquet").replace("\\", "/")
gcp_path = os.path.join(DATA_DIR, "gcp_billing_raw.parquet").replace("\\", "/")
dau_path = os.path.join(DATA_DIR, "daily_active_users.csv").replace("\\", "/")

# Check whether all input files exist
missing = [
    p for p in [aws_path, azure_path, gcp_path, dau_path]
    if not os.path.exists(p)
]

if missing:
    raise FileNotFoundError(
        "Missing input files inside finops_ready_data:\n"
        + "\n".join(missing)
    )

# Connect to DuckDB
con = duckdb.connect(DB_PATH)

try:
    start = time.time()

    # AWS ingestion
    con.execute(f"""
        CREATE OR REPLACE TABLE raw_aws_billing AS
        SELECT * FROM read_parquet('{aws_path}');
    """)

    # Azure ingestion
    con.execute(f"""
        CREATE OR REPLACE TABLE raw_azure_billing AS
        SELECT * FROM read_parquet('{azure_path}');
    """)

    # GCP ingestion
    con.execute(f"""
        CREATE OR REPLACE TABLE raw_gcp_billing AS
        SELECT * FROM read_parquet('{gcp_path}');
    """)

    # Daily Active Users ingestion
    con.execute(f"""
        CREATE OR REPLACE TABLE raw_daily_active_users AS
        SELECT * FROM read_csv_auto('{dau_path}');
    """)

    print(
        f"All 4 tables loaded in "
        f"{time.time() - start:.2f} seconds!\n"
    )

    # Verify row counts
    counts = con.execute("""
        SELECT 'AWS' AS provider, COUNT(*) AS row_count
        FROM raw_aws_billing

        UNION ALL

        SELECT 'Azure', COUNT(*)
        FROM raw_azure_billing

        UNION ALL

        SELECT 'GCP', COUNT(*)
        FROM raw_gcp_billing

        UNION ALL

        SELECT 'DAILY ACTIVE USERS', COUNT(*)
        FROM raw_daily_active_users
    """).fetchall()

    print("ROW COUNT VERIFICATION")
    print("-" * 40)

    total = 0

    for provider, row_count in counts:
        print(f"{provider:<20} {row_count:>12,}")
        total += row_count

    print("-" * 40)
    print(f"{'TOTAL':<20} {total:>12,}")

finally:
    con.close()
    print("\nDuckDB connection closed cleanly.")
