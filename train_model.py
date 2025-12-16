import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
import pickle

# Load dataset safely
df = pd.read_csv("spam.csv", encoding="latin-1")

# Keep only first 2 columns
df = df.iloc[:, :2]
df.columns = ["label", "text"]

# Remove empty rows
df = df.dropna()

X = df["text"]
y = df["label"]

vectorizer = TfidfVectorizer(stop_words="english")
X_vectors = vectorizer.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X_vectors, y, test_size=0.2, random_state=42
)

model = MultinomialNB()
model.fit(X_train, y_train)

# Save
pickle.dump(model, open("model.pkl", "wb"))
pickle.dump(vectorizer, open("vectorizer.pkl", "wb"))

print("Model training complete! model.pkl & vectorizer.pkl saved.")
