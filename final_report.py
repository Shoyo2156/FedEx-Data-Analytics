
import os

os.makedirs("outputs", exist_ok=True)

report = """
# FedEx Supply Chain Data Analytics Project

## 1. Introduction

This project focuses on analyzing supply chain shipment data to understand delivery performance, transportation costs, vendor performance and operational efficiency. The analysis uses the SCMS Delivery History Dataset containing 10,324 shipment records and 33 original columns.

## 2. Business Problem and Objectives

Efficient shipment management is essential for controlling transportation expenses and ensuring timely deliveries. The main objectives are to identify delivery delays, compare transportation modes, analyze freight expenditure, evaluate vendor performance and identify data quality issues.

## 3. Dataset Description

The dataset contains shipment information across 43 countries, 73 vendors and 5 product groups. Important attributes include shipment mode, country, vendor, product group, delivery dates, shipment weight, freight cost and insurance cost.

## 4. Data Cleaning and Preprocessing

The original dataset was preserved while a separate cleaned dataset was created. Missing values, duplicate records, inconsistent date formats and non-numeric entries were investigated.

Date columns were converted into appropriate datetime formats. Weight and freight cost fields were converted into numeric columns while preserving special business annotations such as separately captured weight and freight included in commodity cost.

Missing values were not blindly replaced with zero or removed because they may represent meaningful business information.

## 5. Exploratory Data Analysis

Univariate, bivariate and multivariate analyses were performed using Pandas, Matplotlib and Seaborn.

A total of 23 visualizations were created to examine shipment distribution, delivery status, freight cost patterns, country performance, vendor performance and transportation mode comparisons.

## 6. Key Findings

The dataset contains 10,324 shipments. Of these, 6,324 shipments (61.26%) were delivered on time, 2,814 were delivered early and 1,186 (11.49%) were delayed.

Air transportation represents approximately 59.21% of all shipments. Ocean transportation has the lowest median freight cost per kilogram at approximately $1.68, although its average delivery difference is approximately 5.87 days.

Nigeria records the highest total freight expenditure at approximately $14.27 million.

SCMS from RDC handles 5,404 shipments and has a delayed shipment percentage of approximately 17.15%. The ARV product group represents 8,550 shipments and has a delayed shipment percentage of approximately 12.55%.

The median freight cost per kilogram is approximately $7.26, while the mean is approximately $38.93. This difference indicates a highly right-skewed distribution influenced by expensive shipments and outliers.

## 7. Business Recommendations

The organization should regularly monitor delayed shipments, investigate high-cost routes, review vendor delivery performance and evaluate transportation alternatives based on shipment urgency and cost.

Data collection processes should also be improved to reduce missing shipment information. High-volume product groups and destinations should receive additional monitoring.


## 8. Project Limitations and Future Scope

This analysis is based on historical shipment records. Some freight and weight values contain special annotations or missing information, which limits certain comparisons. Future work can include building an interactive Power BI dashboard, automating shipment data updates, monitoring delivery KPIs and performing predictive analysis to identify shipments that may be delayed. Additional route-level and distance-related information could also improve transportation cost analysis.


## 9. Conclusion

This project demonstrates how data analytics can support supply chain decision-making. The analysis identifies important patterns in delivery performance, freight expenditure, vendor operations and transportation modes.

The findings provide a foundation for further investigation and operational improvements. The analysis is descriptive and does not establish direct causation between shipment characteristics and delays or costs.
"""

word_count = len(report.split())

with open("outputs/final_report.md", "w", encoding="utf-8") as file:
    file.write(report)

print("Final Project Report created successfully!")
print(f"Word Count: {word_count}")
print("Location: outputs/final_report.md")

if 500 <= word_count <= 600:
    print("Word count requirement: PASSED")
else:
    print("Word count requirement: NOT MET - needs adjustment")
