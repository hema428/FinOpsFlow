import duckdb
import os

DB_PATH = "finopsflow.duckdb"

con = duckdb.connect(DB_PATH)

try:
    print("=" * 55)
    print("FINOPSFLOW - WEEK 1 DATABASE VERIFICATION")
    print("=" * 55)

    print("\nDATABASE FILE:", os.path.abspath(DB_PATH))

    print("\n1. DATABASE TABLES")
    print("-" * 55)

    tables = con.execute("SHOW TABLES").fetchall()

    for table in tables:
        print(table[0])

    print("\n2. ROW COUNT VERIFICATION")
    print("-" * 55)

    names = [
        "raw_aws_billing",
        "raw_azure_billing",
        "raw_gcp_billing",
        "raw_daily_active_users"
    ]

    total = 0

    for name in names:
        count = con.execute(
            f"SELECT COUNT(*) FROM {name}"
        ).fetchone()[0]

        print(f"{name:<30} {count:>12,}")
        total += count

    print("-" * 55)
    print(f"{'TOTAL RECORDS':<30} {total:>12,}")

    print("\n3. AWS SAMPLE RECORDS")
    print("-" * 55)

    sample = con.execute("""
        SELECT * FROM raw_aws_billing LIMIT 3
    """).fetchall()

    for row in sample:
        print(row)

    print("\n" + "=" * 55)
    print("DATABASE VERIFICATION SUCCESSFUL")
    print("=" * 55)

finally:
    con.close()


