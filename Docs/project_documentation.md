# Digital Marketing Campaign Conversion Prediction

## Project Overview
This project predicts whether a user will convert after interacting with a digital marketing campaign. It combines data cleaning, feature engineering, machine learning, and a user-facing app to demonstrate how campaign performance can be forecasted based on campaign and customer data.

## Goals
- Clean and prepare digital marketing campaign data
- Explore relationships between campaign features and conversions
- Train one or more predictive models for campaign conversion
- Provide an interface for predictions via a web app

## Repository Structure
- `App/`
  - `API/predict.py`: Prediction API for model inference
  - `UI/app.py`: Streamlit user interface for entering campaign details and getting predictions
- `Data/`
  - `campaign_data_bi.csv`: Dataset used for analysis and modeling
  - `digital_marketing_campaign_dataset.csv`: Additional dataset source for the project
- `Docs/`
  - `project_documentation.md`: This project documentation file
  - `Dashboard.pbix`: Power BI dashboard file
  - `Presentation.pptx`: Project presentation slides
- `Models/`
  - Model artifacts and saved models (if present)
- `Notebook/`
  - `01_data_cleaning.ipynb`: Primary notebook for cleaning and preparing data
  - `data_cleaning.ipynb`: Additional or alternate notebook for data work
- `Utils/`
  - `evaluate.py`: Evaluation utilities for model performance metrics

## Data Description
The datasets contain information related to digital marketing campaigns, including campaign characteristics and outcomes. Typical columns may include:
- campaign type and channel
- customer demographics
- engagement or click indicators
- conversion outcome

## Key Components
### Data Cleaning and Preparation
- Performed in `Notebook/notebook.ipynb`
- Includes handling missing values, encoding categorical variables, and preparing features for modeling

### Modeling
- Training and evaluation pipelines are expected to use cleaned campaign data
- `Models/` can store trained model files for reuse by the app
- `Utils/evaluate.py` supports measuring model metrics such as accuracy, precision, recall, or F1 score

### Application
- `App/UI/app.py` is a Streamlit app for interacting with the model
- `App/API/predict.py` exposes a prediction endpoint or service to generate campaign conversion predictions

## How to Run
1. Create and activate a Python environment.
2. Install required dependencies (e.g., Streamlit, pandas, scikit-learn).
3. Run the Streamlit app:
   ```bash
   streamlit run App/UI/app.py
   ```
4. Use the app interface to input campaign data and receive conversion predictions.

## Notes
- Update `Models/` with any saved predictive model files.
- Confirm the data columns and preprocessing steps in the notebook match the app input expectations.
- Extend the documentation with model details, evaluation results, and dataset schema as the project evolves.
