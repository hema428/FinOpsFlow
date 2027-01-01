
# FINOPSFLOW - WEEK 4 ANOMALY SUMMARY

def analyze_anomalies(records):
    print("=" * 55)
    print("FINOPSFLOW - WEEK 4 ANOMALY SUMMARY")
    print("=" * 55)

    total_records = len(records)
    normal_count = 0
    anomaly_count = 0

    for record in records:
        provider = record["provider"]
        cost = record["cost"]

        if cost > 5000:
            status = "ANOMALY"
            anomaly_count += 1
        else:
            status = "NORMAL"
            normal_count += 1

        print(
            f"Provider: {provider:<10} "
            f"Cost: {cost:>10.2f} "
            f"Status: {status}"
        )

    print("-" * 55)
    print(f"Total Records   : {total_records}")
    print(f"Normal Records  : {normal_count}")
    print(f"Anomaly Records : {anomaly_count}")
    print("=" * 55)


billing_records = [
    {"provider": "AWS", "cost": 1200},
    {"provider": "AWS", "cost": 8500},
    {"provider": "Azure", "cost": 2200},
    {"provider": "Azure", "cost": 7500},
    {"provider": "GCP", "cost": 3100},
    {"provider": "GCP", "cost": 9200},
]

analyze_anomalies(billing_records)
