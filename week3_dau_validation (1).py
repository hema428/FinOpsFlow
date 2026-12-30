
import csv
from pathlib import Path
from collections import Counter
from datetime import datetime

# Set the correct project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Locate the DAU dataset
possible_paths = [
    PROJECT_DIR / "finops_ready_data" / "daily_active_users.csv",
    Path(r"C:\Users\HEMAS\Downloads\FinOpsFlow\FinOpsFlow\finops_ready_data\daily_active_users.csv"),
    Path(r"C:\Users\HEMAS\Downloads\FinOpsFlow\finops_ready_data\daily_active_users.csv")
]

dau_path = next(
    (path for path in possible_paths if path.exists()),
    None
)

print("FINOPSFLOW - WEEK 3 DAU DATA VALIDATION")
print("=" * 50)

if dau_path is None:
    raise FileNotFoundError(
        "daily_active_users.csv not found. "
        "Please check the dataset location."
    )

DATA_DIR = dau_path.parent

print("Project Directory:", PROJECT_DIR)
print("Dataset Directory:", DATA_DIR)
print("Dataset Exists:", dau_path.exists())

print("\nAvailable Dataset Files:")
for file in DATA_DIR.iterdir():
    print(file.name)

# Read DAU dataset
with open(dau_path, "r", encoding="utf-8") as file:
    reader = csv.reader(file)

    headers = next(reader)
    print("\nColumns:", headers)

    print("\nFirst 5 Records:")
    for i, row in enumerate(reader):
        if i == 5:
            break
        print(row)

# Load records for validation
records = []

with open(dau_path, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        records.append(row)

# 1. Total records
print("\nTotal Records:", len(records))

# 2. Missing values
missing_values = {
    column: sum(
        1 for row in records
        if not row[column] or not row[column].strip()
    )
    for column in headers
}

print("\nMissing Values:")
print(missing_values)

# 3. Duplicate records
duplicate_count = len(records) - len({
    tuple(row[column] for column in headers)
    for row in records
})

print("\nDuplicate Records:", duplicate_count)

# 4. Date range
dates = [
    datetime.strptime(row["date"], "%Y-%m-%d").date()
    for row in records
    if row["date"]
]

print("\nStart Date:", min(dates))
print("End Date:", max(dates))

# 5. Numeric validation
invalid_users = sum(
    1 for row in records
    if not row["daily_active_users"].isdigit()
)

invalid_api = sum(
    1 for row in records
    if not row["api_calls"].isdigit()
)

print("\nInvalid DAU values:", invalid_users)
print("Invalid API call values:", invalid_api)

print("\nDAU DATA VALIDATION COMPLETED")
