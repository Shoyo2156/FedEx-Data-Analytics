
import os

os.makedirs("outputs", exist_ok=True)

report = """
========================================================
       FEDEX SUPPLY CHAIN DATA ANALYTICS
          BUSINESS INSIGHTS & RECOMMENDATIONS
========================================================

1. DELIVERY PERFORMANCE

Finding:
The dataset contains 10,324 shipments.
6,324 shipments were delivered on time (61.26%).
2,814 shipments were delivered early.
1,186 shipments were delayed (11.49%).

Business Impact:
Delivery delays can affect supply chain reliability,
customer satisfaction and product availability.

Recommendation:
Monitor delayed shipments and investigate recurring
delivery issues. Establish regular delivery performance
reviews.

--------------------------------------------------------

2. TRANSPORTATION MODE ANALYSIS

Finding:
Air transportation accounts for 59.21% of shipments.
Truck accounts for 27.41%.
Air Charter accounts for 6.30%.
Ocean accounts for 3.59%.

Ocean has the lowest median freight cost per kg
($1.68), but its average delivery difference is
+5.87 days.

Business Impact:
Heavy dependence on Air may increase transportation
expenses. Ocean may offer cost advantages when delivery
time is less critical.

Recommendation:
Evaluate transportation alternatives based on urgency,
route, shipment weight and total landed cost.
Do not shift shipments without checking service
requirements.

--------------------------------------------------------

3. COUNTRY-WISE FREIGHT ANALYSIS

Finding:
Nigeria has the highest total freight expenditure
at approximately $14.27 million.

Botswana has the highest median freight cost per kg
among countries with at least 30 valid records:
$38.94/kg.

Sudan follows at $37.07/kg.

Business Impact:
Some destinations may require additional freight
cost investigation and route-level evaluation.

Recommendation:
Review expensive shipments, transportation routes,
freight invoices and contract terms for these
destinations.

--------------------------------------------------------

4. VENDOR PERFORMANCE

Finding:
SCMS from RDC handles 5,404 shipments and has
a delayed shipment percentage of 17.15%.

Aurobindo Pharma Limited has a delayed percentage
of 14.07%.

CIPLA LIMITED has a delayed percentage of 13.14%.

Business Impact:
High shipment volumes combined with delivery delays
may affect overall supply chain performance.

Recommendation:
Conduct vendor performance reviews and investigate
the reasons behind late shipments.
Track vendor-wise on-time delivery rates.

--------------------------------------------------------

5. PRODUCT GROUP PERFORMANCE

Finding:
ARV accounts for 8,550 shipments and has a delayed
shipment percentage of 12.55%.

HRDT has a delayed percentage of 6.54%.

Business Impact:
ARV represents the largest shipment category and
therefore has a significant impact on overall
delivery performance.

Recommendation:
Prioritize ARV delivery monitoring and investigate
delayed orders by country, vendor and shipment mode.

--------------------------------------------------------

6. DATA QUALITY

Finding:
The dataset contains missing values in important
fields such as Shipment Mode, Dosage, Insurance,
Weight and Freight Cost.

Some weight and freight fields contain business
annotations rather than numeric values.

Business Impact:
Incomplete information can limit cost comparisons
and operational reporting.

Recommendation:
Improve shipment data entry and standardize
operational records. Preserve special business
annotations instead of treating them as ordinary
numeric values.

--------------------------------------------------------

7. OVERALL BUSINESS RECOMMENDATIONS

1. Improve delivery delay monitoring.
2. Review high-cost shipment routes.
3. Evaluate transportation mode alternatives.
4. Monitor vendor delivery performance.
5. Prioritize high-volume product groups.
6. Improve shipment data quality.
7. Develop a regular supply chain KPI dashboard.

--------------------------------------------------------

8. PROJECT CONCLUSION

The analysis of 10,324 supply chain shipment records
across 43 countries, 73 vendors and 5 product groups
provides useful insights into delivery performance,
freight expenditure and transportation patterns.

The findings identify opportunities to investigate
delivery delays, review freight costs and improve
operational monitoring.

The analysis is descriptive and identifies areas
for further investigation rather than proving
specific causes of delays or high costs.

========================================================
                 END OF REPORT
========================================================
"""

with open("outputs/business_insights.txt", "w", encoding="utf-8") as file:
    file.write(report)

print("Business Insights Report created successfully!")
print("Location: outputs/business_insights.txt")
