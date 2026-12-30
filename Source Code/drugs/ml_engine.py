"""
Drug Analyzer System - ML Engine

Implements three ML algorithms:
1. TF-IDF + Cosine Similarity  → Prescription recommendation ranking
2. Content-Based Filtering     → Drug substitute/alternative finder
3. Naive Bayes Classifier      → Symptom-to-drug-category prediction

Author: Drug Analyzer System
"""

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.naive_bayes import MultinomialNB
from sklearn.preprocessing import LabelEncoder
import re
import warnings
warnings.filterwarnings('ignore', category=UserWarning, module='sklearn')


# ─────────────────────────────────────────────
# 1. TF-IDF + Cosine Similarity
#    Used in: prescription_recommendations view
# ─────────────────────────────────────────────

def build_drug_corpus(drugs_queryset):
    """
    Build a text corpus from drug data for TF-IDF vectorization.
    Combines name, generic_name, indication, description, and category.
    """
    corpus = []
    drug_list = list(drugs_queryset)
    for drug in drug_list:
        text = " ".join(filter(None, [
            drug.name,
            drug.generic_name,
            drug.indication,
            drug.description,
            drug.category.name if drug.category else "",
            drug.side_effects or "",
        ])).lower()
        corpus.append(text)
    return drug_list, corpus


def tfidf_recommend(query, drugs_queryset, top_n=12):
    """
    Rank drugs against a user query using TF-IDF + Cosine Similarity.

    Args:
        query       : Patient's medical condition or prescription text
        drugs_queryset : Django QuerySet of Drug objects
        top_n       : Number of top recommendations to return

    Returns:
        List of dicts: [{'drug': <Drug>, 'score': float, 'match_type': str}, ...]
    """
    if not query or not drugs_queryset.exists():
        return []

    drug_list, corpus = build_drug_corpus(drugs_queryset)

    if not corpus:
        return []

    # Fit TF-IDF on drug corpus + query together
    vectorizer = TfidfVectorizer(
        stop_words='english',
        ngram_range=(1, 2),   # unigrams + bigrams for better context
        max_features=5000,
        sublinear_tf=True     # apply log normalization to term frequencies
    )

    all_texts = corpus + [query.lower()]
    tfidf_matrix = vectorizer.fit_transform(all_texts)

    # Query is the last vector; drug vectors are all before it
    drug_vectors = tfidf_matrix[:-1]
    query_vector = tfidf_matrix[-1]

    # Compute cosine similarity between query and every drug
    scores = cosine_similarity(query_vector, drug_vectors).flatten()

    # Pair each drug with its similarity score, filter zero-scores
    scored = [
        (drug_list[i], float(scores[i]))
        for i in range(len(drug_list))
        if scores[i] > 0
    ]

    # Sort by score descending
    scored.sort(key=lambda x: x[1], reverse=True)

    results = []
    for drug, score in scored[:top_n]:
        if score >= 0.3:
            match_type = "exact"
        elif score >= 0.1:
            match_type = "condition"
        else:
            match_type = "popular"

        results.append({
            'drug': drug,
            'score': round(score * 100, 1),   # percentage-style score
            'match_type': match_type,
            'reason': f"Relevance score: {round(score * 100, 1)}% — "
                      f"Recommended for: {drug.indication[:80]}..."
        })

    return results


# ─────────────────────────────────────────────
# 2. Content-Based Filtering
#    Used in: drug_analysis_system view
# ─────────────────────────────────────────────

def content_based_similar_drugs(target_drug, all_drugs_queryset, top_n=6):
    """
    Find the most similar drugs to a given drug using content-based filtering.
    Builds feature vectors from drug attributes and ranks by cosine similarity.

    Args:
        target_drug         : The reference Drug object
        all_drugs_queryset  : QuerySet of all active Drug objects
        top_n               : Number of similar drugs to return

    Returns:
        List of dicts: [{'drug': <Drug>, 'similarity': float, 'reason': str}, ...]
    """
    drug_list, corpus = build_drug_corpus(all_drugs_queryset)

    if len(corpus) < 2:
        return []

    vectorizer = TfidfVectorizer(
        stop_words='english',
        ngram_range=(1, 2),
        max_features=3000,
        sublinear_tf=True
    )
    tfidf_matrix = vectorizer.fit_transform(corpus)

    # Find the index of our target drug in the list
    target_idx = None
    for i, drug in enumerate(drug_list):
        if drug.id == target_drug.id:
            target_idx = i
            break

    if target_idx is None:
        return []

    target_vector = tfidf_matrix[target_idx]
    scores = cosine_similarity(target_vector, tfidf_matrix).flatten()

    # Exclude the drug itself
    scored = [
        (drug_list[i], float(scores[i]))
        for i in range(len(drug_list))
        if i != target_idx and scores[i] > 0
    ]
    scored.sort(key=lambda x: x[1], reverse=True)

    results = []
    for drug, sim in scored[:top_n]:
        results.append({
            'drug': drug,
            'similarity': round(sim * 100, 1),
            'reason': f"{round(sim * 100, 1)}% similar — Same therapeutic class: {drug.category.name}"
        })

    return results


# ─────────────────────────────────────────────
# 3. Naive Bayes Classifier
#    Used in: symptom → drug category prediction
# ─────────────────────────────────────────────

# Training data: (symptom keywords → drug category)
# In production this would come from the database;
# here we seed it with pharmaceutical domain knowledge.
SYMPTOM_TRAINING_DATA = [
    ("fever headache pain ache", "Pain Relievers"),
    ("pain inflammation arthritis joints", "Pain Relievers"),
    ("headache migraine paracetamol aspirin", "Pain Relievers"),
    ("infection bacteria antibiotic resistant", "Antibiotics"),
    ("bacterial infection pneumonia amoxicillin", "Antibiotics"),
    ("urinary tract infection uti ciprofloxacin", "Antibiotics"),
    ("blood pressure hypertension cardiac heart", "Cardiovascular"),
    ("heart disease cholesterol statin blood pressure", "Cardiovascular"),
    ("diabetes sugar insulin glucose metformin", "Antidiabetics"),
    ("type 2 diabetes blood sugar control", "Antidiabetics"),
    ("allergy rash itching antihistamine", "Antihistamines"),
    ("allergic reaction hives sneezing", "Antihistamines"),
    ("depression anxiety mental health ssri", "Antidepressants"),
    ("anxiety stress panic disorder", "Antidepressants"),
    ("stomach acid reflux heartburn antacid", "Antacids"),
    ("ulcer gastric proton pump inhibitor omeprazole", "Antacids"),
    ("vitamin deficiency supplement nutrition", "Vitamins & Supplements"),
    ("iron deficiency anemia calcium bone", "Vitamins & Supplements"),
    ("asthma breathing bronchial inhaler", "Respiratory"),
    ("cough cold respiratory tract bronchitis", "Respiratory"),
    ("thyroid hormonal imbalance endocrine", "Hormones"),
    ("skin infection fungal antifungal cream", "Antifungals"),
    ("malaria fever parasite antimalarial", "Antimalarials"),
    ("cancer tumor chemotherapy antineoplastic", "Anticancer"),
    ("seizure epilepsy anticonvulsant neurology", "Anticonvulsants"),
]


def train_naive_bayes():
    """Train a Naive Bayes classifier on symptom→category data."""
    texts = [item[0] for item in SYMPTOM_TRAINING_DATA]
    labels = [item[1] for item in SYMPTOM_TRAINING_DATA]

    vectorizer = TfidfVectorizer(stop_words='english', ngram_range=(1, 2))
    X = vectorizer.fit_transform(texts)

    encoder = LabelEncoder()
    y = encoder.fit_transform(labels)

    model = MultinomialNB(alpha=0.5)
    model.fit(X, y)

    return model, vectorizer, encoder


# Train once at module load time
_nb_model, _nb_vectorizer, _nb_encoder = train_naive_bayes()


def predict_drug_category(symptom_text):
    """
    Predict the most suitable drug category from patient symptoms.

    Args:
        symptom_text : Free-text description of symptoms

    Returns:
        List of dicts: [{'category': str, 'confidence': float}, ...]  (top 3)
    """
    if not symptom_text or not symptom_text.strip():
        return []

    X = _nb_vectorizer.transform([symptom_text.lower()])
    probabilities = _nb_model.predict_proba(X).flatten()

    # Get top 3 predictions
    top_indices = np.argsort(probabilities)[::-1][:3]

    results = []
    for idx in top_indices:
        confidence = float(probabilities[idx])
        if confidence > 0.05:   # only show meaningful predictions
            results.append({
                'category': _nb_encoder.inverse_transform([idx])[0],
                'confidence': round(confidence * 100, 1)
            })

    return results


# ─────────────────────────────────────────────
# Utility helpers
# ─────────────────────────────────────────────

def clean_text(text):
    """Remove special characters, lower-case and strip whitespace."""
    if not text:
        return ""
    text = re.sub(r'[^a-zA-Z0-9\s]', ' ', text)
    return text.lower().strip()


def combine_query(prescription):
    """
    Build a rich query string from a Prescription object
    by combining medical conditions and extracted medicines.
    """
    parts = []
    if prescription.medical_conditions:
        parts.append(prescription.medical_conditions)
    if prescription.extracted_medicines:
        parts.append(prescription.extracted_medicines)
    return " ".join(parts)
