# Digital Marketing Campaign Conversion Prediction

A machine learning project to predict customer conversion in digital marketing campaigns. This capstone project leverages data science and machine learning techniques to help marketers identify high-potential customers and optimize campaign strategies.

## 📋 Table of Contents

- [Project Overview](#project-overview)
- [Problem Statement](#problem-statement)
- [Dataset](#dataset)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [Model Performance](#model-performance)
- [Technologies](#technologies)
- [Documentation](#documentation)

## 🎯 Project Overview

This project builds predictive models to classify whether customers will convert (make a purchase) based on digital marketing campaign data. The solution includes:
- **Data Analysis & Cleaning**: Comprehensive exploratory data analysis and preprocessing
- **Model Development**: Multiple machine learning models trained and evaluated
- **REST API**: Flask-based prediction API
- **Interactive UI**: Streamlit application for real-time predictions and visualization

## 🔍 Problem Statement

Digital marketing campaigns generate large volumes of customer interaction data. Identifying which customers are likely to convert is crucial for:
- Optimizing marketing budget allocation
- Targeting high-value customer segments
- Improving campaign ROI
- Personalization strategies

## 📊 Dataset

The project uses digital marketing campaign datasets containing:
- Customer demographics
- Campaign characteristics
- Engagement metrics
- Conversion outcomes

**Files**:
- `campaign_data_bi.csv` - Business intelligence formatted campaign data
- `digital_marketing_campaign_dataset.csv` - Raw campaign dataset

## 📁 Project Structure

```
.
├── App/
│   ├── API/
│   │   └── predict.py              # Flask API for predictions
│   └── UI/
│       └── app.py                  # Streamlit web application
├── Data/
│   ├── campaign_data_bi.csv         # Processed campaign data
│   └── digital_marketing_campaign_dataset.csv
├── Notebook/
│   ├── data_cleaning.ipynb          # Data preprocessing pipeline
│   └── notebook.ipynb               # Main analysis & modeling
├── Models/                          # Trained model artifacts
├── Utils/
│   └── evaluate.py                  # Model evaluation utilities
├── Docs/
│   └── project_documentation.md     # Detailed project documentation
└── README.md
```

## 🚀 Installation

### Prerequisites
- Python 3.8+
- pip or conda

### Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Digital-Marketing-Campaign-Conversion-Prediction
   ```

2. **Create virtual environment**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   source .venv/bin/activate  # macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## 💻 Usage

### Web Application (Streamlit UI)

Launch the interactive web interface:
```bash
streamlit run App/UI/app.py
```

The application provides:
- Real-time prediction interface
- Data visualization dashboards
- Campaign performance metrics
- Model insights and feature importance

### REST API

Start the prediction API:
```bash
python App/API/predict.py
```

Make predictions via HTTP requests:
```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"feature1": value1, "feature2": value2, ...}'
```

### Jupyter Notebooks

Explore the analysis and modeling process:
- `Notebook/data_cleaning.ipynb` - Data preprocessing and EDA
- `Notebook/notebook.ipynb` - Model development and evaluation

## 📈 Model Performance

Detailed model performance metrics and evaluation results are available in:
- [Project Documentation](Docs/project_documentation.md)
- Model evaluation outputs in Jupyter notebooks

## 🛠 Technologies

- **Python 3.8+**
- **Data Processing**: pandas, NumPy
- **Machine Learning**: scikit-learn
- **Visualization**: Matplotlib, Seaborn, Plotly
- **Web Framework**: Flask (API), Streamlit (UI)
- **Notebooks**: Jupyter
- **Model Serialization**: pickle/joblib

## 📚 Documentation

Comprehensive project documentation including:
- Methodology and approach
- Data dictionary
- Feature engineering details
- Model architecture and performance
- Recommendations and insights

See [Docs/project_documentation.md](Docs/project_documentation.md)

## 👨‍💻 Author

**Apurva** - BIA Capstone Project

## 📄 License

This project is part of the BIA Capstone program.
