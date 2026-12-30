
from collections import Counter
from reviews import load_reviews, classify

reviews = load_reviews()

# Keep only reviews that already have labels.
labelled = [
    review for review in reviews
    if review["theme"] and review["sentiment"]
]

predictions = classify([review["text"] for review in labelled])

theme_errors = Counter()
sentiment_errors = Counter()
wrong_examples = []

for actual, predicted in zip(labelled, predictions):

    if actual["theme"] != predicted["theme"]:
        theme_errors[
            (actual["theme"], predicted["theme"])
        ] += 1

        if len(wrong_examples) < 15:
            wrong_examples.append(
                (actual["text"], actual["theme"], predicted["theme"])
            )

    if actual["sentiment"] != predicted["sentiment"]:
        sentiment_errors[
            (actual["sentiment"], predicted["sentiment"])
        ] += 1


print("\nTHEME MISTAKES")
for pair, count in theme_errors.most_common():
    print(pair, ":", count)

print("\nSENTIMENT MISTAKES")
for pair, count in sentiment_errors.most_common():
    print(pair, ":", count)

print("\n15 WRONG THEME EXAMPLES")
for text, actual, predicted in wrong_examples:
    print("\nReview:", text)
    print("Actual:", actual)
    print("Predicted:", predicted)

# ACCURACY CALCULATION

total = len(labelled)

theme_correct = sum(
    a["theme"] == p["theme"]
    for a, p in zip(labelled, predictions)
)

sentiment_correct = sum(
    a["sentiment"] == p["sentiment"]
    for a, p in zip(labelled, predictions)
)

both_correct = sum(
    a["theme"] == p["theme"] and a["sentiment"] == p["sentiment"]
    for a, p in zip(labelled, predictions)
)

print("\nACCURACY RESULTS")
print("Total labelled reviews:", total)
print("Theme Accuracy:", round(theme_correct / total * 100, 2), "%")
print("Sentiment Accuracy:", round(sentiment_correct / total * 100, 2), "%")
print("Overall Accuracy:", round(both_correct / total * 100, 2), "%")

