
from pathlib import Path
import requests
import pandas as pd

# 1. Create the raw data folder
Path("data/raw").mkdir(parents=True, exist_ok=True)

# 2. World Bank indicators
indicators = {
    "total_debt": "DT.DOD.DECT.CD",
    "ppg_debt": "DT.DOD.DPPG.CD",
    "private_nonguaranteed": "DT.DOD.DPNG.CD",
    "multilateral": "DT.DOD.MLAT.CD",
    "bilateral": "DT.DOD.BLAT.CD",
    "private_creditors": "DT.DOD.PRVT.CD",
    "interest_ppg": "DT.INT.DPPG.CD",
    "principal_ppg": "DT.AMT.DPPG.CD",
    "debt_service_exports": "DT.TDS.DPPG.XP.ZS"
}

# 3. Function to download one indicator
def fetch_indicator(name, code):

    url = (
        f"https://api.worldbank.org/v2/country/"
        f"KEN/indicator/{code}"
    )

    response = requests.get(
        url,
        params={
            "format": "json",
            "date": "1970:2025",
            "per_page": 100
        },
        timeout=60
    )

    response.raise_for_status()

    result = response.json()

    if not isinstance(result, list) or len(result) < 2:
        raise ValueError(f"Invalid API response: {code}")

    rows = result[1]

    if rows is None:
        raise ValueError(f"No records returned: {code}")

    records = []

    for row in rows:
        records.append({
            "year": int(row["date"]),
            name: row["value"]
        })

    return pd.DataFrame(records)


# 4. Create a complete year list
data = pd.DataFrame({
    "year": range(1970, 2026)
})

# 5. Download each indicator
for name, code in indicators.items():

    print(f"Downloading {name}...")

    try:

        indicator_data = fetch_indicator(name, code)

        data = data.merge(
            indicator_data,
            on="year",
            how="left",
            validate="one_to_one"
        )

        print(f"Successfully retrieved {name}")

    except Exception as error:

        print(f"Could not retrieve {name}: {error}")

        data[name] = float("nan")


# 6. Sort the data by year
data = data.sort_values("year")

# 7. Save the raw dataset
data.to_csv(
    "data/raw/kenya_debt_raw.csv",
    index=False
)

# 8. Display results
print("\nDATA DOWNLOAD COMPLETED")

print(data.head())

print("\nMissing observations:")
print(data.isna().sum())

print("\nDataset dimensions:")
print(data.shape)
