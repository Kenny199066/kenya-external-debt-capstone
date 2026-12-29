
import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Kenya External Debt",
    layout="wide"
)

# Dashboard title
st.title("Kenya External Debt Dashboard")

st.write(
    "Statistical Analysis of Kenya's External Debt "
    "(1970–2025)"
)

# Load processed data
df = pd.read_csv(
    "data/processed/kenya_debt_clean.csv"
)

# Sidebar
st.sidebar.header("Dashboard Filters")

# Year selection
start_year, end_year = st.sidebar.slider(
    "Select period",
    1970,
    2025,
    (1970, 2025)
)

filtered = df[
    df["year"].between(start_year, end_year)
]

# Indicators
indicators = {
    "Total External Debt": "total_debt",
    "PPG External Debt": "ppg_debt",
    "Interest Payments": "interest_ppg",
    "Principal Repayments": "principal_ppg",
    "Debt Service to Exports (%)": "debt_service_exports"
}

selection = st.sidebar.selectbox(
    "Select indicator",
    list(indicators.keys())
)

column = indicators[selection]

# Summary statistics
values = filtered[column].dropna()

st.subheader(selection)

if not values.empty:

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Average",
        f"{values.mean():,.2f}"
    )

    col2.metric(
        "Median",
        f"{values.median():,.2f}"
    )

    col3.metric(
        "Standard Deviation",
        f"{values.std():,.2f}"
    )

else:

    st.warning(
        "No observations available for this selection."
    )

# Trend chart
fig = px.line(
    filtered,
    x="year",
    y=column,
    title=f"{selection} Over Time",
    markers=True
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# Distribution chart
hist = px.histogram(
    filtered,
    x=column,
    nbins=15,
    title="Distribution of Annual Observations"
)

st.plotly_chart(
    hist,
    use_container_width=True
)

# Data table
st.subheader("Underlying Data")

st.dataframe(filtered)

# Download button
st.download_button(
    label="Download Filtered Data",
    data=filtered.to_csv(index=False),
    file_name="kenya_external_debt.csv",
    mime="text/csv"
)
