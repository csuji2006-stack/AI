import os
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASET_PATH = os.path.join(BASE_DIR, "dataset", "spam.csv")
MODEL_PATH = os.path.join(BASE_DIR, "model.pkl")
VECTORIZER_PATH = os.path.join(BASE_DIR, "vectorizer.pkl")

# Load dataset
# Dataset should contain:
# label,text
# ham,Hello how are you?
# spam,You won a free prize!

if not os.path.exists(DATASET_PATH):
    raise FileNotFoundError(f"Dataset not found at {DATASET_PATH}")

df = pd.read_csv(DATASET_PATH)

# Keep only required columns
df = df[["label", "text"]]

# Convert labels to numbers
df["label"] = df["label"].map({
    "ham": 0,
    "spam": 1
})

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    df["text"],
    df["label"],
    test_size=0.2,
    random_state=42
)

# Convert text into TF-IDF vectors
vectorizer = TfidfVectorizer(
    stop_words="english",
    max_features=5000
)

X_train_vector = vectorizer.fit_transform(X_train)
X_test_vector = vectorizer.transform(X_test)

# Train model
model = MultinomialNB()
model.fit(X_train_vector, y_train)

# Test accuracy
prediction = model.predict(X_test_vector)
accuracy = accuracy_score(y_test, prediction)

print("=" * 40)
print("AI EMAIL SPAM DETECTION MODEL")
print("=" * 40)
print(f"Accuracy : {accuracy * 100:.2f}%")
print("Training Completed Successfully.")
print("Saving Model...")

# Save files
joblib.dump(model, MODEL_PATH)
joblib.dump(vectorizer, VECTORIZER_PATH)

print("model.pkl created.")
print("vectorizer.pkl created.")
print("=" * 40)