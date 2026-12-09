# Exploratory Data Analysis (EDA) – Customer Sales Dataset

## Project Overview
This project performs Exploratory Data Analysis (EDA) on a cleaned customer sales dataset using Python, Pandas, and Matplotlib.

The objective is to understand customer demographics, purchase patterns, feedback scores, and identify unusual values in the dataset.

## Tools and Technologies
- Python
- Pandas
- Matplotlib

## Dataset Information
- Total records: 10,014
- Total columns: 12
- Duplicate records: 0

## Analysis Performed
1. Loaded and explored the cleaned dataset.
2. Calculated descriptive statistics such as mean, median, minimum, and maximum.
3. Analyzed customer age distribution.
4. Examined purchase amount distribution.
5. Analyzed customer feedback scores.
6. Studied gender and city distributions.
7. Examined customer sign-up trends by year.
8. Identified missing values and unusual numerical values.

## Key Findings

1. The average customer age is approximately 43.62 years.
2. The average purchase amount is approximately ₹28,685.70, while the median is ₹24,330.
3. The average feedback score is approximately 5.43 out of 10.
4. Female customers account for 45.14%, male customers account for 44.90%, and unknown gender records account for 9.99%.
5. The medium feedback category (scores 4–7) contains the largest share of customers at 46.27%.
6. Mumbai has the highest customer count among the listed cities, with 1,526 customers.
7. The year 2022 recorded the highest number of customer sign-ups (2,084).
8. Unusual purchase amounts, including negative values and an extremely high maximum, were identified.
9. The age column also contains unusual values that require further investigation.

## Visualizations
The following charts were created using Matplotlib:

- Age Distribution
- Filtered Age Distribution (0–100 years)
- Purchase Amount Distribution
- Filtered Purchase Amount Distribution (₹0–₹1,00,000)
- Feedback Score Distribution
- Gender Distribution
- Top Cities by Customer Count

## Conclusion
The analysis helped identify customer patterns, understand purchase behavior, examine feedback distribution, and detect unusual values in the dataset.

This project provided practical experience in data exploration, statistical analysis, and data visualization using Python.

## Project Files
- `cleaned_customer_sales_data.csv` – Cleaned dataset
- `eda_analysis.py` – Python analysis script
- PNG files – Generated visualizations