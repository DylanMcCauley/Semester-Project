# Unite States Economic Trends: 2000-2025

## Project Overview

The goal of this project is to examine economic trends in the United States between 2000 and 2025 using data acquired from the BLS public API

The project will focus on three major economic indicators including the unemployment rate, Consumer Price Index (CPI), and total nonfarm employment. These indicators are used to examine the changes in economic conditions, relationships between inflation and the performance of the labor market, and periods of economic recession.

## Guiding Question

How have inflation, unemployment, and total nonfarm employment changed in the United States between 2000 and 2025, particularly during periods of economic recession and recovery?

## Data Source

All data is acquired through the Bureau of Labor Statistics Public Data API.

- **Source:** https://www.bls.gov/
- **API Documentation:** https://www.bls.gov/developers/
- **Data Format:** JSON
- **Frequency:** Monthly
- **Date Range:** January 2000 – December 2025

### Selected Data Series

| Series ID | Description | Units |
|---|---|---|
| LNS14000000 | Unemployment Rate | Percent |
| Consumer Price Index | CUSR0000SA0 | Index (1982–1984 = 100) |
| LNS12000000 | Employment Level | Thousands of people |

All three data series are seasonally adjusted.

## Repository Structure

    Semester-Project/
    ├── data/
    │   ├── raw/
    │   └── processed/
    ├── data_acquisition.py
    ├── data_cleaning.ipynb
    ├── analysis.ipynb
    ├── .gitignore
    └── README.md

### File Descriptions

- `data_acquisition.py`: Retrieves economic data from 
  the BLS API and saves the original JSON responses.

- `data_cleaning.ipynb`: Converts raw JSON data into a 
  structured dataset, applies regular expressions, 
  validates observations, and exports cleaned CSV data.

- `analysis.ipynb`: Performs SQL queries using DuckDB, 
  statistical analysis using Pandas, and data 
  visualization using Matplotlib.

- `data/raw/`: Contains the original API responses.

- `data/processed/`: Contains structured and cleaned 
  CSV files used for analysis.

## Project Workflow

### 1. Data Acquisition

Python and the Requests library are used to retrieve 
monthly economic observations from the BLS public API. 
The data is collected in multiple date ranges to 
accommodate API limitations and stored in JSON format.

### 2. Data Cleaning and Preparation

The raw JSON data is converted into a Pandas DataFrame 
and cleaned to prepare it for analysis.

The cleaning process includes:

- Selecting relevant variables.
- Validating economic series names.
- Using regular expressions to extract valid months.
- Converting observations into standardized dates.
- Converting economic values into numeric data types.
- Checking for missing and duplicate observations.
- Exporting the cleaned dataset into CSV format.

### 3. SQL Analysis

DuckDB is used to query and analyze the cleaned economic 
data. SQL operations are used to aggregate observations, 
calculate descriptive statistics, compare economic 
periods, and examine historical trends.

### 4. Pandas Analysis

Pandas is used to restructure the dataset and perform 
additional statistical analysis.

The analysis includes calculating year-over-year 
inflation, employment growth, descriptive statistics, 
and correlations between economic indicators.

### 5. Data Visualization

Matplotlib is used to visualize historical economic 
trends and relationships between economic indicators.

The visualizations help identify changes in economic 
conditions during recessions, recoveries, and periods 
of elevated inflation.

