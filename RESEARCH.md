# Research Note: TiffinRocket Customer Review Classification

## 1. What I Compared

I compared two approaches for classifying customer reviews into themes and sentiments:

1. Rule-based classification using keywords and predefined conditions.
2. Machine Learning using TF-IDF and Logistic Regression.

The dataset contained 1,496 reviews, including 600 labelled reviews and 896 unlabelled reviews.

I used an 80:20 split of the 600 labelled reviews:
- Development/Training set: 480 reviews
- Held-out test set: 120 reviews

Both approaches were evaluated on the same 120 test reviews. Logistic Regression was trained using the 480 development reviews, while the rule-based classifier used predefined rules.

### Model Comparison Results

| Approach | Theme Accuracy | Sentiment Accuracy | Cost |
|---|---:|---:|---|
| Keywords and Rules | 88.33% | 81.67% | Low |
| TF-IDF + Logistic Regression | 87.50% | 85.83% | Low |
| AI Model | Not implemented | Not implemented | Not measured |

The results show that rule-based classification performed slightly better for theme prediction, while Logistic Regression performed better for sentiment prediction.

## 2. Labels and Dataset

I used the 600 labelled reviews provided in the dataset. The remaining 896 unlabelled reviews were available for classification and weekly complaint reporting.

The reviews contained different writing styles, spelling mistakes, Hinglish expressions, sarcasm and multiple complaints in a single sentence.

I used the labelled reviews to understand common patterns and develop classification rules. I did not manually modify the original labels.

## 3. What I Chose and Why

I selected rule-based classification as the main implementation because it is simple, fast and does not require model training or external API services.

It achieved 88.33% theme accuracy and 81.67% sentiment accuracy on the held-out test set. Although Logistic Regression achieved better sentiment accuracy, the rule-based approach is easier to understand, maintain and modify.

For approximately 2,000 reviews per week, the rule-based approach provides a practical and cost-effective solution. Logistic Regression can be considered as an alternative or future improvement.

## 4. Where It Goes Wrong

Some limitations observed during development were:

1. **Multiple complaints:** A review mentioning both a rude rider and late delivery may be classified using only the first matching keyword.

2. **Sarcasm:** A sentence such as "Amazing speed, my food took 70 minutes" may be interpreted as positive even though the customer is complaining.

3. **Context and spelling variations:** Hinglish expressions, spelling mistakes and words with different meanings can cause incorrect predictions.

These limitations show that keyword-based classification cannot always understand the complete context of a customer review.

## 5. Results and Conclusion

The evaluation produced the following results on 120 held-out reviews:

- Rule-based theme accuracy: 88.33%
- Rule-based sentiment accuracy: 81.67%
- Logistic Regression theme accuracy: 87.50%
- Logistic Regression sentiment accuracy: 85.83%

Overall, both approaches performed well on the test set. Rule-based classification was slightly better at identifying complaint themes, while Logistic Regression was better at identifying sentiments.

The evaluation provides a useful comparison, although further testing on a completely untouched dataset would provide stronger evidence of generalisation.

## 6. Future Improvements

With more time, I would:

- Improve sarcasm and Hinglish detection.
- Handle multiple complaints in a single review.
- Experiment with more machine learning algorithms.
- Collect additional labelled reviews.
- Evaluate the system on a completely new dataset.
- Improve sentiment classification, especially for positive and neutral reviews.

