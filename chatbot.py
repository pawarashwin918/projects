import re
import random

# Define chatbot intents and patterns
intents = {
    "greeting": {
        "patterns": [
            r"\b(hi|hello|hey)\b",
            r"\bgood morning\b",
            r"\bgood evening\b"
        ],
        "responses": [
            "Hello! How can I help you?",
            "Hi there! Nice to meet you.",
            "Hey! What would you like to discuss?",
        ]
    },

    "identity": {
        "patterns": [
            r"\bwho are you\b",
            r"\byour name\b",
            r"\bwhat can you do\b"
        ],
        "responses": [
            "I am a simple Python chatbot.",
            "You can call Ultron!",
            "I can answer questions about education and general topics.",
        ]
    },

    "technology": {
        "patterns": [
            r"\btechnology\b",
            r"\binternet\b",
            r"\bcomputer\b",
            r"\bmobile\b",
            r"\bAI\b"
        ],
        "responses": [
            "Technology makes our life easier.",
            "The internet connects people around the world.",
            "Artificial Intelligence is changing the world.",
        ]
    },

    "science": {
        "patterns": [
            r"\bscience\b",
            r"\bphysics\b",
            r"\bchemistry\b",
            r"\bbiology\b",
            r"\bspace\b"
        ],
        "responses": [
            "Science helps us understand the world.",
            "Physics is the study of matter and energy.",
            "Biology is the study of living organisms.",
        ]
    },

    "sports": {
        "patterns": [
            r"\bsports\b",
            r"\bcricket\b",
            r"\bfootball\b",
            r"\bhockey\b",
            
        ],
        "responses": [
            "Sports keep our body healthy and active.",
            "Cricket is a popular sport in India.",
            "Football is played all around the world.",
        ]
    },

    "health": {
        "patterns": [
            r"\bhealth\b",
            r"\bexercise\b",
            r"\byoga\b",
            r"\bfitness\b",
            r"\bnutrition\b"
        ],
        "responses": [
            "Good health is important for a happy life.",
            "Regular exercise helps keep our body fit.",
            "Yoga helps improve flexibility and relaxation.",
        ]
    },
    
    "education": {
        "patterns": [
            r"\beducation\b",
            r"\bpython\b",
            r"\bprogramming\b",
            r"\bstudy\b",
            r"\bcourse\b"
        ],
        "responses": [
            "Python is a popular programming language.",
            "Programming helps you solve real-world problems.",
            "Learning consistently is the key to success.",
        ]
    },

    "general": {
        "patterns": [
            r"\bhow are you\b",
            r"\bhow is it going\b",
            r"\bthank you\b",
            r"\bthanks\b"
        ],
        "responses": [
            "I'm doing great! Thanks for asking.",
            "You're welcome!",
            "I'm happy to chat with you.",
        ]
    },

    "goodbye": {
        "patterns": [
            r"\bbye\b",
            r"\bgoodbye\b",
            r"\bexit\b",
            r"\bquit\b"
        ],
        "responses": [
            "Goodbye! Have a great day!",
            "See you soon!",
            "Thanks for chatting. Bye!",
        ]
    }
}


# Function to identify user intent
def recognize_intent(user_input):

    user_input = user_input.lower()

    for intent, data in intents.items():

        for pattern in data["patterns"]:

            if re.search(pattern, user_input):
                return intent

    return "fallback"


# Function to generate chatbot response
def chatbot_response(user_input):

    intent = recognize_intent(user_input)

    if intent == "fallback":
        return "Sorry, I didn't understand that. Can you rephrase?"

    return random.choice(intents[intent]["responses"])


# Main chatbot loop
print("Ultron: Hello, Human. Ultorn is online.")
print("Type 'bye' or 'exit' to stop the conversation.")

while True:

    user_input = input("You: ")

    response = chatbot_response(user_input)

    print("Ultron:", response)

    if recognize_intent(user_input) == "goodbye":
        break