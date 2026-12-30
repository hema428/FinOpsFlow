import duckdb

con = duckdb.connect("finopsflow.duckdb", read_only=True)

query = """
SELECT 'AWS', "lineItem/CurrencyCode", SUM("lineItem/UnblendedCost")
FROM raw_aws_billing GROUP BY 2
UNION ALL
SELECT 'Azure', "BillingCurrencyCode", SUM("CostInBillingCurrency")
FROM raw_azure_billing GROUP BY 2
UNION ALL
SELECT 'GCP', "currency", SUM("cost")
FROM raw_gcp_billing GROUP BY 2
"""
print(con.execute(query).fetchall())