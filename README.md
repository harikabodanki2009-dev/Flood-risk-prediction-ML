# Flood-risk-prediction-ML
Machine learning model using Random Forest and hydrological lag features to predict river flood risk from Open-Meteo data.
# 🌊 River Flood Risk Prediction using Machine Learning

[![Open In Colab](https://google.com)](https://google.com)

A supervised machine learning pipeline built in Python to predict extreme river discharge events (95th percentile threshold: **1613.36 m³/s**) using historical weather and hydrological data from Open-Meteo.

## 📊 Key Results (`model_v3`)
- **Algorithm:** Regularized Random Forest Classifier (`class_weight="balanced"`)
- **Validation Strategy:** Strict chronological split (`shuffle=False`) to prevent time-series data leakage
- **Optimal Alert Threshold:** `0.69`
- **Flood F1-Score:** **0.87** (88% Precision | 86% Recall)
- **Overall Accuracy:** **99%**

## 🛠️ Feature Engineering
- **Rolling Cumulative Rainfall:** 3-day, 7-day, and 15-day precipitation sums to capture soil saturation.
- **Hydrological Lags:** 1-day (`discharge_yesterday`) and 2-day (`discharge_2days_ago`) river discharge lags.
- **River Momentum:** Daily rate of river rise (`discharge_change_1d`).
- **Seasonality:** Month extraction to capture wet/monsoon patterns.

## 📂 Repository Files
- `merge_data.py`: Cleans, aligns, and aggregates hourly Open-Meteo weather data with daily river discharge logs.
- `flood_prediction_ml_openmeteo.ipynb`: Google Colab notebook containing feature engineering, chronological model training, and threshold tuning.
- `final_flood_dataset(4).csv`: Processed daily dataset used for model training and evaluation.
