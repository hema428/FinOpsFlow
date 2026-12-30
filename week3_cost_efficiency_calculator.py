
print("=" * 60)
print("FINOPSFLOW - WEEK 3 CLOUD COST EFFICIENCY ANALYSIS")
print("=" * 60)

# Sample cloud cost metrics for calculation
cloud_providers = {
    "AWS": {"cost": 12500, "active_users": 2500},
    "Azure": {"cost": 9800, "active_users": 1800},
    "GCP": {"cost": 11000, "active_users": 2200}
}

print("\nCLOUD COST EFFICIENCY")
print("-" * 60)

total_cost = 0
total_users = 0

for provider, metrics in cloud_providers.items():
    cost = metrics["cost"]
    users = metrics["active_users"]

    cost_per_user = cost / users if users else 0

    total_cost += cost
    total_users += users

    print(f"\nProvider: {provider}")
    print(f"Total Cloud Cost: {cost:.2f}")
    print(f"Active Users: {users}")
    print(f"Cost Per Active User: {cost_per_user:.2f}")

print("\nOVERALL CLOUD COST SUMMARY")
print("-" * 60)

print(f"Total Cloud Cost: {total_cost:.2f}")
print(f"Total Active Users: {total_users}")
print(f"Overall Cost Per User: {total_cost / total_users:.2f}")

print("\nCLOUD COST EFFICIENCY ANALYSIS COMPLETED")
