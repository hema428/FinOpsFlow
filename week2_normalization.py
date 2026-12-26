import json
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "config" / "schema_mapping.json"
FIELD_CANDIDATES = {
    "ServiceName": ["ServiceName", "service_name", "ProductName", "product_name", "Service", "service", "service.description", "ServiceDescription"],
    "ResourceId": ["ResourceId", "resource_id", "ResourceName", "resource_name", "Resource", "resource", "LineItemResourceId", "instance_id"],
    "BillingCurrency": ["BillingCurrency", "billing_currency", "Currency", "currency", "BillingCurrencyCode", "currency_code"],
    "BilledCost": ["BilledCost", "billed_cost", "Cost", "cost", "CostInBillingCurrency", "line_item_unblended_cost", "cost_at_list"],
    "EffectiveCost": ["EffectiveCost", "effective_cost", "AmortizedCost", "amortized_cost", "Cost", "cost", "CostInBillingCurrency"],
    "ChargePeriodStart": ["ChargePeriodStart", "charge_period_start", "UsageStartDate", "usage_start_time", "StartDate", "start_date", "usage_start"],
    "ChargePeriodEnd": ["ChargePeriodEnd", "charge_period_end", "UsageEndDate", "usage_end_time", "EndDate", "end_date", "usage_end"],
    "UsageQuantity": ["UsageQuantity", "usage_quantity", "Quantity", "quantity", "UsageAmount", "usage_amount", "usage"],
    "UsageUnit": ["UsageUnit", "usage_unit", "Unit", "unit", "UsageUnitOfMeasure", "usage_unit_of_measure"]
}
PROVIDER_TABLES = {"AWS": ["raw_aws_billing"], "Azure": ["raw_azure_billing"], "GCP": ["raw_gcp_billing"]}

def quote_ident(value):
    return '"' + str(value).replace('"', '""') + '"'

def find_database(cfg):
    configured = Path(cfg.get("database_path", "finopsflow.duckdb"))
    if configured.is_absolute():
        candidates = [configured]
    else:
        candidates = [ROOT / configured, ROOT.parent / configured.name]
    for candidate in candidates:
        if candidate.exists():
            return candidate.resolve()
    raise FileNotFoundError("DuckDB database not found. Place finopsflow.duckdb beside this package or update config/schema_mapping.json.")

def get_tables(con):
    return {row[0] for row in con.execute("SHOW TABLES").fetchall()}

def get_columns(con, table):
    return [row[0] for row in con.execute("DESCRIBE SELECT * FROM " + quote_ident(table)).fetchall()]

def find_column(columns, candidates):
    lower = {str(c).lower(): c for c in columns}
    for candidate in candidates:
        if candidate.lower() in lower:
            return lower[candidate.lower()]
    return None

def main():
    with CONFIG_PATH.open(encoding="utf-8") as stream:
        cfg = json.load(stream)
    db_path = find_database(cfg)
    con = duckdb.connect(str(db_path))
    try:
        tables = get_tables(con)
        selects = []
        source_counts = {}
        mapping_rows = []
        for provider, table_options in PROVIDER_TABLES.items():
            configured_table = cfg.get("sources", {}).get(provider, {}).get("table")
            options = [configured_table] if configured_table else table_options
            table = next((name for name in options if name in tables), None)
            if table is None:
                raise RuntimeError("Missing raw table for " + provider + ". Available tables: " + ", ".join(sorted(tables)))
            columns = get_columns(con, table)
            source_counts[provider] = con.execute("SELECT COUNT(*) FROM " + quote_ident(table)).fetchone()[0]
            expressions = ["'" + provider + "' AS " + quote_ident("ProviderName")]
            for target, candidates in FIELD_CANDIDATES.items():
                source = find_column(columns, candidates)
                mapping_rows.append({"provider": provider, "target": target, "source": source or "NULL", "table": table})
                if source is None:
                    expression = "NULL"
                else:
                    source_expr = quote_ident(source)
                    if target in ("BilledCost", "EffectiveCost", "UsageQuantity"):
                        expression = "TRY_CAST(" + source_expr + " AS DECIMAL(18, 6))"
                    elif target in ("ChargePeriodStart", "ChargePeriodEnd"):
                        expression = "TRY_CAST(" + source_expr + " AS TIMESTAMP)"
                    else:
                        expression = "CAST(" + source_expr + " AS VARCHAR)"
                expressions.append(expression + " AS " + quote_ident(target))
            expressions.append("CAST(" + quote_ident(table) + ".rowid AS VARCHAR) AS " + quote_ident("SourceRecordId"))
            selects.append("SELECT " + ", ".join(expressions) + " FROM " + quote_ident(table))
            print("[INFO] " + provider + " | " + table + " | rows=" + str(source_counts[provider]) + " | columns=" + str(len(columns)))
        output = cfg.get("output_table", "focus_billing_normalized")
        con.execute("CREATE OR REPLACE TABLE " + quote_ident(output) + " AS " + " UNION ALL ".join(selects))
        output_count = con.execute("SELECT COUNT(*) FROM " + quote_ident(output)).fetchone()[0]
        expected = sum(source_counts.values())
        provider_counts = con.execute("SELECT ProviderName, COUNT(*) FROM " + quote_ident(output) + " GROUP BY ProviderName ORDER BY ProviderName").fetchall()
        (ROOT / "week2_output").mkdir(exist_ok=True)
        with (ROOT / "week2_output" / "mapping_summary.json").open("w", encoding="utf-8") as stream:
            json.dump(mapping_rows, stream, indent=2)
        with (ROOT / "week2_output" / "execution_summary.json").open("w", encoding="utf-8") as stream:
            json.dump({"database": str(db_path), "source_rows": source_counts, "expected_rows": expected, "normalized_rows": output_count, "provider_rows": provider_counts, "output_table": output}, stream, indent=2)
        print("[INFO] Output table: " + output)
        print("[INFO] Expected rows: " + str(expected))
        print("[INFO] Normalized rows: " + str(output_count))
        print("[INFO] Provider row counts: " + str(provider_counts))
        if output_count != expected:
            raise RuntimeError("Row-count reconciliation failed. Expected " + str(expected) + ", got " + str(output_count))
        print("[PASS] Row-count reconciliation")
        print("[NOTE] Review mapping_summary.json for NULL/unmapped fields and confirm cost semantics.")
    finally:
        con.close()

if __name__ == "__main__":
    main()
