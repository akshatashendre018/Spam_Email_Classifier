
import pandas as pd
import pickle
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split

# Load dataset
data = pd.read_csv("spam.csv", encoding="latin-1")

# Select messages and labels
messages = data["v2"]
labels = data["v1"]

# Convert text into numbers
cv = CountVectorizer()
X = cv.fit_transform(messages)

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, labels, test_size=0.2, random_state=42
)

# Create and train model
model = MultinomialNB()
model.fit(X_train, y_train)

# Check accuracy
print("Accuracy:", model.score(X_test, y_test) * 100)

# Save model
pickle.dump(model, open("model.pkl", "wb"))
pickle.dump(cv, open("vectorizer.pkl", "wb"))

print("Model trained successfully!")
