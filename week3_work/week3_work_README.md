# Week 3 - DAU Data Ingestion and Validation

## Objective
Load the Daily Active Users (DAU) dataset and check that it is suitable for
further cloud cost and unit economics analysis.

## Dataset
- File: `daily_active_users.csv`
- Records: 5,475
- Columns: 5
- Date range: 2023-01-01 to 2023-12-31

## Dataset Columns
| Column | Description |
|---|---|
| `date` | Date of the activity record |
| `business_unit` | Business unit associated with the record |
| `user_tier` | User subscription tier |
| `daily_active_users` | Daily active user count |
| `api_calls` | Number of API calls |

## Processing and Validation
The Week 3 DAU validation script performs the following tasks:

1. Loads the CSV file using Python's CSV module.
2. Displays the column names and sample records.
3. Counts the total records.
4. Checks for missing values and duplicate records.
5. Checks the date range.
6. Validates that `daily_active_users` and `api_calls` contain numeric values.
7. Converts `date` to a date value and the two count columns to integers.
8. Verifies the converted data and checks for negative counts.

## Validation Results
The notebook's recorded validation results are:

- Total records: 5,475
- Missing values: 0
- Duplicate records: 0
- Invalid DAU values: 0
- Invalid API call values: 0
- Negative DAU values: 0
- Negative API calls: 0

## Run the Script
From the repository root, run the script using the path and filename present
in your project. For example:


## Conclusion
The DAU dataset was loaded, inspected, validated, and prepared with the
appropriate date and integer data types for subsequent analysis.
