# Beanco-airport-sales-analysis
ETL and analysis pipeline in Python that cleans nested JSON sales data from a coffee shop and analyses profit margins, discount impact and sales trends, using pandas, NumPy and Matplotlib.

This project simulates a real business scenario: a coffee shop at an airport exports its monthly sales as raw, nested JSON, and the manager wants to know what drives profit. The pipeline extracts and flattens the data, fixes quality issues (duplicates, nulls, inconsistent names, wrong data types), calculates revenue, profit and margin, tests whether discounts boost sales, and presents the findings in clear visualisations with a written recommendation.

Tools: Python, pandas, NumPy, Matplotlib
Dataset: Synthetic sales data for March 2026, with deliberately planted quality issues for practice.
