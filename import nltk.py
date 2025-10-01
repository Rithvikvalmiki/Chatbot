import nltk
import random
import string

# Download required NLTK data (only the first time)
nltk.download('punkt')
nltk.download('wordnet')

from nltk.stem import WordNetLemmatizer

lemmatizer = WordNetLemmatizer()

# Predefined responses
responses = {
    "hello": ["Hi there!", "Hello!", "Hey! How can I help you?"],
    "how are you": ["I'm doing great, thank you!", "I'm fine, how about you?"],
    "bye": ["Goodbye!", "See you later!", "Bye! Take care."],
    "default": ["Sorry, I didn’t understand that.", "Can you rephrase it?", "I’m not sure I got that."]
}

def preprocess(user_input):
    user_input = user_input.lower()
    tokens = nltk.word_tokenize(user_input)
    tokens = [lemmatizer.lemmatize(word) for word in tokens if word not in string.punctuation]
    return tokens

def respond(user_input):
    tokens = preprocess(user_input)
    for word in tokens:
        if word in responses:
            return random.choice(responses[word])
    return random.choice(responses["default"])

# Run chatbot
print("Chatbot: Hello! Type 'bye' to exit.")
while True:
    user_input = input("You: ")
    if user_input.lower() == "bye":
        print("Chatbot:", random.choice(responses["bye"]))
        break
    print("Chatbot:", respond(user_input))
