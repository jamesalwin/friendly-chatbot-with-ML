import pandas as pd
import random
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Load dataset
data = pd.read_csv("intents.csv")

# Vectorize the input patterns
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(data['pattern'])
y = data['intent']

# Train ML model
model = LogisticRegression()
model.fit(X, y)

# Define intent → response map
responses = {
    "greet": ["Hello!", "Hi there!", "Greetings!"],
    "bye": ["Goodbye!", "See you later!", "Take care!"],
    "thanks": ["You're welcome!", "No problem!", "Glad to help!"],
    "status": ["I'm just a bot, but I'm doing fine!", "All systems go!"],
    "default": ["Sorry, I didn’t understand that."]
}

def get_bot_response(user_input):
    X_input = vectorizer.transform([user_input])
    intent = model.predict(X_input)[0]
    return random.choice(responses.get(intent, responses["default"]))
