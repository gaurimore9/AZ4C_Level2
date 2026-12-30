
from reviews import load_reviews, classify
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# Load labelled reviews
reviews = load_reviews()
labelled = [
    r for r in reviews
    if r["theme"] and r["sentiment"]
]

# Split the dataset
train, test = train_test_split(
    labelled,
    test_size=0.20,
    random_state=42,
    stratify=[r["theme"] for r in labelled]
)

X_train = [r["text"] for r in train]
X_test = [r["text"] for r in test]

# Actual labels
actual_themes = [r["theme"] for r in test]
actual_sentiments = [r["sentiment"] for r in test]

# Rule-based predictions
rule_predictions = classify(X_test)

# Machine learning models
theme_model = Pipeline([
    ("tfidf", TfidfVectorizer(ngram_range=(1, 2))),
    ("model", LogisticRegression(max_iter=1000, class_weight="balanced"))
])

sentiment_model = Pipeline([
    ("tfidf", TfidfVectorizer(ngram_range=(1, 2))),
    ("model", LogisticRegression(max_iter=1000, class_weight="balanced"))
])

# Train models
theme_model.fit(X_train, [r["theme"] for r in train])
sentiment_model.fit(X_train, [r["sentiment"] for r in train])

# Predict
ml_themes = theme_model.predict(X_test)
ml_sentiments = sentiment_model.predict(X_test)

# Compare results
print("\nMODEL COMPARISON")
print("-" * 45)

print("Approach             Theme       Sentiment")

print(
    "Rule-based           ",
    round(accuracy_score(actual_themes,
          [p["theme"] for p in rule_predictions]) * 100, 2),
    "%",
    "   ",
    round(accuracy_score(actual_sentiments,
          [p["sentiment"] for p in rule_predictions]) * 100, 2),
    "%"
)

print(
    "Logistic Regression ",
    round(accuracy_score(actual_themes, ml_themes) * 100, 2),
    "%",
    "   ",
    round(accuracy_score(actual_sentiments, ml_sentiments) * 100, 2),
    "%"
)
