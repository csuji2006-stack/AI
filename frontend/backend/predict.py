import joblib

# Load trained model
model = joblib.load("model.pkl")

# Load vectorizer
vectorizer = joblib.load("vectorizer.pkl")


def predict_email(subject, message):
    """
    Predict whether an email is Spam or Safe.
    """

    text = subject + " " + message

    text_vector = vectorizer.transform([text])

    prediction = model.predict(text_vector)[0]

    probability = model.predict_proba(text_vector)[0]

    confidence = round(max(probability) * 100, 2)

    if prediction == 1:
        return {
            "prediction": "Spam",
            "confidence": confidence
        }
    else:
        return {
            "prediction": "Safe",
            "confidence": confidence
        }


# Test
if __name__ == "__main__":

    subject = "Win a Lottery"

    message = "Congratulations! Claim your free iPhone now."

    result = predict_email(subject, message)

    print(result)