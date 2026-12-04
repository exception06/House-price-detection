# House Price Prediction

## Project Overview

This project aims to predict house prices using machine learning techniques based on property characteristics such as area, number of bedrooms, bathrooms, stories, parking availability, furnishing status, and other amenities.

## Problem Statement

Accurately estimating house prices is essential for buyers, sellers, investors, and real estate agencies. The objective of this project is to develop a machine learning model that can predict house prices based on various housing features.

## Dataset

The dataset contains information about residential properties, including:

- Area
- Bedrooms
- Bathrooms
- Stories
- Parking
- Main Road Access
- Guest Room
- Basement
- Air Conditioning
- Preferred Area
- Furnishing Status

### Target Variable

- `price`

## Project Workflow

1. Data Collection
2. Exploratory Data Analysis (EDA)
3. Data Preprocessing
4. Feature Engineering
5. Model Training
6. Model Evaluation
7. Model Deployment using Streamlit

## Model Used

- Linear Regression

## Performance

| Metric | Score |
|----------|----------|
| R² Score | 0.6586 |
| MAE | 969,727.79 |
| RMSE | 1,313,681.21 |

## Key Insights

- House area is one of the strongest predictors of price.
- Number of stories and bathrooms significantly affect house prices.
- Air conditioning and preferred area positively impact property value.
- Furnishing status contributes less compared to structural features.

## Streamlit Application

Run the application using:

```bash
python -m streamlit run app.py
```

## Project Structure

```text
House-Price-Prediction/
│
├── app.py
├── data/
│   ├── raw/
│   └── processed/
│
├── models/
│   └── model.pkl
│
├── notebooks/
│   ├── 01_EDA.ipynb
│   └── 02_Model_Training.ipynb
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Future Improvements

- Random Forest Regression
- XGBoost Regression
- Hyperparameter Tuning
- Cloud Deployment
- Advanced Feature Engineering

## Conclusion

The Linear Regression model achieved an R² score of approximately 0.66, demonstrating a reasonable ability to explain variations in house prices. This project successfully showcases the end-to-end machine learning workflow from data preprocessing to deployment through a Streamlit application.