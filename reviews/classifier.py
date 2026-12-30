
"""Theme and sentiment classification for TiffinRocket reviews."""

from __future__ import annotations

import csv
import re
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

THEMES = (
    "late_delivery",
    "cold_food",
    "wrong_item",
    "rude_staff",
    "price",
    "app_issue",
    "other",
)

SENTIMENTS = ("positive", "negative", "neutral")

DATA = Path(__file__).resolve().parents[1] / "data" / "reviews.csv"


def load_reviews(path: str | Path = DATA) -> list[dict]:
    """Load every row from reviews.csv."""
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# Keywords and phrases for identifying the complaint theme.

THEME_WORDS = {
    "late_delivery": [
        "late", "delayed", "delay", "minutes late", "mins",
        "waited", "forever", "slow delivery",
        "abhi tak nahi aaya", "time laga",
        "roaming around", "delivery time",
        "said 30 min", "came after", "still waiting",
        "got it at", "reached after", "delivery took",
        "estimated", "time keeps increasing",
        "too long for", "late again","waiting", "min for food", "min for",
        "love waiting", "minutes for food"
    ],

    "cold_food": [
        "cold", "ice cold", "thanda", "lukewarm",
        "not warm", "microwave", "freezing",
        "chilled", "soggy", "stone cold",
        "food reached cold", "food was cold",
    ],

    "wrong_item": [
        "wrong order", "wrong item", "wrong biryani",
        "wrong paneer", "wrong pizza", "wrong food",
        "missing", "half my order",
        "instead of", "someone else's order",
        "galat order", "not in bag",
        "never ordered", "no cheese",
        "got only", "ordered 2", "got masala",
        "got veg instead", "mera", "kahan hai",
        "different drink", "raita was missing","small mixup", "asked for no onion",
        "full of onion", "ordered paneer tikka"
    ],

    "rude_staff": [
        "rude", "shouted", "shouied", "argued",
        "hung up", "bad language", "badtameezi",
        "yelled", "threw the bag", "bad attitude",
        "autitude", "kharab", "not friendly",
        "impatient", "support was not very friendly",
        "staff ka attitude", "rider shouted",
        "rider was rude",
    ],

    "price": [
        "expensive", "costly", "mehenga",
        "overpriced", "too much", "hidden charges",
        "delivery charge", "packing charge",
        "surge fee", "fees", "price",
        "not worth the money", "great value",
        "so cheap", "paying rs", "too costly","paid rs", "portion was tiny",
        "taxes and fees", "bill"
    ],

    "app_issue": [
        "app crashed", "app crash", "app keeps",
        "app is so slow", "app is slow",
        "app hang", "app froze", "app shows error",
        "app was a bit slow", "app not working",
        "payment", "coupon", "promo code", "otp",
        "checkout", "refund", "logging me out",
        "track my order", "map is stuck",
        "cannot add address", "nothing loads","app crashes", "app crash",
        "restart the app", "otp never came",
        "app khul hi nahi raha",
        "app crashes every time i pay",
        "app crashed once"
    ],
}



# Phrases that indicate sarcasm or a negative experience.
SARCASM_WORDS = [
    "great, only", "wow super fast", "thanks for delivering",
    "love waiting", "loved my cold", "free fridge service",
    "great job", "love the mystery box", "very polite support",
    "great manners", "wow so cheap", "love paying",
    "great app, only crashed", "nice update, now nothing loads",
]

# Mild complaints that should usually be neutral.
NEUTRAL_WORDS = [
    "a little late but ok", "not a big deal", "bit delayed",
    "slightly cold", "slightly cold, reheated", "warm-ish",
    "a bit cold today", "one item missing but they refunded",
    "got a different drink, no issue", "small mixup",
    "not a big thing", "bit pricey", "a little costly but fine",
    "fees are slightly high", "rider was a bit impatient but ok",
    "not very friendly", "app was a bit slow",
    "had to restart the app once", "it was ok", "ok ok",
    "nothing special", "not bad", "could be better",
    "not great, not terrible", "alright",
]

POSITIVE_WORDS = [
    "amazing", "perfect", "loved", "love it", "yummy",
    "tasty", "fresh", "thank you", "recommended",
    "good value", "great deal", "cheap and filling",
    "worth it", "superb", "badhiya", "maza aa gaya",
    "happy", "will order again", "10/10",
]



def classify(texts: list[str]) -> list[dict]:
    """Classify the main theme and sentiment of each review."""

    results = []

    negative_words = [
        "bad", "worst", "pathetic", "disappointed",
        "bekaar", "undercooked", "stale", "hair",
        "too much oil", "leaked", "never ordering again",
        "uninstalling", "kya bakwas", "bad language",
        "shouted at me", "argued", "refused to come",
        "not worth the money", "way too expensive",
        "hidden charges", "overpriced",
        "payment deducted", "app crashed",
        "otp never came", "wrong order",
        "half my order missing",
    ]

    for text in texts:
        review = text.lower().strip()

        matches = []

        for theme, keywords in THEME_WORDS.items():
            positions = []

            for keyword in keywords:
                match = re.search(
                    rf"(?<!\w){re.escape(keyword)}(?!\w)",
                    review
                )

                if match:
                    positions.append(match.start())

            if positions:
                matches.append((min(positions), theme))

        if matches:
            theme = min(matches)[1]
        else:
            theme = "other"

        if any(word in review for word in SARCASM_WORDS):
            sentiment = "negative"

        elif any(word in review for word in negative_words):
            sentiment = "negative"

        elif any(word in review for word in NEUTRAL_WORDS):
            sentiment = "neutral"

        elif theme != "other":
            sentiment = "negative"

        elif any(word in review for word in POSITIVE_WORDS):
            sentiment = "positive"

        else:
            sentiment = "neutral"

        results.append({
            "theme": theme,
            "sentiment": sentiment,
        })

    return results




def weekly_report(reviews: list[dict], week_start: str) -> list[dict]:
    """Return the top three negative complaint themes for one week."""

    start = date.fromisoformat(week_start)
    end = start + timedelta(days=6)

    counts = Counter()
    examples = {}
    earliest_dates = {}

    for index, review in enumerate(reviews):
        review_date = date.fromisoformat(review["date"])

        # Ignore reviews outside the selected week.
        if not start <= review_date <= end:
            continue

        # Use existing labels if both are available.
        if review.get("theme") and review.get("sentiment"):
            result = {
                "theme": review["theme"],
                "sentiment": review["sentiment"],
            }
        else:
            result = classify([review["text"]])[0]

        theme = result["theme"]
        sentiment = result["sentiment"]

        # Count only negative complaints, excluding other.
        if sentiment == "negative" and theme != "other":
            counts[theme] += 1

            current_order = (review_date, index)

            if theme not in earliest_dates or current_order < earliest_dates[theme]:
                earliest_dates[theme] = current_order
                examples[theme] = review["text"]

    # Highest count first; alphabetical order breaks ties.
    top_themes = sorted(
        counts,
        key=lambda theme: (-counts[theme], theme)
    )[:3]

    return [
        {
            "theme": theme,
            "count": counts[theme],
            "example": examples[theme],
        }
        for theme in top_themes
    ]

