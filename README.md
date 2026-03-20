# Insurance Risk ML Pipeline

## Overview

This project simulates insurance customer data and builds a simple machine learning pipeline to identify high-risk cases.

It combines data generation, SQL-based storage, model training, prediction export, and basic business-oriented evaluation.

## Use Case

The project is inspired by common InsurTech use cases such as:

- identifying high-risk customers
- supporting fraud screening
- prioritizing claims review
- improving operational efficiency through automated risk scoring

## Technologies

- Python
- pandas
- numpy
- scikit-learn
- SQLite

## Pipeline Steps

1. Generate synthetic insurance data
2. Store structured data in SQLite
3. Train a machine learning classification model
4. Generate predictions
5. Export predictions to CSV
6. Print a simple business-oriented risk summary

## Project Structure

```text
insurance-risk-ml-pipeline/
├── data/
├── src/
│   ├── generate_data.py
│   ├── storage.py
│   ├── train_model.py
│   ├── export.py
│   └── evaluate.py
├── main.py
├── requirements.txt
└── README.md
