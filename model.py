# model.py

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

data = pd.read_csv("spam.csv")

data['label'] = data['label'].map({'ham': 0, 'spam': 1})

texts = data['message']
labels = data['label']

vectorizer = TfidfVectorizer(stop_words='english')
X = vectorizer.fit_transform(texts)

# Train model
model = MultinomialNB()
model.fit(X, labels)

print("Model trained successfully!")

# Prediction function (USED IN FLASK)
def predict_text(message):
    msg = message.lower()
    vec = vectorizer.transform([msg])
    result = model.predict(vec)[0]

    if result == 1:
        return "Spam"
    else:
        return "Not Spam"


# 🔹 Optional Testing (you can remove later)
if __name__ == "__main__":
    print(predict_text("Win money now!!!"))
    print(predict_text("Meeting at 5 PM"))
    print(predict_text("Breaking news: economy update"))