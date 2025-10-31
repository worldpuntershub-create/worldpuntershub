# ai_engine/value_model.py
# Simple ML model scaffold - replace with a trained model for production.
import pickle, os
MODEL_PATH = 'models/value_model.pkl'

def load_model():
    if os.path.exists(MODEL_PATH):
        with open(MODEL_PATH,'rb') as f:
            return pickle.load(f)
    return None

def predict_probability(features, model=None):
    # features: dict or array-like. This placeholder returns a random probability.
    import random
    return round(random.uniform(0.2, 0.8), 3)
