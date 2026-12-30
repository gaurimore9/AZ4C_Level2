# Research Note: TiffinRocket Review Classification

## 1. What I Compared

I considered different approaches for classifying customer reviews into themes and sentiments.

| Approach | Theme Accuracy | Sentiment Accuracy | Cost per 1,000 Reviews | Notes |
|---|---:|---:|---|---|
| Keywords and Rules | 86.33% | 82.33% | Very Low | Fast, simple and does not require model training. |
| Trained ML Model | Not implemented | Not implemented | Not measured | Could learn patterns from labelled reviews but requires training and evaluation. |
| AI Model | Not implemented | Not implemented | Not measured | Can understand complex language but may involve API costs. |

The rule-based approach was evaluated using all 600 labelled reviews. A separate train-test split was not used.

## 2. Labels

I used the 600 labelled reviews provided in the dataset to understand common words, phrases and patterns associated with different themes and sentiments.

The remaining 896 unlabelled reviews were available for classification and weekly reporting.

I did not manually change the original labels. Some reviews contained ambiguous wording, spelling mistakes, Hinglish expressions and multiple complaints, which made classification challenging.

## 3. What I Chose and Why

I selected a rule-based classification approach using Python because it is simple, fast and cost-effective. It uses predefined keywords, regular expressions and sentiment-related conditions to identify the main complaint theme and sentiment.

For approximately 2,000 reviews per week, this approach can process reviews quickly without requiring expensive APIs or model training. Although it has limitations in understanding complex sentences, it provides a practical starting solution.

## 4. Where It Goes Wrong

Some examples where the classifier makes incorrect predictions are:

1. **"Rider was rude when I asked why he was late and momos reached after 45 minutes."**  
   The actual theme is late delivery, but the classifier predicts rude staff because it detects the word "rude" first.

2. **"Amazing speed, my dal makhani took 70 minutes. Amazing service."**  
   The actual theme is late delivery, but the classifier may miss it because the delivery-time expression is not included in its keyword list.

3. **"3rd time this month. Too much oil in the veg thali. Uninstalling."**  
   The classifier may incorrectly identify this as a price complaint because the phrase "too much" is included in the price keywords.

These examples show that keyword-based classification can struggle with sarcasm, multiple complaints and phrases that have different meanings depending on context.

## 5. One Number That Shows It Works

The current evaluation on 600 labelled reviews produced:

- Theme Accuracy: **86.33%**
- Sentiment Accuracy: **82.33%**
- Overall Accuracy: **74.17%**

The results show that the rule-based approach can identify many common customer complaints and their sentiments. Further improvements can be made by adding more contextual rules and handling multiple complaints more effectively.

