
import duckdb
import os

DATA_FOLDER = "../FinOpsFlow/FinOpsFlow/finops_ready_data"

DATASETS = {
    "AWS": ("aws_cur_raw.parquet", "parquet"),
    "Azure": ("azure_billing_raw.parquet", "parquet"),
    "GCP": ("gcp_billing_raw.parquet", "parquet"),
    "Daily Active Users": ("daily_active_users.csv", "csv")
}

con = duckdb.connect()

print("\nFINOPSFLOW - DATASET QUALITY REPORT")
print("=" * 60)

for name, (filename, file_type) in DATASETS.items():
    path = os.path.join(DATA_FOLDER, filename)

    print(f"\nDATASET: {name}")
    print("-" * 60)

    if not os.path.exists(path):
        print("ERROR: Dataset file not found!")
        continue

    if file_type == "parquet":
        source = "read_parquet(?)"
    else:
        source = "read_csv_auto(?)"

    row_count = con.execute(
        f"SELECT COUNT(*) FROM {source}", [path]
    ).fetchone()[0]

    schema = con.execute(
        f"DESCRIBE SELECT * FROM {source}", [path]
    ).fetchall()

    print(f"Total records: {row_count:,}")
    print("\nCOLUMN QUALITY:")

    for column in schema:
        column_name = column[0]
        data_type = column[1]

        safe_column = '"' + column_name.replace('"', '""') + '"'

        null_count = con.execute(
            f"""
            SELECT COUNT(*) 
            FROM {source}
            WHERE {safe_column} IS NULL
            """,
            [path]
        ).fetchone()[0]

        print(
            f"{column_name} ({data_type}) "
            f"- NULL values: {null_count:,}"
        )

print("\nDATASET QUALITY CHECK COMPLETED")
con.close()
