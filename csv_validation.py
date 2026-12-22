
import duckdb
import os

DATA_FOLDER = "../FinOpsFlow/FinOpsFlow/finops_ready_data"
FILE_NAME = "daily_active_users.csv"

file_path = os.path.join(DATA_FOLDER, FILE_NAME)
EXPECTED_ROWS = 5475

print("=" * 55)
print("FINOPSFLOW - CSV DATASET VALIDATION")
print("=" * 55)

if not os.path.exists(file_path):
    print("ERROR: CSV file not found!")
else:
    con = duckdb.connect()

    try:
        actual_rows = con.execute(
            "SELECT COUNT(*) FROM read_csv_auto(?)",
            [file_path]
        ).fetchone()[0]

        print(f"\nFile: {FILE_NAME}")
        print(f"Expected rows: {EXPECTED_ROWS:,}")
        print(f"Actual rows:   {actual_rows:,}")

        if actual_rows == EXPECTED_ROWS:
            print("ROW COUNT STATUS: PASSED")
        else:
            print("ROW COUNT STATUS: FAILED")

        print("\nCSV COLUMN DETAILS:")
        schema = con.execute(
            "DESCRIBE SELECT * FROM read_csv_auto(?)",
            [file_path]
        ).fetchall()

        for column in schema:
            print(f"{column[0]} - {column[1]}")

        print("\nSAMPLE RECORDS:")
        sample = con.execute(
            "SELECT * FROM read_csv_auto(?) LIMIT 5",
            [file_path]
        ).fetchall()

        for record in sample:
            print(record)

        print("\nCSV VALIDATION COMPLETED")

    except Exception as error:
        print("VALIDATION ERROR:", error)

    finally:
        con.close()
