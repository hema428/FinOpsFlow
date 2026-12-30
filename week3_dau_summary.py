
import csv
from pathlib import Path
from collections import defaultdict

# Find project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Find DAU dataset
possible_paths = [
    Path(r"C:\Users\HEMAS\Downloads\FinOpsFlow\FinOpsFlow\finops_ready_data\daily_active_users.csv"),
    Path(r"C:\Users\HEMAS\Downloads\FinOpsFlow\finops_ready_data\daily_active_users.csv"),
    PROJECT_DIR / "FinOps_Datasets" / "daily_active_users.csv",
    PROJECT_DIR / "finops_ready_data" / "daily_active_users.csv"
]

CSV_FILE = next((p for p in possible_paths if p.exists()), None)

if CSV_FILE is None:
    raise FileNotFoundError("daily_active_users.csv not found!")

summary = defaultdict(lambda: {
    "records": 0,
    "total_dau": 0,
    "total_api_calls": 0
})

# Read and summarize data
with open(CSV_FILE, "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    for row in reader:
        business_unit = row["business_unit"]
        user_tier = row["user_tier"]

        key = (business_unit, user_tier)

        summary[key]["records"] += 1
        summary[key]["total_dau"] += int(row["daily_active_users"])
        summary[key]["total_api_calls"] += int(row["api_calls"])

# Display results
print("\nWEEK 3 - DAU SUMMARY ANALYSIS")
print("=" * 65)

for (business, tier), values in sorted(summary.items()):
    average_dau = values["total_dau"] / values["records"]

    print(f"\nBusiness Unit : {business}")
    print(f"User Tier     : {tier}")
    print(f"Records       : {values['records']}")
    print(f"Total DAU observations: {values['total_dau']}")
    print(f"Average DAU   : {average_dau:.2f}")
    print(f"Total API Calls: {values['total_api_calls']}")

print("\nDAU SUMMARY ANALYSIS COMPLETED")
