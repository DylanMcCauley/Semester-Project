# Analyzing U.S. Employment and Unemployment Trends

## Project Overview

The goal of this projects is to use publicly available data from the Bureau of Labor Statistics (BLS), to explore trends in the labor market in the United States from 2000 to 2025. There will be three indicators that I will work with; unemployment rate, labor force participation rate, and total employment level.

The primary objective of this project is to demonstrate the complete data processing workflow, including API data acquisition, JSON parsing, data cleaning, database querying, and data visualization.

## Guiding Question

How have unemployment, employment, and labor force participation changed in the United States between 2000 and 2025?

### Supporting Questions

- Which years experienced the highest and lowest unemployment rates?
- How has labor force participation changed over time?
- How much has total employment changed since 2000?
- What relationships exist between the three labor market indicators?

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
| LNS11300000 | Labor Force Participation Rate | Percent |
| LNS12000000 | Employment Level | Thousands of people |

All three data series are seasonally adjusted.

## Project Workflow

### 1. Data Acquisition

Python and the requests library are used to retrieve historical data from the BLS API. API requests are divided into three date ranges to accommodate API limitations. The original JSON responses are saved in the `data/raw/` directory.

### 2. Data Cleaning

The raw JSON files will be parsed and transformed into structured datasets. Regular expressions will be used to validate series identifiers and monthly period codes. Dates and numeric values will be converted into appropriate formats, and the data will be checked for missing or duplicate observations.

### 3. Data Storage

The cleaned data will be exported into CSV files and stored in the `data/processed/` directory. DuckDB will be used to query and analyze the structured datasets.

### 4. Data Analysis

SQL and Pandas will be used to explore the cleaned data. The analysis will include:

- Annual averages of labor market indicators.
- Maximum and minimum unemployment rates.
- Percentage changes in employment over time.
- Comparisons between labor market indicators.
- SQL JOIN and GROUP BY operations.



## Course Information

**Author:** Dylan McCauley

**Course:** DS-230: Data Centric Programming

**Institution:** Coe College

**Semester:** Fall 2026

**Project Option:** Option 3 – Exploring Economic Sector Trends
