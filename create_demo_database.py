from pathlib import Path
import csv
import duckdb
ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "finopsflow.duckdb"
DATA = ROOT / "data"
con = duckdb.connect(str(DB))
try:
    for provider in ("aws", "azure", "gcp"):
        table = "raw_" + provider + "_billing"
        csv_path = str(DATA / ("demo_raw_" + provider + ".csv")).replace("'", "''")
        con.execute(f"CREATE OR REPLACE TABLE {table} AS SELECT * FROM read_csv_auto('{csv_path}', header=true)")
    print("Created demo database:", DB)
    print("NOTICE: synthetic demonstration records only; replace with Week 1 project data for final reporting.")
finally:
    con.close()
