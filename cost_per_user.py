import duckdb

con = duckdb.connect("finopsflow.duckdb", read_only=True)

query = """
WITH costs AS (
    SELECT "resourceTags/user:BusinessUnit" AS team, "lineItem/UnblendedCost" AS cost FROM raw_aws_billing
    UNION ALL
    SELECT "CostCenterBusinessUnit", "CostInBillingCurrency" FROM raw_azure_billing
    UNION ALL
    SELECT "labels.business_unit", "cost" FROM raw_gcp_billing
),
team_cost AS (
    SELECT team, SUM(cost) AS total_cost FROM costs GROUP BY team
),
team_users AS (
    SELECT business_unit AS team, SUM(daily_active_users) AS user_days
    FROM raw_daily_active_users GROUP BY business_unit
)
SELECT team, ROUND(total_cost, 2), user_days, ROUND(total_cost / user_days, 6)
FROM team_cost JOIN team_users USING (team)
ORDER BY team
"""

for row in con.execute(query).fetchall():
    print(row)