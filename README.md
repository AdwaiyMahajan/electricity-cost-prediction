# Electricity Cost Prediction

An end-to-end ML project that predicts electricity costs based on building features.

## Tech Stack
- Python, Scikit-learn, Pandas
- FastAPI (REST API)
- Streamlit (UI)

## Model Performance
| Metric | Score |
|--------|-------|
| R²     | 0.961 |
| MAE    | 175.06 |
| RMSE   | 220.07 |

## How to Run

### 1. Install dependencies
pip install -r requirements.txt

### 2. Train the model
python -m src.train

### 3. Start the API
uvicorn main:app --reload

### 4. Launch the UI
streamlit run app.py