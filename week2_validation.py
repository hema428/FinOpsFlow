import json
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "config" / "schema_mapping.json"

def quote_ident(value):
    return '"' + str(value).replace('"', '""') + '"'

def main():
    with CONFIG_PATH.open(encoding="utf-8") as stream:
        cfg = json.load(stream)
    db_path = Path(cfg.get("database_path", "finopsflow.duckdb"))
    if not db_path.is_absolute():
        candidates = [ROOT / db_path, ROOT.parent / db_path.name]
        db_path = next((item.resolve() for item in candidates if item.exists()), candidates[0])
    if not db_path.exists():
        raise FileNotFoundError("DuckDB database not found. Place finopsflow.duckdb beside this package or update config/schema_mapping.json.")
    table = cfg.get("output_table", "focus_billing_normalized")
    con = duckdb.connect(str(db_path), read_only=True)
    try:
        tables = {row[0] for row in con.execute("SHOW TABLES").fetchall()}
        if table not in tables:
            raise RuntimeError("Normalized table not found. Run code/week2_normalization.py first.")
        qtable = quote_ident(table)
        cols = {row[0] for row in con.execute("DESCRIBE SELECT * FROM " + qtable).fetchall()}
        expected = {"ProviderName", "ServiceName", "ResourceId", "BillingCurrency", "BilledCost", "EffectiveCost", "ChargePeriodStart", "ChargePeriodEnd", "UsageQuantity", "UsageUnit", "SourceRecordId"}
        missing = expected - cols
        if missing:
            raise RuntimeError("Missing normalized columns: " + ", ".join(sorted(missing)))
        count = con.execute("SELECT COUNT(*) FROM " + qtable).fetchone()[0]
        providers = con.execute("SELECT ProviderName, COUNT(*) FROM " + qtable + " GROUP BY ProviderName ORDER BY ProviderName").fetchall()
        nulls = con.execute("SELECT COUNT(*) FILTER (WHERE ProviderName IS NULL), COUNT(*) FILTER (WHERE BillingCurrency IS NULL), COUNT(*) FILTER (WHERE EffectiveCost IS NULL), COUNT(*) FILTER (WHERE ChargePeriodStart IS NULL) FROM " + qtable).fetchone()
        invalid_periods = con.execute("SELECT COUNT(*) FROM " + qtable + " WHERE ChargePeriodStart IS NOT NULL AND ChargePeriodEnd IS NOT NULL AND ChargePeriodEnd < ChargePeriodStart").fetchone()[0]
        results = {"table": table, "rows": count, "rows_by_provider": providers, "null_provider_currency_effective_cost_charge_start": nulls, "invalid_charge_periods": invalid_periods, "required_columns_present": True}
        (ROOT / "week2_output").mkdir(exist_ok=True)
        with (ROOT / "week2_output" / "validation_results.json").open("w", encoding="utf-8") as stream:
            json.dump(results, stream, indent=2)
        print("Week 2 validation summary")
        print("Table:", table)
        print("Rows:", count)
        print("Rows by provider:", providers)
        print("Null ProviderName / BillingCurrency / EffectiveCost / ChargePeriodStart:", nulls)
        print("Invalid charge periods:", invalid_periods)
        print("[PASS] Normalized schema exists")
        print("[REVIEW] Check nulls, mapping_summary.json and cost semantics before reporting final quality.")
    finally:
        con.close()

if __name__ == "__main__":
    main()
