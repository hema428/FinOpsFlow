
import duckdb
import os

DATA_FOLDER = "../FinOpsFlow/FinOpsFlow/finops_ready_data"

DATASETS = {
    "AWS": ("aws_cur_raw.parquet", "lineItem/UsageStartDate", "parquet"),
    "Azure": ("azure_billing_raw.parquet", "Date", "parquet"),
    "GCP": ("gcp_billing_raw.parquet", "usage_start_time", "parquet"),
    "Daily Active Users": ("daily_active_users.csv", "date", "csv")
}

con = duckdb.connect()

print("\nFINOPSFLOW - DATE RANGE AND ANOMALY REPORT")
print("=" * 60)

for name, (filename, date_column, file_type) in DATASETS.items():

    path = os.path.join(DATA_FOLDER, filename)

    print(f"\nDATASET: {name}")
    print("-" * 60)

    if not os.path.exists(path):
        print("Dataset file not found!")
        continue

    source = "read_parquet(?)" if file_type == "parquet" else "read_csv_auto(?)"

    safe_date = '"' + date_column.replace('"', '""') + '"'

    date_result = con.execute(
        f"""
        SELECT
            MIN(TRY_CAST({safe_date} AS DATE)),
            MAX(TRY_CAST({safe_date} AS DATE))
        FROM {source}
        """,
        [path]
    ).fetchone()

    print(f"Earliest date: {date_result[0]}")
    print(f"Latest date:   {date_result[1]}")

    if file_type == "parquet":
        anomaly_result = con.execute(
            f"""
            SELECT
                COUNT(*),
                SUM(CASE WHEN is_anomaly = 1 THEN 1 ELSE 0 END)
            FROM {source}
            """,
            [path]
        ).fetchone()

        total, anomalies = anomaly_result
        anomalies = anomalies or 0
        normal = total - anomalies
        percentage = (anomalies / total * 100) if total else 0

        print(f"Total records:      {total:,}")
        print(f"Normal records:     {normal:,}")
        print(f"Anomaly records:    {anomalies:,}")
        print(f"Anomaly percentage: {percentage:.2f}%")

    else:
        total = con.execute(
            f"SELECT COUNT(*) FROM {source}", [path]
        ).fetchone()[0]

        print(f"Total records: {total:,}")

print("\nREPORT COMPLETED")
con.close()
