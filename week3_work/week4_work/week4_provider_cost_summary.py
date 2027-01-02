print("=" * 60)
print("FINOPSFLOW - WEEK 4 CLOUD PROVIDER COST SUMMARY")
print("=" * 60)

billing_data = {
    "AWS": [1200, 8500, 1500, 2300],
    "Azure": [1800, 2200, 9500, 1700],
    "GCP": [1400, 1600, 7800, 1900]
}

threshold = 5000

for provider, costs in billing_data.items():
    total_cost = sum(costs)
    average_cost = total_cost / len(costs)
    anomalies = sum(1 for cost in costs if cost > threshold)

    print(f"\nProvider: {provider}")
    print(f"Total Cost: {total_cost:.2f}")
    print(f"Average Cost: {average_cost:.2f}")
    print(f"Normal Records: {len(costs) - anomalies}")
    print(f"Anomaly Records: {anomalies}")

    if anomalies > 0:
        print("Status: ANOMALIES DETECTED")
    else:
        print("Status: NORMAL")

print("\n" + "=" * 60)
print("WEEK 4 PROVIDER COST SUMMARY COMPLETED")
print("=" * 60)