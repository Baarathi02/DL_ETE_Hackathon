import pickle
import os
import streamlit as st
from tensorflow.keras.models import load_model

# __file__ = DL/app/components/model_loader.py
# dirname x1 → DL/app/components/
# dirname x2 → DL/app/
# dirname x3 → DL/   ← where data/ and outputs/ live
BASE    = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA    = os.path.join(BASE, 'data')
OUTPUTS = os.path.join(BASE, 'outputs')
MODELS  = os.path.join(OUTPUTS, 'models')

# ── Debug — uncomment if still failing ───────────────────────
# st.write("BASE:", BASE)
# st.write("DATA:", DATA)
# st.write("DATA exists:", os.path.exists(DATA))

@st.cache_resource
def load_preprocessed():
    path = os.path.join(DATA, 'lstm_preprocessed.pkl')
    with open(path, 'rb') as f:
        return pickle.load(f)

@st.cache_resource
def load_classify():
    path = os.path.join(DATA, 'classify_output.pkl')
    with open(path, 'rb') as f:
        return pickle.load(f)

@st.cache_resource
def load_map_figures():
    path = os.path.join(DATA, 'map_figures.pkl')
    with open(path, 'rb') as f:
        return pickle.load(f)

@st.cache_resource
def load_state_model(state: str):
    path = os.path.join(MODELS, f"lstm_{state.replace(' ', '_')}.keras")
    if not os.path.exists(path):
        return None
    return load_model(path)

def predict_live(state: str, pre: dict):
    model = load_state_model(state)
    if model is None:
        return None
    scaler   = pre['scalers'][state]
    X_input  = pre['splits'][state]['X_test'][-1:]
    y_scaled = model.predict(X_input, verbose=0)
    y_gwh    = scaler.inverse_transform(
                   y_scaled.reshape(-1, 1)).flatten()
    return {
        'month1': round(float(y_gwh[0]), 1),
        'month2': round(float(y_gwh[1]), 1),
        'month3': round(float(y_gwh[2]), 1),
    }