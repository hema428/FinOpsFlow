
import duckdb
import os

DB_PATH = os.path.join(
    "../FinOpsFlow/FinOpsFlow",
    "finopsflow.duckdb"
)

TABLES = [
    "raw_aws_billing",
    "raw_azure_billing",
    "raw_gcp_billing",
    "raw_daily_active_users"
]

REPORT_FILE = "raw_schema_report.txt"

if not os.path.exists(DB_PATH):
    raise FileNotFoundError(f"Database not found: {DB_PATH}")

con = duckdb.connect(DB_PATH, read_only=True)

report = []

report.append("FINOPSFLOW - RAW DATABASE SCHEMA REPORT")
report.append("=" * 55)

available_tables = [
    row[0] for row in con.execute("SHOW TABLES").fetchall()
]

for table in TABLES:
    report.append(f"\nTABLE: {table}")
    report.append("-" * 55)

    if table not in available_tables:
        report.append("STATUS: TABLE NOT FOUND")
        continue

    schema = con.execute(
        f"PRAGMA table_info('{table}')"
    ).fetchall()

    report.append(f"Total columns: {len(schema)}")

    for column in schema:
        column_name = column[1]
        data_type = column[2]

        report.append(
            f"{column_name} : {data_type}"
        )

    report.append("STATUS: VERIFIED")

con.close()

with open(REPORT_FILE, "w", encoding="utf-8") as file:
    file.write("\n".join(report))

print("\n".join(report))
print(f"\nSchema report saved to: {REPORT_FILE}")
