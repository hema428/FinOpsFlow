
import duckdb
import os

DATA_FOLDER = "../FinOpsFlow/FinOpsFlow/finops_ready_data"

EXPECTED_COUNTS = {
    "aws_cur_raw.parquet": 3504000,
    "azure_billing_raw.parquet": 3479424,
    "gcp_billing_raw.parquet": 3528576
}

print("=" * 55)
print("FINOPSFLOW - PARQUET DATASET VALIDATION")
print("=" * 55)

all_valid = True

for filename, expected_count in EXPECTED_COUNTS.items():

    file_path = os.path.join(DATA_FOLDER, filename)

    print(f"\nChecking: {filename}")

    if not os.path.exists(file_path):
        print("ERROR: File not found!")
        all_valid = False
        continue

    try:
        con = duckdb.connect()

        result = con.execute(
            "SELECT COUNT(*) FROM read_parquet(?)",
            [file_path]
        ).fetchone()

        actual_count = result[0]

        print(f"Expected rows: {expected_count:,}")
        print(f"Actual rows:   {actual_count:,}")

        if actual_count == expected_count:
            print("STATUS: PASSED")
        else:
            print("STATUS: FAILED")
            all_valid = False

        con.close()

    except Exception as error:
        print("ERROR:", error)
        all_valid = False

print("\n" + "=" * 55)

if all_valid:
    print("ALL PARQUET DATASETS VALIDATED SUCCESSFULLY")
else:
    print("VALIDATION FAILED - CHECK THE DATASETS")

print("=" * 55)
