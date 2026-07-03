import os

# ==========================================================
# Base Project Directory
# ==========================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ==========================================================
# Project Folders
# ==========================================================

MODELS_DIR = os.path.join(BASE_DIR, "models")
DATASETS_DIR = os.path.join(BASE_DIR, "datasets")
RESULTS_DIR = os.path.join(BASE_DIR, "results")
ARCHIVE_DIR = os.path.join(BASE_DIR, "archive")
CREDENTIALS_DIR = os.path.join(BASE_DIR, "credentials")

# ==========================================================
# Dataset Files
# ==========================================================

DATASET_PATHS = {
    "ar": os.path.join(DATASETS_DIR, "readme_ar.xlsx"),
    "en": os.path.join(DATASETS_DIR, "readme_en.xlsx"),
    "ru": os.path.join(DATASETS_DIR, "readme_ru.xlsx"),
}

# ==========================================================
# Machine Learning Models
# ==========================================================

SVM_MODEL = os.path.join(MODELS_DIR, "svm_model.joblib")

RF_MODEL = os.path.join(MODELS_DIR, "rf_model.joblib")

VECTORIZER_MODEL = os.path.join(
    MODELS_DIR,
    "vectorizer.joblib"
)

LABEL_ENCODER = os.path.join(
    MODELS_DIR,
    "le.joblib"
)

DISTILBERT_MODEL = os.path.join(
    MODELS_DIR,
    "distilbert_model"
)

DISTILBERT_TOKENIZER = os.path.join(
    MODELS_DIR,
    "distilberttokenizer_model"
)

# ==========================================================
# Supported Languages
# ==========================================================

SUPPORTED_LANGUAGES = [
    "ar",
    "en",
    "ru"
]

# ==========================================================
# Main Categories
# ==========================================================

CATEGORIES = [
    "Legal",
    "Policies"
]

# ==========================================================
# Default Sub Categories
# ==========================================================

DEFAULT_SUBCATEGORIES = [
    "Constitutions",
    "UN Parliament",
    "Contracts",
    "Olympic Rules",
    "Code of Conduct",
    "Judicial Rulings"
]

# ==========================================================
# Create Required Folders Automatically
# ==========================================================

os.makedirs(RESULTS_DIR, exist_ok=True)
os.makedirs(ARCHIVE_DIR, exist_ok=True)
os.makedirs(MODELS_DIR, exist_ok=True)
os.makedirs(DATASETS_DIR, exist_ok=True)
os.makedirs(CREDENTIALS_DIR, exist_ok=True)