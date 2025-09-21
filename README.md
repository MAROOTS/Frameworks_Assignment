# Frameworks_Assignment: CORD-19 Analysis

## Overview
This repo contains code for analyzing the CORD-19 metadata.csv dataset and a simple Streamlit app.

## Files
- `analysis.ipynb`: Data loading, cleaning, analysis, visualizations, and report.
- `app.py`: Streamlit application for interactive exploration.
- `metadata.csv`: Download and place here (not committed due to size).

## How to Run
1. Download `metadata.csv` from https://ai2-semanticscholar-cord-19.s3-us-west-2.amazonaws.com/2022-06-02/metadata.csv.
2. Install dependencies: `pip install pandas matplotlib seaborn streamlit wordcloud`.
3. Run analysis in Jupyter: `jupyter notebook analysis.ipynb`.
4. Run app: `streamlit run app.py`.

## Findings
- Peak publications in 2020-2021.
- Top journals: bioRxiv, medRxiv, etc.
- Common title words: covid, sars, cov, etc.

## Reflection
Challenges: Large dataset required memory management and handling missing data. Learned efficient pandas usage and Streamlit basics.
