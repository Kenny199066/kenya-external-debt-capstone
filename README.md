
# Kenya External Debt Capstone Project

## Project Title
Statistical Distribution and Analysis of Kenya's External Debt (1970–2025)

## Background
This project examines the historical evolution, statistical
distribution, creditor composition and repayment obligations
of Kenya's external debt.

## Data Source
World Bank International Debt Statistics.

## Research Objectives
1. Examine external debt trends.
2. Analyse the statistical distribution of external debt.
3. Examine creditor composition.
4. Analyse interest and principal repayments.
5. Examine relationships between selected debt indicators.
6. Develop an interactive dashboard.

## Technologies
- Python
- Pandas
- NumPy
- SciPy
- Matplotlib
- Seaborn
- Plotly
- Streamlit

## Project Structure
- data/raw: Original downloaded data
- data/processed: Cleaned data and statistical tables
- figures: Generated charts
- reports: Research outputs
- collect_data.py: Data collection
- analyze_data.py: Data preparation and analysis
- app.py: Interactive dashboard

## How to Run

Install dependencies:

pip install -r requirements.txt

Download data:

python collect_data.py

Run analysis:

python analyze_data.py

Launch dashboard:

python -m streamlit run app.py

## Methodological Limitations
- Missing observations may occur.
- Debt stock and flow indicators have different meanings.
- Correlation does not establish causation.
- Nominal debt values are not adjusted for inflation.

## Author
[MURIGI KEN]
