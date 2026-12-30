
from reviews import load_reviews, classify
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

# Load labelled reviews
reviews = load_reviews()
labelled = [
    r for r in reviews
    if r["theme"] and r["sentiment"]
]

# Split into development and unseen test sets
train, test = train_test_split(
    labelled,
    test_size=0.20,
    random_state=42,
    stratify=[r["theme"] for r in labelled]
)

# Predict only on unseen test reviews
predictions = classify([r["text"] for r in test])

actual_themes = [r["theme"] for r in test]
predicted_themes = [p["theme"] for p in predictions]

actual_sentiments = [r["sentiment"] for r in test]
predicted_sentiments = [p["sentiment"] for p in predictions]

print("Development reviews:", len(train))
print("Unseen test reviews:", len(test))

print("\nTHEME ACCURACY")
print(round(accuracy_score(actual_themes, predicted_themes) * 100, 2), "%")

print("\nSENTIMENT ACCURACY")
print(round(accuracy_score(actual_sentiments, predicted_sentiments) * 100, 2), "%")

print("\nTHEME CLASSIFICATION REPORT")
print(classification_report(actual_themes, predicted_themes, zero_division=0))

print("\nSENTIMENT CLASSIFICATION REPORT")
print(classification_report(actual_sentiments, predicted_sentiments, zero_division=0))
