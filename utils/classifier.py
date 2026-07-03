"""
classifier.py
---------------------------------------
Responsible for loading AI models,
document classification and keyword extraction.
"""

import joblib
import numpy as np
import torch

from sklearn.feature_extraction.text import TfidfVectorizer
from transformers import AutoModelForSequenceClassification
from transformers import AutoTokenizer

from config import (
    SVM_MODEL,
    RF_MODEL,
    VECTORIZER_MODEL,
    LABEL_ENCODER,
    DISTILBERT_MODEL,
    DISTILBERT_TOKENIZER
)

# -------------------------------------------------------
# Load ML Models (loaded once)
# -------------------------------------------------------

print("Loading AI models...")

svm = joblib.load(SVM_MODEL)

rf = joblib.load(RF_MODEL)

vectorizer = joblib.load(VECTORIZER_MODEL)

label_encoder = joblib.load(LABEL_ENCODER)

distilbert_model = AutoModelForSequenceClassification.from_pretrained(
    DISTILBERT_MODEL
)

distilbert_tokenizer = AutoTokenizer.from_pretrained(
    DISTILBERT_TOKENIZER
)

inverse_label_mapping = {
    i: label
    for i, label in enumerate(label_encoder.classes_)
}

print("AI models loaded successfully.")

# -------------------------------------------------------
# Document Classification
# -------------------------------------------------------

def classify_text(text, confidence_threshold=0.60):

    inputs = distilbert_tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        padding=True,
        max_length=512
    )

    with torch.no_grad():
        outputs = distilbert_model(**inputs)

    logits = outputs.logits

    bert_probs = torch.softmax(
        logits,
        dim=1
    ).numpy()[0]

    bert_conf = np.max(bert_probs)

    bert_label = inverse_label_mapping[
        np.argmax(bert_probs)
    ]

    tfidf = vectorizer.transform([text])

    svm_probs = svm.predict_proba(tfidf)[0]

    svm_conf = np.max(svm_probs)

    svm_label = inverse_label_mapping[
        np.argmax(svm_probs)
    ]

    rf_probs = rf.predict_proba(tfidf)[0]

    rf_conf = np.max(rf_probs)

    rf_label = inverse_label_mapping[
        np.argmax(rf_probs)
    ]

    confidences = [
        bert_conf,
        svm_conf,
        rf_conf
    ]

    labels = [
        bert_label,
        svm_label,
        rf_label
    ]

    index = np.argmax(confidences)

    return labels[index], confidences[index]

# -------------------------------------------------------
# Keyword Extraction
# -------------------------------------------------------

def extract_keywords(text, top_k=5):

    try:

        tfidf = TfidfVectorizer(
            stop_words="english",
            max_features=top_k
        )

        tfidf.fit_transform([text])

        return list(
            tfidf.get_feature_names_out()
        )

    except Exception:

        return ["no_keywords"]

# -------------------------------------------------------
# Predict Full Information
# -------------------------------------------------------

def predict(text):

    category, confidence = classify_text(text)

    keywords = extract_keywords(text)

    return {
        "category": category,
        "confidence": confidence,
        "keywords": keywords
    }