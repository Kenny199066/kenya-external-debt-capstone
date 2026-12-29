
from pathlib import Path
import pandas as pd
import numpy as np

# Create output folder
Path("data/processed").mkdir(
    parents=True,
    exist_ok=True
)

# Load raw dataset
df = pd.read_csv(
    "data/raw/kenya_debt_raw.csv"
)

# Display initial information
print("INITIAL DATA")
print(df.head())

print("\nDATA INFORMATION")
df.info()

print("\nMISSING VALUES")
print(df.isna().sum())

# Remove duplicate years
df = df.drop_duplicates(
    subset="year"
)

# Convert columns to numeric
for column in df.columns:

    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )

# Sort observations
df = df.sort_values(
    "year"
).reset_index(drop=True)

# Calculate annual debt growth
df["debt_growth_pct"] = (
    df["total_debt"].pct_change(fill_method=None) * 100
)

# Do not calculate growth across missing years
consecutive_years = df["year"].diff().eq(1)

df.loc[
    ~consecutive_years,
    "debt_growth_pct"
] = np.nan

# Save cleaned data
df.to_csv(
    "data/processed/kenya_debt_clean.csv",
    index=False
)

print("\nCLEANING COMPLETED")

print("\nFINAL DATA")
print(df.head())

print("\nAVAILABLE OBSERVATIONS")
print(df.count())

print("\nMISSING VALUES")
print(df.isna().sum())

# Data validation
assert df["year"].is_unique

assert df["year"].between(1970, 2025).all()

assert df["year"].is_monotonic_increasing

print("DATA VALIDATION SUCCESSFUL")


# -----------------------------------
# DESCRIPTIVE STATISTICS
# -----------------------------------

variables = [
    "total_debt",
    "ppg_debt",
    "interest_ppg",
    "principal_ppg",
    "debt_service_exports"
]

# Calculate summary statistics
summary = df[variables].describe().T

# Add additional statistics
summary["variance"] = df[variables].var()

summary["skewness"] = df[variables].skew()

summary["kurtosis"] = df[variables].kurt()

# Display results
print("\nDESCRIPTIVE STATISTICS")

print(summary)

# Save results
summary.to_csv(
    "data/processed/descriptive_statistics.csv"
)

print("\nSTATISTICS SAVED SUCCESSFULLY")


import matplotlib.pyplot as plt

# -----------------------------------
# HISTORICAL DEBT TREND
# -----------------------------------
import seaborn as sns
plt.figure(figsize=(12, 6))

plt.plot(
    df["year"],
    df["total_debt"] / 1e9,
    linewidth=2
)

plt.title(
    "Kenya's External Debt Stock (1970–2025)"
)

plt.xlabel("Year")

plt.ylabel(
    "External Debt (US$ Billions)"
)

plt.grid(alpha=0.3)

plt.tight_layout()

plt.savefig(
    "figures/external_debt_trend.png",
    dpi=300
)

plt.show()


# -----------------------------------
# DEBT DISTRIBUTION
# -----------------------------------

debt_values = (
    df["total_debt"].dropna() / 1e9
)

plt.figure(figsize=(10, 6))

sns.histplot(
    debt_values,
    bins=12,
    kde=True
)

plt.title(
    "Distribution of Kenya's External Debt"
)

plt.xlabel(
    "External Debt (US$ Billions)"
)

plt.ylabel("Number of Years")

plt.tight_layout()

plt.savefig(
    "figures/debt_distribution.png",
    dpi=300
)

plt.show()


# -----------------------------------
# CREDITOR COMPOSITION
# -----------------------------------

creditors = [
    "multilateral",
    "bilateral",
    "private_creditors"
]

creditor_data = df.set_index("year")[creditors]

creditor_data.plot.area(
    figsize=(12, 6),
    alpha=0.75
)

plt.title(
    "Kenya's PPG External Debt by Creditor"
)

plt.xlabel("Year")

plt.ylabel("Debt Stock (Current US$)")

plt.tight_layout()

plt.savefig(
    "figures/creditor_composition.png",
    dpi=300
)

plt.show()


# -----------------------------------
# CORRELATION ANALYSIS
# -----------------------------------

correlation_variables = [
    "total_debt",
    "interest_ppg",
    "principal_ppg",
    "debt_service_exports"
]

correlation = df[
    correlation_variables
].corr(min_periods=5)

print("\nCORRELATION MATRIX")

print(correlation)

# Save correlation table
correlation.to_csv(
    "data/processed/correlation_matrix.csv"
)

# Plot heatmap
plt.figure(figsize=(9, 6))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    vmin=-1,
    vmax=1
)

plt.title(
    "Correlation Between External Debt Indicators"
)

plt.tight_layout()

plt.savefig(
    "figures/correlation_heatmap.png",
    dpi=300
)

plt.show()

