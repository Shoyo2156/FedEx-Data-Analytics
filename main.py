
import pandas as pd

# 1. Load Dataset
df = pd.read_csv("data/SCMS_Delivery_History_Dataset.csv")

print("\n========== DATASET OVERVIEW ==========")

# 2. First 5 Rows
print("\nFirst 5 Rows:")
print(df.head())

# 3. Dataset Shape
print("\nDataset Shape:")
print(df.shape)

# 4. Column Names
print("\nColumn Names:")
print(df.columns.tolist())

# 5. Dataset Information
print("\nDataset Information:")
df.info()

# 6. Missing Values
print("\nMissing Values:")
print(df.isnull().sum()[df.isnull().sum() > 0])

# 7. Missing Value Percentage
print("\nMissing Value Percentage:")
missing_percent = (df.isnull().sum() / len(df)) * 100
print(missing_percent[missing_percent > 0].sort_values(ascending=False))

# 8. Duplicate Records
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# 9. Numerical Summary
print("\nNumerical Data Summary:")
print(df.describe())

print("\n========== CATEGORICAL ANALYSIS ==========")

# 10. Top 10 Countries
print("\nTop 10 Countries:")
print(df["Country"].value_counts().head(10))

# 11. Shipment Mode Distribution
print("\nShipment Mode Distribution:")
print(df["Shipment Mode"].value_counts())

# 12. Product Group Distribution
print("\nProduct Group Distribution:")
print(df["Product Group"].value_counts())

# 13. Top 10 Vendors
print("\nTop 10 Vendors:")
print(df["Vendor"].value_counts().head(10))

# 14. Top 10 Manufacturing Sites
print("\nTop 10 Manufacturing Sites:")
print(df["Manufacturing Site"].value_counts().head(10))

print("\n========== EDA STAGE 1 COMPLETED ==========")


print("\n========== DATA CLEANING INSPECTION ==========")

# Check Weight values
print("\nWeight Column - Sample Values:")
print(df["Weight (Kilograms)"].unique()[:20])

# Check Freight Cost values
print("\nFreight Cost Column - Sample Values:")
print(df["Freight Cost (USD)"].unique()[:20])

# Check Date Formats
date_columns = [
    "PQ First Sent to Client Date",
    "PO Sent to Vendor Date",
    "Scheduled Delivery Date",
    "Delivered to Client Date",
    "Delivery Recorded Date"
]

print("\nDate Column Samples:")
for col in date_columns:
    print(f"\n{col}:")
    print(df[col].head(5).tolist())


print("\n========== SPECIAL VALUE ANALYSIS ==========")

# 1. Special values in Weight
print("\nWeight - Non-numeric Values:")
weight_numeric = pd.to_numeric(df["Weight (Kilograms)"], errors="coerce")
print(df.loc[weight_numeric.isna(), "Weight (Kilograms)"].value_counts())

# 2. Special values in Freight Cost
print("\nFreight Cost - Non-numeric Values:")
freight_numeric = pd.to_numeric(df["Freight Cost (USD)"], errors="coerce")
print(df.loc[freight_numeric.isna(), "Freight Cost (USD)"].value_counts())

# 3. Special values in Date Columns
date_columns = [
    "PQ First Sent to Client Date",
    "PO Sent to Vendor Date",
    "Scheduled Delivery Date",
    "Delivered to Client Date",
    "Delivery Recorded Date"
]

print("\nDate Columns - Non-date Values:")

for col in date_columns:
    converted_dates = pd.to_datetime(
        df[col], format="%d-%b-%y", errors="coerce"
    )
    invalid_count = converted_dates.isna().sum()

    print(f"\n{col}: {invalid_count} invalid or missing dates")

    if invalid_count > 0:
        print(df.loc[converted_dates.isna(), col].value_counts().head(10))


print("\n========== REFERENCE VALUE CHECK ==========")

# Count records containing ASN/DN references
weight_reference = df["Weight (Kilograms)"].str.contains(
    r"See ASN|See DN", case=False, na=False
)

freight_reference = df["Freight Cost (USD)"].str.contains(
    r"See ASN|See DN", case=False, na=False
)

print("\nWeight ASN/DN References:", weight_reference.sum())
print("Freight ASN/DN References:", freight_reference.sum())

print("\nReferences Present in Both Columns:")
print((weight_reference & freight_reference).sum())

print("\nReferences Present in Weight Only:")
print((weight_reference & ~freight_reference).sum())

print("\nReferences Present in Freight Only:")
print((freight_reference & ~weight_reference).sum())

print("\n========== STAGE 2B: DATA CLEANING ==========")

# Create a separate copy of original dataset
clean_df = df.copy()

# Convert Weight into numeric values
clean_df["Weight_KG_Numeric"] = pd.to_numeric(
    clean_df["Weight (Kilograms)"],
    errors="coerce"
)

# Convert Freight Cost into numeric values
clean_df["Freight_Cost_USD_Numeric"] = pd.to_numeric(
    clean_df["Freight Cost (USD)"],
    errors="coerce"
)

# Check conversion results
print("\nWeight Conversion:")
print("Original Numeric Values:", df["Weight (Kilograms)"].apply(
    lambda x: pd.to_numeric(x, errors="coerce")
).notna().sum())
print("Cleaned Missing Values:", clean_df["Weight_KG_Numeric"].isna().sum())

print("\nFreight Cost Conversion:")
print("Original Numeric Values:", df["Freight Cost (USD)"].apply(
    lambda x: pd.to_numeric(x, errors="coerce")
).notna().sum())
print("Cleaned Missing Values:", clean_df["Freight_Cost_USD_Numeric"].isna().sum())

# Display cleaned columns
print("\nCleaned Weight and Freight Sample:")
print(clean_df[[
    "Weight (Kilograms)",
    "Weight_KG_Numeric",
    "Freight Cost (USD)",
    "Freight_Cost_USD_Numeric"
]].head(15))

print("\n========== STAGE 2B COMPLETED ==========")

print("\n========== STAGE 2C: SPECIAL VALUE CLASSIFICATION ==========")

# Weight special value categories
print("\nWeight Categories:")
print(
    df["Weight (Kilograms)"]
    .loc[clean_df["Weight_KG_Numeric"].isna()]
    .value_counts()
    .head(10)
)

# Freight special value categories
print("\nFreight Cost Categories:")
print(
    df["Freight Cost (USD)"]
    .loc[clean_df["Freight_Cost_USD_Numeric"].isna()]
    .value_counts()
    .head(10)
)

# Count special value categories
print("\nWeight Captured Separately:")
print(
    (df["Weight (Kilograms)"] == "Weight Captured Separately").sum()
)

print("\nFreight Included in Commodity Cost:")
print(
    (df["Freight Cost (USD)"] == "Freight Included in Commodity Cost").sum()
)

print("\nFreight Invoiced Separately:")
print(
    (df["Freight Cost (USD)"] == "Invoiced Separately").sum()
)

print("\n========== STAGE 2C COMPLETED ==========")

print("\n========== STAGE 2D: DATE FORMAT INSPECTION ==========")

date_columns = [
    "PQ First Sent to Client Date",
    "PO Sent to Vendor Date",
    "Scheduled Delivery Date",
    "Delivered to Client Date",
    "Delivery Recorded Date"
]

for col in date_columns:
    print(f"\n{col}")
    print(df[col].value_counts().head(15))

print("\n========== DATE INSPECTION COMPLETED ==========")


print("\n========== STAGE 2E: DATE CLEANING ==========")

# First two columns use mixed values and US-style dates (M/D/YY)
clean_df["PQ_First_Sent_Date_Clean"] = pd.to_datetime(
    clean_df["PQ First Sent to Client Date"],
    format="mixed",
    errors="coerce"
)

clean_df["PO_Sent_to_Vendor_Date_Clean"] = pd.to_datetime(
    clean_df["PO Sent to Vendor Date"],
    format="mixed",
    errors="coerce"
)

# Remaining three columns use DD-Mon-YY
date_columns = {
    "Scheduled Delivery Date": "Scheduled_Delivery_Date_Clean",
    "Delivered to Client Date": "Delivered_to_Client_Date_Clean",
    "Delivery Recorded Date": "Delivery_Recorded_Date_Clean"
}

for original_col, clean_col in date_columns.items():
    clean_df[clean_col] = pd.to_datetime(
        clean_df[original_col],
        format="%d-%b-%y",
        errors="coerce"
    )

# Check conversion results
print("\nDate Conversion Results:")

clean_date_columns = [
    "PQ_First_Sent_Date_Clean",
    "PO_Sent_to_Vendor_Date_Clean",
    "Scheduled_Delivery_Date_Clean",
    "Delivered_to_Client_Date_Clean",
    "Delivery_Recorded_Date_Clean"
]

for col in clean_date_columns:
    print(f"\n{col}")
    print("Valid Dates:", clean_df[col].notna().sum())
    print("Missing / Special Values:", clean_df[col].isna().sum())

# Display sample converted dates
print("\nConverted Date Samples:")
print(clean_df[clean_date_columns].head(15))

print("\n========== STAGE 2E COMPLETED ==========")


print("\n========== STAGE 2F: MISSING VALUE ANALYSIS ==========")

# 1. Missing value count and percentage
missing_summary = pd.DataFrame({
    "Missing Count": clean_df.isnull().sum(),
    "Missing Percentage": (
        clean_df.isnull().sum() / len(clean_df) * 100
    )
})

missing_summary = missing_summary[
    missing_summary["Missing Count"] > 0
].sort_values(by="Missing Count", ascending=False)

print("\nMissing Value Summary:")
print(missing_summary)

# 2. Shipment Mode analysis
print("\nShipment Mode - Distribution:")
print(clean_df["Shipment Mode"].value_counts(dropna=False))

# 3. Dosage analysis
print("\nDosage - Top 15 Values:")
print(clean_df["Dosage"].value_counts(dropna=False).head(15))

# 4. Insurance analysis
print("\nInsurance - Statistical Summary:")
print(clean_df["Line Item Insurance (USD)"].describe())

# 5. Inspect records with missing Shipment Mode
print("\nSample Records with Missing Shipment Mode:")
print(
    clean_df.loc[
        clean_df["Shipment Mode"].isna(),
        ["Country", "Vendor", "Product Group", "Shipment Mode"]
    ].head(10)
)

# 6. Inspect records with missing Dosage
print("\nSample Records with Missing Dosage:")
print(
    clean_df.loc[
        clean_df["Dosage"].isna(),
        ["Product Group", "Sub Classification", "Brand", "Dosage"]
    ].head(10)
)

# 7. Inspect records with missing Insurance
print("\nSample Records with Missing Insurance:")
print(
    clean_df.loc[
        clean_df["Line Item Insurance (USD)"].isna(),
        ["Country", "Line Item Value", "Pack Price",
         "Line Item Insurance (USD)"]
    ].head(10)
)

print("\n========== STAGE 2F COMPLETED ==========")


print("\n========== STAGE 2G: MISSING VALUE PATTERN ANALYSIS ==========")

# 1. Missing Dosage by Product Group
print("\nMissing Dosage by Product Group:")
print(
    clean_df[clean_df["Dosage"].isna()]
    ["Product Group"]
    .value_counts()
)

# 2. Missing Dosage by Sub Classification
print("\nMissing Dosage by Sub Classification:")
print(
    clean_df[clean_df["Dosage"].isna()]
    ["Sub Classification"]
    .value_counts()
)

# 3. Missing Shipment Mode by Country
print("\nMissing Shipment Mode by Country - Top 15:")
print(
    clean_df[clean_df["Shipment Mode"].isna()]
    ["Country"]
    .value_counts()
    .head(15)
)

# 4. Missing Shipment Mode by Product Group
print("\nMissing Shipment Mode by Product Group:")
print(
    clean_df[clean_df["Shipment Mode"].isna()]
    ["Product Group"]
    .value_counts()
)

# 5. Missing Insurance by Country
print("\nMissing Insurance by Country - Top 15:")
print(
    clean_df[clean_df["Line Item Insurance (USD)"].isna()]
    ["Country"]
    .value_counts()
    .head(15)
)

# 6. Insurance missing percentage by Product Group
print("\nInsurance Missing Percentage by Product Group:")
insurance_missing = clean_df.groupby("Product Group")[
    "Line Item Insurance (USD)"
].apply(lambda x: x.isna().mean() * 100)

print(insurance_missing.sort_values(ascending=False))

print("\n========== STAGE 2G COMPLETED ==========")

print("\n========== STAGE 2H: DATA QUALITY STATUS ==========")

# 1. Dosage Status
clean_df["Dosage_Status"] = clean_df["Dosage"].apply(
    lambda x: "Available" if pd.notna(x) else "Missing"
)

# 2. Shipment Mode Status
clean_df["Shipment_Mode_Status"] = clean_df["Shipment Mode"].apply(
    lambda x: "Available" if pd.notna(x) else "Missing"
)

# 3. Insurance Status
clean_df["Insurance_Status"] = clean_df[
    "Line Item Insurance (USD)"
].apply(
    lambda x: "Available" if pd.notna(x) else "Missing"
)

# 4. Weight Status
clean_df["Weight_Status"] = "Numeric Value"

clean_df.loc[
    clean_df["Weight (Kilograms)"] == "Weight Captured Separately",
    "Weight_Status"
] = "Captured Separately"

clean_df.loc[
    clean_df["Weight (Kilograms)"].str.contains(
        r"See ASN|See DN", case=False, na=False
    ),
    "Weight_Status"
] = "Reference Available"

# 5. Freight Cost Status
clean_df["Freight_Status"] = "Numeric Value"

clean_df.loc[
    clean_df["Freight Cost (USD)"] == "Freight Included in Commodity Cost",
    "Freight_Status"
] = "Included in Commodity Cost"

clean_df.loc[
    clean_df["Freight Cost (USD)"] == "Invoiced Separately",
    "Freight_Status"
] = "Invoiced Separately"

clean_df.loc[
    clean_df["Freight Cost (USD)"].str.contains(
        r"See ASN|See DN", case=False, na=False
    ),
    "Freight_Status"
] = "Reference Available"

# 6. Display status distributions
status_columns = [
    "Dosage_Status",
    "Shipment_Mode_Status",
    "Insurance_Status",
    "Weight_Status",
    "Freight_Status"
]

for col in status_columns:
    print(f"\n{col}:")
    print(clean_df[col].value_counts())

print("\n========== STAGE 2H COMPLETED ==========")

print("\n========== STAGE 3A: DELIVERY PERFORMANCE ==========")

# 1. Calculate Delivery Delay
clean_df["Delivery_Delay_Days"] = (
    clean_df["Delivered_to_Client_Date_Clean"]
    - clean_df["Scheduled_Delivery_Date_Clean"]
).dt.days

# 2. Classify Delivery Status
clean_df["Delivery_Status"] = clean_df["Delivery_Delay_Days"].apply(
    lambda x: (
        "Delayed" if x > 0
        else "On Time" if x == 0
        else "Early"
    )
)

# 3. Display delivery statistics
print("\nDelivery Status Distribution:")
print(clean_df["Delivery_Status"].value_counts())

print("\nDelivery Delay Statistics:")
print(clean_df["Delivery_Delay_Days"].describe())

print("\nAverage Delivery Delay:")
print(clean_df["Delivery_Delay_Days"].mean())

# 4. Sample output
print("\nDelivery Performance Sample:")
print(clean_df[[
    "Scheduled Delivery Date",
    "Delivered to Client Date",
    "Delivery_Delay_Days",
    "Delivery_Status"
]].head(15))

print("\n========== STAGE 3A COMPLETED ==========")

print("\n========== STAGE 3B: FREIGHT COST ANALYSIS ==========")

# Calculate Freight Cost per KG
clean_df["Freight_Cost_Per_KG"] = (
    clean_df["Freight_Cost_USD_Numeric"]
    / clean_df["Weight_KG_Numeric"]
)

# Handle zero or invalid weight
clean_df.loc[
    clean_df["Weight_KG_Numeric"] <= 0,
    "Freight_Cost_Per_KG"
] = float("nan")

# Freight cost statistics
print("\nFreight Cost per KG Statistics:")
print(clean_df["Freight_Cost_Per_KG"].describe())

# Valid records
print("\nValid Freight Cost per KG Records:")
print(clean_df["Freight_Cost_Per_KG"].notna().sum())

# Top 10 highest freight cost per KG
print("\nTop 10 Highest Freight Cost per KG:")
print(
    clean_df[
        ["Country", "Shipment Mode", "Weight_KG_Numeric",
         "Freight_Cost_USD_Numeric", "Freight_Cost_Per_KG"]
    ]
    .sort_values("Freight_Cost_Per_KG", ascending=False)
    .head(10)
)

print("\n========== STAGE 3B COMPLETED ==========")

print("\n========== STAGE 3C: OUTLIER INVESTIGATION ==========")

# Calculate Quartiles
Q1 = clean_df["Freight_Cost_Per_KG"].quantile(0.25)
Q3 = clean_df["Freight_Cost_Per_KG"].quantile(0.75)

IQR = Q3 - Q1

# Calculate Outlier Limits
lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

print("\nQ1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)
print("Lower Limit:", lower_limit)
print("Upper Limit:", upper_limit)

# Identify Outliers
outliers = clean_df[
    (clean_df["Freight_Cost_Per_KG"] < lower_limit) |
    (clean_df["Freight_Cost_Per_KG"] > upper_limit)
]

print("\nTotal Outliers:", len(outliers))

print("\nOutlier Percentage:")
print((len(outliers) / clean_df["Freight_Cost_Per_KG"].notna().sum()) * 100)

print("\nTop 15 Outlier Records:")
print(
    outliers[[
        "Country",
        "Shipment Mode",
        "Weight_KG_Numeric",
        "Freight_Cost_USD_Numeric",
        "Freight_Cost_Per_KG"
    ]]
    .sort_values("Freight_Cost_Per_KG", ascending=False)
    .head(15)
)

print("\n========== STAGE 3C COMPLETED ==========")

print("\n========== STAGE 3D: OUTLIER DETAILS ==========")

# 1. Outliers by Shipment Mode
print("\nOutliers by Shipment Mode:")
print(outliers["Shipment Mode"].value_counts(dropna=False))

# 2. Outliers by Country - Top 10
print("\nOutliers by Country:")
print(outliers["Country"].value_counts().head(10))

# 3. Outlier Weight Statistics
print("\nOutlier Weight Statistics:")
print(outliers["Weight_KG_Numeric"].describe())

# 4. Detailed Top 15 Outliers
print("\nDetailed Top 15 Outlier Records:")

print(
    outliers[[
        "ID",
        "Country",
        "Product Group",
        "Item Description",
        "Vendor",
        "Shipment Mode",
        "Line Item Quantity",
        "Line Item Value",
        "Weight_KG_Numeric",
        "Freight_Cost_USD_Numeric",
        "Freight_Cost_Per_KG"
    ]]
    .sort_values("Freight_Cost_Per_KG", ascending=False)
    .head(15)
    .to_string(index=False)
)

print("\n========== STAGE 3D COMPLETED ==========")

print("\n========== STAGE 3E: SHIPMENT MODE COST COMPARISON ==========")

# Group data by Shipment Mode
mode_analysis = (
    clean_df.groupby("Shipment Mode")["Freight_Cost_Per_KG"]
    .agg(["count", "mean", "median", "min", "max"])
    .sort_values("median", ascending=False)
)

print("\nFreight Cost per KG by Shipment Mode:")
print(mode_analysis)

# Compare delivery delay by Shipment Mode
delay_analysis = (
    clean_df.groupby("Shipment Mode")["Delivery_Delay_Days"]
    .agg(["count", "mean", "median"])
    .sort_values("mean", ascending=False)
)

print("\nDelivery Delay by Shipment Mode:")
print(delay_analysis)

print("\n========== STAGE 3E COMPLETED ==========")

print("\n========== STAGE 3F: COUNTRY DELIVERY ANALYSIS ==========")

# Country-wise delivery performance
country_analysis = (
    clean_df.groupby("Country")
    .agg(
        Total_Shipments=("ID", "count"),
        Average_Delay=("Delivery_Delay_Days", "mean"),
        Median_Delay=("Delivery_Delay_Days", "median"),
        Delayed_Shipments=(
            "Delivery_Status",
            lambda x: (x == "Delayed").sum()
        ),
        On_Time_Shipments=(
            "Delivery_Status",
            lambda x: (x == "On Time").sum()
        )
    )
)

# Calculate delayed shipment percentage
country_analysis["Delayed_Percentage"] = (
    country_analysis["Delayed_Shipments"]
    / country_analysis["Total_Shipments"] * 100
)

# Countries with highest average delay
print("\nTop 10 Countries by Average Delivery Delay:")
print(
    country_analysis
    .sort_values("Average_Delay", ascending=False)
    .head(10)
)

# Countries with highest delayed percentage
print("\nTop 10 Countries by Delayed Percentage:")
print(
    country_analysis
    .sort_values("Delayed_Percentage", ascending=False)
    .head(10)
)

print("\n========== STAGE 3F COMPLETED ==========")

print("\n========== STAGE 3G: PRODUCT GROUP DELIVERY ANALYSIS ==========")

product_analysis = (
    clean_df.groupby("Product Group")
    .agg(
        Total_Shipments=("ID", "count"),
        Average_Delay=("Delivery_Delay_Days", "mean"),
        Median_Delay=("Delivery_Delay_Days", "median"),
        Delayed_Shipments=(
            "Delivery_Status",
            lambda x: (x == "Delayed").sum()
        ),
        On_Time_Shipments=(
            "Delivery_Status",
            lambda x: (x == "On Time").sum()
        ),
        Early_Shipments=(
            "Delivery_Status",
            lambda x: (x == "Early").sum()
        )
    )
)

product_analysis["Delayed_Percentage"] = (
    product_analysis["Delayed_Shipments"]
    / product_analysis["Total_Shipments"] * 100
)

print("\nDelivery Performance by Product Group:")
print(
    product_analysis.sort_values(
        "Delayed_Percentage",
        ascending=False
    )
)

print("\n========== STAGE 3G COMPLETED ==========")

print("\n========== STAGE 3H: VENDOR DELIVERY ANALYSIS ==========")

vendor_analysis = (
    clean_df.groupby("Vendor")
    .agg(
        Total_Shipments=("ID", "count"),
        Average_Delay=("Delivery_Delay_Days", "mean"),
        Delayed_Shipments=(
            "Delivery_Status",
            lambda x: (x == "Delayed").sum()
        ),
        On_Time_Shipments=(
            "Delivery_Status",
            lambda x: (x == "On Time").sum()
        )
    )
)

vendor_analysis["Delayed_Percentage"] = (
    vendor_analysis["Delayed_Shipments"]
    / vendor_analysis["Total_Shipments"] * 100
)

# Consider only vendors with at least 30 shipments
reliable_vendors = vendor_analysis[
    vendor_analysis["Total_Shipments"] >= 30
]

print("\nTop 10 Vendors by Delayed Percentage:")
print(
    reliable_vendors
    .sort_values("Delayed_Percentage", ascending=False)
    .head(10)
)

print("\nTop 10 Vendors by Shipment Volume:")
print(
    reliable_vendors
    .sort_values("Total_Shipments", ascending=False)
    .head(10)
)

print("\n========== STAGE 3H COMPLETED ==========")

print("\n========== STAGE 3I: VENDOR FREIGHT COST ANALYSIS ==========")

vendor_cost_analysis = (
    clean_df.groupby("Vendor")
    .agg(
        Total_Shipments=("ID", "count"),
        Average_Freight_Per_KG=("Freight_Cost_Per_KG", "mean"),
        Median_Freight_Per_KG=("Freight_Cost_Per_KG", "median"),
        Total_Freight_Cost=("Freight_Cost_USD_Numeric", "sum"),
        Valid_Freight_Records=("Freight_Cost_Per_KG", "count")
    )
)

# Keep vendors with at least 30 valid freight-per-kg records
reliable_cost_vendors = vendor_cost_analysis[
    vendor_cost_analysis["Valid_Freight_Records"] >= 30
]

print("\nTop 10 Vendors by Median Freight Cost per KG:")
print(
    reliable_cost_vendors
    .sort_values("Median_Freight_Per_KG", ascending=False)
    .head(10)
)

print("\nTop 10 Vendors by Total Freight Cost:")
print(
    reliable_cost_vendors
    .sort_values("Total_Freight_Cost", ascending=False)
    .head(10)
)

print("\n========== STAGE 3I COMPLETED ==========")

print("\n========== STAGE 3J: COUNTRY FREIGHT COST ANALYSIS ==========")

country_cost_analysis = (
    clean_df.groupby("Country")
    .agg(
        Total_Shipments=("ID", "count"),
        Average_Freight_Per_KG=("Freight_Cost_Per_KG", "mean"),
        Median_Freight_Per_KG=("Freight_Cost_Per_KG", "median"),
        Total_Freight_Cost=("Freight_Cost_USD_Numeric", "sum"),
        Valid_Freight_Records=("Freight_Cost_Per_KG", "count")
    )
)

# Consider countries with at least 30 valid records
reliable_countries = country_cost_analysis[
    country_cost_analysis["Valid_Freight_Records"] >= 30
]

print("\nTop 10 Countries by Median Freight Cost per KG:")
print(
    reliable_countries
    .sort_values("Median_Freight_Per_KG", ascending=False)
    .head(10)
    .round(2)
)

print("\nTop 10 Countries by Total Freight Cost:")
print(
    reliable_countries
    .sort_values("Total_Freight_Cost", ascending=False)
    .head(10)
    .round(2)
)

print("\n========== STAGE 3J COMPLETED ==========")

print("\n========== STAGE 3K: SHIPMENT MODE ANALYSIS ==========")

mode_distribution = (
    clean_df.groupby("Shipment Mode", dropna=False)
    .agg(
        Total_Shipments=("ID", "count"),
        Average_Delay=("Delivery_Delay_Days", "mean"),
        Delayed_Shipments=(
            "Delivery_Status",
            lambda x: (x == "Delayed").sum()
        ),
        Average_Freight_Per_KG=("Freight_Cost_Per_KG", "mean"),
        Median_Freight_Per_KG=("Freight_Cost_Per_KG", "median")
    )
)

mode_distribution["Shipment_Percentage"] = (
    mode_distribution["Total_Shipments"]
    / len(clean_df) * 100
)

print("\nShipment Mode Distribution and Performance:")
print(mode_distribution.round(2).sort_values(
    "Total_Shipments", ascending=False
))

print("\n========== STAGE 3K COMPLETED ==========")

print("\n========== STAGE 3L: OVERALL BUSINESS KPI SUMMARY ==========")

total_shipments = len(clean_df)

on_time = (clean_df["Delivery_Status"] == "On Time").sum()
early = (clean_df["Delivery_Status"] == "Early").sum()
delayed = (clean_df["Delivery_Status"] == "Delayed").sum()

total_freight = clean_df["Freight_Cost_USD_Numeric"].sum()

valid_freight_kg = clean_df["Freight_Cost_Per_KG"].dropna()

print("\n--- DELIVERY KPIs ---")
print("Total Shipments:", total_shipments)
print("On-Time Shipments:", on_time)
print("Early Shipments:", early)
print("Delayed Shipments:", delayed)

print("On-Time Percentage:", round(on_time / total_shipments * 100, 2), "%")
print("Delayed Percentage:", round(delayed / total_shipments * 100, 2), "%")

print("\n--- FREIGHT KPIs ---")
print("Total Freight Cost: $", round(total_freight, 2))
print("Average Freight Cost per KG: $", round(valid_freight_kg.mean(), 2))
print("Median Freight Cost per KG: $", round(valid_freight_kg.median(), 2))

print("\n--- BUSINESS COVERAGE ---")
print("Countries:", clean_df["Country"].nunique())
print("Vendors:", clean_df["Vendor"].nunique())
print("Product Groups:", clean_df["Product Group"].nunique())

print("\n========== STAGE 3L COMPLETED ==========")


# ============================================================
# STAGE 4: COMPLETE DATA VISUALIZATION (23 CHARTS)
# ============================================================

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
import os

print("\n========== STAGE 4: DATA VISUALIZATION ==========")

# Create output directory
os.makedirs("outputs/visualizations", exist_ok=True)

sns.set_theme(style="whitegrid")

# Common function to save charts
def save_chart(filename):
    plt.tight_layout()
    plt.savefig(
        f"outputs/visualizations/{filename}",
        dpi=300,
        bbox_inches="tight"
    )
    plt.close()
    print(f"Saved: {filename}")


# ============================================================
# PART A: UNIVARIATE ANALYSIS (CHARTS 1-8)
# ============================================================

print("\n--- UNIVARIATE ANALYSIS ---")

# CHART 1: Shipment Mode Distribution
plt.figure(figsize=(9, 5))
mode_counts = clean_df["Shipment Mode"].fillna("Missing").value_counts()
ax = sns.barplot(x=mode_counts.index, y=mode_counts.values)
ax.bar_label(ax.containers[0])
plt.title("Shipment Mode Distribution")
plt.xlabel("Shipment Mode")
plt.ylabel("Number of Shipments")
save_chart("chart_01_shipment_mode.png")


# CHART 2: Product Group Distribution
plt.figure(figsize=(9, 5))
product_counts = clean_df["Product Group"].value_counts()
ax = sns.barplot(x=product_counts.index, y=product_counts.values)
ax.bar_label(ax.containers[0])
plt.title("Product Group Distribution")
plt.xlabel("Product Group")
plt.ylabel("Number of Shipments")
save_chart("chart_02_product_group.png")


# CHART 3: Delivery Status Distribution
plt.figure(figsize=(8, 5))
status_counts = clean_df["Delivery_Status"].value_counts()
ax = sns.barplot(x=status_counts.index, y=status_counts.values)
ax.bar_label(ax.containers[0])
plt.title("Delivery Status Distribution")
plt.xlabel("Delivery Status")
plt.ylabel("Number of Shipments")
save_chart("chart_03_delivery_status.png")


# CHART 4: Top 10 Countries by Shipment Volume
plt.figure(figsize=(11, 6))
top_countries = clean_df["Country"].value_counts().head(10)
sns.barplot(x=top_countries.values, y=top_countries.index)
plt.title("Top 10 Countries by Shipment Volume")
plt.xlabel("Number of Shipments")
plt.ylabel("Country")
save_chart("chart_04_top_countries.png")


# CHART 5: Top 10 Vendors by Shipment Volume
plt.figure(figsize=(11, 6))
top_vendors = clean_df["Vendor"].value_counts().head(10)
sns.barplot(x=top_vendors.values, y=top_vendors.index)
plt.title("Top 10 Vendors by Shipment Volume")
plt.xlabel("Number of Shipments")
plt.ylabel("Vendor")
save_chart("chart_05_top_vendors.png")


# CHART 6: Freight Cost per KG Distribution
plt.figure(figsize=(10, 5))
freight_data = clean_df["Freight_Cost_Per_KG"].dropna()
upper = freight_data.quantile(0.99)
sns.histplot(
    freight_data[freight_data <= upper],
    bins=40,
    kde=True
)
plt.title("Freight Cost per KG Distribution (99th Percentile View)")
plt.xlabel("Freight Cost per KG (USD)")
plt.ylabel("Frequency")
save_chart("chart_06_freight_distribution.png")


# CHART 7: Delivery Delay Distribution
plt.figure(figsize=(10, 5))
delay_data = clean_df["Delivery_Delay_Days"].dropna()
lower = delay_data.quantile(0.01)
upper = delay_data.quantile(0.99)
sns.histplot(
    delay_data[(delay_data >= lower) & (delay_data <= upper)],
    bins=40,
    kde=True
)
plt.title("Delivery Delay Distribution (Central 98% View)")
plt.xlabel("Delivery Difference in Days")
plt.ylabel("Frequency")
save_chart("chart_07_delivery_delay_distribution.png")


# CHART 8: Missing Values by Column
plt.figure(figsize=(12, 7))
missing_pct = (
    clean_df.isnull().mean().mul(100)
    .sort_values(ascending=False)
)
missing_pct = missing_pct[missing_pct > 0]
sns.barplot(x=missing_pct.values, y=missing_pct.index)
plt.title("Missing Values Percentage by Column")
plt.xlabel("Missing Values (%)")
plt.ylabel("Column")
save_chart("chart_08_missing_values.png")


# ============================================================
# PART B: BIVARIATE ANALYSIS (CHARTS 9-17)
# ============================================================

print("\n--- BIVARIATE ANALYSIS ---")

# CHART 9: Shipment Mode vs Delivery Status
plt.figure(figsize=(10, 6))
sns.countplot(
    data=clean_df,
    x="Shipment Mode",
    hue="Delivery_Status",
    order=["Air", "Truck", "Air Charter", "Ocean"]
)
plt.title("Shipment Mode vs Delivery Status")
plt.xlabel("Shipment Mode")
plt.ylabel("Number of Shipments")
save_chart("chart_09_mode_vs_delivery.png")


# CHART 10: Product Group vs Delivery Status
plt.figure(figsize=(10, 6))
sns.countplot(
    data=clean_df,
    x="Product Group",
    hue="Delivery_Status"
)
plt.title("Product Group vs Delivery Status")
plt.xlabel("Product Group")
plt.ylabel("Number of Shipments")
save_chart("chart_10_product_vs_delivery.png")


# CHART 11: Country vs Delayed Percentage
country_chart = country_analysis[
    country_analysis["Total_Shipments"] >= 50
].sort_values("Delayed_Percentage", ascending=False).head(10)

plt.figure(figsize=(11, 6))
sns.barplot(
    x=country_chart["Delayed_Percentage"].values,
    y=country_chart.index
)
plt.title("Top 10 Countries by Delayed Shipment Percentage")
plt.xlabel("Delayed Shipments (%)")
plt.ylabel("Country")
save_chart("chart_11_country_delay.png")


# CHART 12: Vendor vs Delayed Percentage
vendor_chart = vendor_analysis[
    vendor_analysis["Total_Shipments"] >= 30
].sort_values("Delayed_Percentage", ascending=False).head(10)

plt.figure(figsize=(11, 6))
sns.barplot(
    x=vendor_chart["Delayed_Percentage"].values,
    y=vendor_chart.index
)
plt.title("Top 10 Vendors by Delayed Shipment Percentage")
plt.xlabel("Delayed Shipments (%)")
plt.ylabel("Vendor")
save_chart("chart_12_vendor_delay.png")


# CHART 13: Shipment Mode vs Median Freight Cost
plt.figure(figsize=(9, 5))
mode_cost = (
    clean_df.groupby("Shipment Mode")["Freight_Cost_Per_KG"]
    .median()
    .dropna()
    .sort_values(ascending=False)
)
sns.barplot(x=mode_cost.index, y=mode_cost.values)
plt.title("Shipment Mode vs Median Freight Cost per KG")
plt.xlabel("Shipment Mode")
plt.ylabel("Median Freight Cost per KG (USD)")
save_chart("chart_13_mode_freight_cost.png")


# CHART 14: Product Group vs Median Freight Cost
plt.figure(figsize=(9, 5))
product_cost = (
    clean_df.groupby("Product Group")["Freight_Cost_Per_KG"]
    .median()
    .dropna()
    .sort_values(ascending=False)
)
sns.barplot(x=product_cost.index, y=product_cost.values)
plt.title("Product Group vs Median Freight Cost per KG")
plt.xlabel("Product Group")
plt.ylabel("Median Freight Cost per KG (USD)")
save_chart("chart_14_product_freight_cost.png")


# CHART 15: Country vs Total Freight Cost
plt.figure(figsize=(11, 6))
country_freight = (
    clean_df.groupby("Country")["Freight_Cost_USD_Numeric"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)
sns.barplot(x=country_freight.values, y=country_freight.index)
plt.title("Top 10 Countries by Total Freight Cost")
plt.xlabel("Total Freight Cost (USD)")
plt.ylabel("Country")
save_chart("chart_15_country_freight.png")


# CHART 16: Weight vs Freight Cost
scatter_data = clean_df[
    ["Weight_KG_Numeric", "Freight_Cost_USD_Numeric"]
].dropna()

scatter_data = scatter_data[
    (scatter_data["Weight_KG_Numeric"] > 0) &
    (scatter_data["Freight_Cost_USD_Numeric"] >= 0)
]

scatter_data = scatter_data.sample(
    n=min(3000, len(scatter_data)),
    random_state=42
)

plt.figure(figsize=(9, 6))
sns.scatterplot(
    data=scatter_data,
    x="Weight_KG_Numeric",
    y="Freight_Cost_USD_Numeric",
    alpha=0.5
)
plt.title("Shipment Weight vs Freight Cost")
plt.xlabel("Weight (KG)")
plt.ylabel("Freight Cost (USD)")
save_chart("chart_16_weight_vs_freight.png")


# CHART 17: Freight Cost per KG vs Delivery Delay
scatter_data = clean_df[
    ["Freight_Cost_Per_KG", "Delivery_Delay_Days"]
].dropna()

scatter_data = scatter_data[
    scatter_data["Freight_Cost_Per_KG"] <=
    scatter_data["Freight_Cost_Per_KG"].quantile(0.99)
]

scatter_data = scatter_data.sample(
    n=min(3000, len(scatter_data)),
    random_state=42
)

plt.figure(figsize=(9, 6))
sns.scatterplot(
    data=scatter_data,
    x="Freight_Cost_Per_KG",
    y="Delivery_Delay_Days",
    alpha=0.5
)
plt.title("Freight Cost per KG vs Delivery Delay")
plt.xlabel("Freight Cost per KG (USD)")
plt.ylabel("Delivery Delay (Days)")
save_chart("chart_17_freight_vs_delay.png")


# ============================================================
# PART C: MULTIVARIATE ANALYSIS (CHARTS 18-23)
# ============================================================

print("\n--- MULTIVARIATE ANALYSIS ---")

# CHART 18: Correlation Heatmap
plt.figure(figsize=(11, 8))

correlation_columns = [
    "Line Item Quantity",
    "Line Item Value",
    "Pack Price",
    "Unit Price",
    "Weight_KG_Numeric",
    "Freight_Cost_USD_Numeric",
    "Freight_Cost_Per_KG",
    "Delivery_Delay_Days",
    "Line Item Insurance (USD)"
]

correlation_data = clean_df[correlation_columns].corr()

sns.heatmap(
    correlation_data,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)
plt.title("Correlation Heatmap of Shipment Variables")
save_chart("chart_18_correlation_heatmap.png")


# CHART 19: Country vs Shipment Mode Heatmap
top_10_country_names = clean_df["Country"].value_counts().head(10).index

country_mode_data = clean_df[
    clean_df["Country"].isin(top_10_country_names)
]

country_mode_pivot = pd.crosstab(
    country_mode_data["Country"],
    country_mode_data["Shipment Mode"]
)

plt.figure(figsize=(11, 7))
sns.heatmap(
    country_mode_pivot,
    annot=True,
    fmt="d",
    cmap="YlGnBu"
)
plt.title("Country vs Shipment Mode Distribution")
plt.xlabel("Shipment Mode")
plt.ylabel("Country")
save_chart("chart_19_country_mode_heatmap.png")


# CHART 20: Product Group vs Shipment Mode Delivery Performance
product_mode_data = clean_df.dropna(
    subset=["Shipment Mode", "Product Group"]
)

product_mode_pivot = pd.pivot_table(
    product_mode_data,
    index="Product Group",
    columns="Shipment Mode",
    values="Delivery_Status",
    aggfunc=lambda x: (x == "Delayed").mean() * 100
)

plt.figure(figsize=(10, 6))
sns.heatmap(
    product_mode_pivot,
    annot=True,
    fmt=".1f",
    cmap="YlOrRd"
)
plt.title("Delayed Shipment Percentage: Product Group vs Mode")
plt.xlabel("Shipment Mode")
plt.ylabel("Product Group")
save_chart("chart_20_product_mode_delay_heatmap.png")


# CHART 21: Country Delivery Performance
country_multi = country_analysis[
    country_analysis["Total_Shipments"] >= 50
].copy()

plt.figure(figsize=(10, 6))
sns.scatterplot(
    data=country_multi,
    x="Average_Delay",
    y="Delayed_Percentage",
    size="Total_Shipments",
    sizes=(40, 500),
    alpha=0.7
)
plt.title("Country Delivery Performance: Delay vs Delayed Percentage")
plt.xlabel("Average Delivery Delay (Days)")
plt.ylabel("Delayed Shipments (%)")
save_chart("chart_21_country_performance.png")


# CHART 22: Vendor Freight Cost vs Delivery Performance
vendor_multi = vendor_analysis[
    vendor_analysis["Total_Shipments"] >= 30
].copy()

vendor_multi = vendor_multi.merge(
    vendor_cost_analysis[
        ["Median_Freight_Per_KG"]
    ],
    left_index=True,
    right_index=True
)

plt.figure(figsize=(11, 7))
sns.scatterplot(
    data=vendor_multi,
    x="Median_Freight_Per_KG",
    y="Delayed_Percentage",
    size="Total_Shipments",
    sizes=(40, 500),
    alpha=0.7
)
plt.title("Vendor Freight Cost vs Delivery Performance")
plt.xlabel("Median Freight Cost per KG (USD)")
plt.ylabel("Delayed Shipments (%)")
save_chart("chart_22_vendor_cost_performance.png")


# CHART 23: Shipment Mode vs Country vs Average Delay
top_countries_for_delay = (
    clean_df["Country"].value_counts().head(8).index
)

mode_country_data = clean_df[
    clean_df["Country"].isin(top_countries_for_delay)
    & clean_df["Shipment Mode"].notna()
]

mode_country_pivot = pd.pivot_table(
    mode_country_data,
    index="Country",
    columns="Shipment Mode",
    values="Delivery_Delay_Days",
    aggfunc="mean"
)

plt.figure(figsize=(11, 7))
sns.heatmap(
    mode_country_pivot,
    annot=True,
    fmt=".1f",
    cmap="coolwarm",
    center=0
)
plt.title("Average Delivery Delay: Country vs Shipment Mode")
plt.xlabel("Shipment Mode")
plt.ylabel("Country")
save_chart("chart_23_country_mode_delay_heatmap.png")


# ============================================================
# FINAL SUMMARY
# ============================================================

print("\n========== STAGE 4 COMPLETED ==========")
print("Total Visualizations Created: 23")
print("Output Folder: outputs/visualizations/")
print("Univariate Charts: 8")
print("Bivariate Charts: 9")
print("Multivariate Charts: 6")
print("All charts saved at 300 DPI.")
