import os

import joblib
from django.conf import settings


# ==========================================================
# PROJECT BASE DIRECTORY
# ==========================================================

BASE_DIR = settings.BASE_DIR


# ==========================================================
# MODEL FILE PATHS
# ==========================================================

MODEL_PATH = os.path.join(
    BASE_DIR,
    "electricity_model.pkl"
)

FEATURES_PATH = os.path.join(
    BASE_DIR,
    "features.pkl"
)

EVALUATION_PATH = os.path.join(
    BASE_DIR,
    "evaluation_data.pkl"
)


# ==========================================================
# CHECK REQUIRED FILES
# ==========================================================

required_files = {
    "Model": MODEL_PATH,
    "Features": FEATURES_PATH,
    "Evaluation data": EVALUATION_PATH,
}


for file_name, file_path in required_files.items():

    if not os.path.exists(file_path):

        raise FileNotFoundError(
            f"{file_name} file not found: {file_path}"
        )


# ==========================================================
# LOAD TRAINED XGBOOST MODEL
# ==========================================================

model = joblib.load(
    MODEL_PATH
)


# ==========================================================
# LOAD FEATURE CONFIGURATION
# ==========================================================

features = joblib.load(
    FEATURES_PATH
)


# ==========================================================
# LOAD EVALUATION DATA
# ==========================================================

evaluation_data = joblib.load(
    EVALUATION_PATH
)