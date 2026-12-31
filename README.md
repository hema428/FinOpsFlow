# FinOpsFlow
Cloud Cost Intelligence and Unit Economics Engine – Data Analytics Internship Project


## Week 3: Unit Economics Results (2023 data)

- Total billed cost: USD 409,444.64 (AWS 143,884.05, Azure 134,474.59, GCP 131,086.00)
- Average cost per active user per day: about USD 0.021
- Average cost per 1,000 API calls: about USD 0.78
- Monthly cost rose from USD 29,886.54 (January) to USD 41,788.79 (December), about 40%
- GCP grew the fastest (about 47%, January to December)
- Teams are close to each other: Marketing is highest and Engineering lowest

### Scripts
- real_cost.py: total cost by cloud
- cost_per_user.py: cost per active user by team
- api_cost.py: cost per 1,000 API calls by team
- monthly_trend.py: monthly cost per active user
- cloud_monthly.py: monthly cost by cloud
- gcp_services.py: GCP cost increase by service

### Note
Costs are billed costs. Cost per user is total cost divided by the sum of daily active users.
