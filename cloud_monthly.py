import duckdb

con = duckdb.connect("finopsflow.duckdb", read_only=True)

query = """
WITH costs AS (
    SELECT 'AWS' AS cloud, "lineItem/UsageStartDate" AS day, "lineItem/UnblendedCost" AS cost FROM raw_aws_billing
    UNION ALL
    SELECT 'Azure', "Date", "CostInBillingCurrency" FROM raw_azure_billing
    UNION ALL
    SELECT 'GCP', "usage_start_time", "cost" FROM raw_gcp_billing
)
SELECT SUBSTR(day, 1, 7) AS month,
       ROUND(SUM(cost) FILTER (WHERE cloud = 'AWS'), 2) AS aws,
       ROUND(SUM(cost) FILTER (WHERE cloud = 'Azure'), 2) AS azure,
       ROUND(SUM(cost) FILTER (WHERE cloud = 'GCP'), 2) AS gcp
FROM costs
GROUP BY 1
ORDER BY 1
"""

for row in con.execute(query).fetchall():
    print(row)