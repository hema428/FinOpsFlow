import duckdb

con = duckdb.connect("finopsflow.duckdb", read_only=True)

query = """
WITH services AS (
    SELECT "service.description" AS service,
           COALESCE(SUM(cost) FILTER (WHERE SUBSTR(usage_start_time, 1, 7) = '2023-01'), 0) AS january,
           COALESCE(SUM(cost) FILTER (WHERE SUBSTR(usage_start_time, 1, 7) = '2023-12'), 0) AS december
    FROM raw_gcp_billing
    GROUP BY 1
)
SELECT service, ROUND(january, 2), ROUND(december, 2), ROUND(december - january, 2) AS increase
FROM services
ORDER BY increase DESC
"""

for row in con.execute(query).fetchall():
    print(row)