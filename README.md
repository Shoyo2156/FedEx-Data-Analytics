
# FedEx Supply Chain Data Analytics

## Project Overview
An exploratory data analysis project on the SCMS Delivery History Dataset to understand shipment delivery performance, transportation costs, vendor operations and supply chain efficiency.

## Business Objectives
- Analyze shipment delivery performance.
- Identify delayed shipments.
- Compare freight costs across transportation modes.
- Evaluate country-wise and vendor-wise performance.
- Investigate missing values and data quality.
- Generate actionable business recommendations.

## Dataset
- **Records:** 10,324 shipments
- **Original Columns:** 33
- **Countries:** 43
- **Vendors:** 73
- **Product Groups:** 5

Dataset: `data/SCMS_Delivery_History_Dataset.csv`

## Tools & Technologies
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Git & GitHub
- VS Code

## Project Structure

```text
FedEx_Data_Analytics/
│
├── data/
│   └── SCMS_Delivery_History_Dataset.csv
│
├── outputs/
│   ├── visualizations/
│   │   └── 23 PNG charts
│   ├── business_insights.txt
│   └── final_report.md
│
├── main.py
├── business_insights.py
├── final_report.py
├── README.md
└── .gitignore
```

## Key Findings

- 61.26% of shipments were delivered on time.
- 11.49% of shipments were delayed.
- Air transportation accounted for approximately 59.21% of shipments.
- Nigeria recorded approximately $14.27 million in total freight expenditure.
- ARV was the largest product group, with 8,550 shipments.
- Median freight cost per kg was approximately $7.26.

## Visualizations

Created 23 visualizations covering:
- Univariate analysis
- Bivariate analysis
- Multivariate analysis
- Delivery performance
- Freight cost analysis
- Country and vendor comparisons

All charts are available in `outputs/visualizations/`.

## How to Run

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd FedEx_Data_Analytics
```

### 2. Create virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install libraries

```bash
pip install pandas numpy matplotlib seaborn
```

### 4. Run the analysis

```bash
python main.py
```

### 5. Generate reports

```bash
python business_insights.py
python final_report.py
```

## Business Recommendations

- Monitor delayed shipments.
- Investigate high-cost destinations and routes.
- Review vendor delivery performance.
- Evaluate transportation alternatives.
- Improve shipment data completeness.

## Conclusion

This project demonstrates how Python-based data analytics can help identify supply chain inefficiencies and support data-driven operational decisions.

**Note:** Findings are descriptive and do not establish causal relationships.
