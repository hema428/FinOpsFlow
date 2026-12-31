import duckdb

con = duckdb.connect("finopsflow.duckdb", read_only=True)

query = """
WITH costs AS (
    SELECT "lineItem/UsageStartDate" AS day, "resourceTags/user:BusinessUnit" AS team, "lineItem/UnblendedCost" AS cost FROM raw_aws_billing
    UNION ALL
    SELECT "Date", "CostCenterBusinessUnit", "CostInBillingCurrency" FROM raw_azure_billing
    UNION ALL
    SELECT "usage_start_time", "labels.business_unit", "cost" FROM raw_gcp_billing
),
daily_cost AS (
    SELECT CAST(SUBSTR(day, 1, 10) AS DATE) AS date, team, SUM(cost) AS total_cost
    FROM costs GROUP BY 1, 2
),
daily_users AS (
    SELECT date, business_unit AS team, SUM(daily_active_users) AS users, SUM(api_calls) AS api_calls
    FROM raw_daily_active_users GROUP BY 1, 2
)
SELECT date, team, total_cost, users, api_calls,
       total_cost / users AS cost_per_user,
       1000 * total_cost / api_calls AS cost_per_1000_calls
FROM daily_cost JOIN daily_users USING (date, team)
ORDER BY date, team
"""

con.execute(f"COPY ({query}) TO 'daily_unit_economics.csv' (HEADER)")
print(con.execute(f"SELECT COUNT(*), ROUND(SUM(total_cost), 2) FROM ({query})").fetchall())