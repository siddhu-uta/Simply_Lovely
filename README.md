# F1 Championship Predictor 🏎️

A machine learning system that predicts F1 championship outcomes using historical data, current standings, and track-specific performance metrics.

## Features
- Historical F1 data collection via FastF1 API
- Advanced feature engineering with rolling statistics
- Multiple ML models (Random Forest, XGBoost, Gradient Boosting)
- Real-time championship predictions
- Interactive Streamlit dashboard
- Monte Carlo simulations for season outcomes

## Setup
```bash
# Create virtual environment
python -m venv f1_predictor
source f1_predictor/bin/activate  # On Windows: f1_predictor\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Usage
```bash
# Collect historical data
python src/data_collection.py

# Train models
python src/train_model.py

# Run dashboard
streamlit run app.py
```

## Project Structure
```
F1/
├── src/
│   ├── data_collection.py
│   ├── feature_engineering.py
│   ├── train_model.py
│   └── predict.py
├── data/
│   └── cache/
├── models/
├── app.py
└── requirements.txt
```

## Tech Stack
- **Python 3.8+**
- **FastF1** - Official F1 data API
- **pandas** - Data manipulation
- **scikit-learn** - Machine learning
- **XGBoost** - Gradient boosting
- **Streamlit** - Web interface
