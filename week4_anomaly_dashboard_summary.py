
"""
FINOPSFLOW - WEEK 4
Cloud Billing Anomaly Detection

Identifies unusually high cloud billing costs
using a threshold-based detection method.
"""

cloud_billing = [
    {"provider": "AWS", "cost": 1200},
    {"provider": "AWS", "cost": 1500},
    {"provider": "AWS", "cost": 8500},
    {"provider": "Azure", "cost": 1800},
    {"provider": "Azure", "cost": 2200},
    {"provider": "Azure", "cost": 9500},
    {"provider": "GCP", "cost": 1100},
    {"provider": "GCP", "cost": 1400},
    {"provider": "GCP", "cost": 7800}
]

THRESHOLD = 5000


def detect_anomalies():

    print("=" * 50)
    print("FINOPSFLOW - WEEK 4 ANOMALY DETECTION")
    print("=" * 50)

    anomaly_count = 0
    normal_count = 0

    for record in cloud_billing:

        provider = record["provider"]
        cost = record["cost"]

        if cost > THRESHOLD:
            status = "ANOMALY"
            anomaly_count += 1
        else:
            status = "NORMAL"
            normal_count += 1

        print(
            f"Provider: {provider:<8} "
            f"Cost: {cost:>7.2f} "
            f"Status: {status}"
        )

    print("\n" + "-" * 50)
    print("ANOMALY DETECTION SUMMARY")
    print("-" * 50)

    print("Total Records     :", len(cloud_billing))
    print("Normal Records    :", normal_count)
    print("Anomaly Records   :", anomaly_count)

    print("\nWEEK 4 ANOMALY DETECTION COMPLETED")


if __name__ == "__main__":
    detect_anomalies()
