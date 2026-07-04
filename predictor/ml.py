import joblib
from pathlib import Path
from django.conf import settings

MODEL_PATH = Path(settings.BASE_DIR) / "predictor" / "ml_models" / "smart_irrigation_model.pkl"

model = joblib.load(MODEL_PATH)