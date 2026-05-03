from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

texts = [
    "Team wins match in final",
    "New AI technology launched",
    "Government passes new law",
    "Stock market crashes today"
]

labels = ["Sports", "Tech", "Politics", "Business"]

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(texts)

model = LogisticRegression()
model.fit(X, labels)

def predict_category(text):
    X_test = vectorizer.transform([text])
    return model.predict(X_test)[0]