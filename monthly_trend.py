import duckdb

con = duckdb.connect("finopsflow.duckdb", read_only=True)

query = """
WITH costs AS (
    SELECT "lineItem/UsageStartDate" AS day, "lineItem/UnblendedCost" AS cost FROM raw_aws_billing
    UNION ALL
    SELECT "Date", "CostInBillingCurrency" FROM raw_azure_billing
    UNION ALL
    SELECT "usage_start_time", "cost" FROM raw_gcp_billing
),
month_cost AS (
    SELECT SUBSTR(day, 1, 7) AS month, SUM(cost) AS total_cost FROM costs GROUP BY 1
),
month_users AS (
    SELECT SUBSTR(CAST(date AS VARCHAR), 1, 7) AS month, SUM(daily_active_users) AS user_days
    FROM raw_daily_active_users GROUP BY 1
)
SELECT month, ROUND(total_cost, 2), user_days, ROUND(total_cost / user_days, 6)
FROM month_cost JOIN month_users USING (month)
ORDER BY month
"""

for row in con.execute(query).fetchall():
    print(row)