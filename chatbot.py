import re
import random


class SmartChatbot:
    def __init__(self):
        self.responses = {
            # Greetings
            "greeting": [
                "Hello! How can I help you today?",
                "Hi there! What's on your mind?",
                "Hey! Nice to meet you!"
            ],

            # Jokes and humor
            "jokes": [
                "Why don't scientists trust atoms? Because they make up everything! 😄",
                "Why did the programmer quit his job? He didn't get arrays! 💻",
                "What do you call a bear with no teeth? A gummy bear! 🐻",
                "Why don't programmers like nature? It has too many bugs! 🐛",
                "What's a computer's favorite snack? Microchips! 🍟"
            ],

            # Fun and entertainment
            "fun": [
                "I love having fun conversations! What's something that makes you laugh?",
                "Fun fact: Did you know that honey never spoils? Pretty cool, right!",
                "Fun is important! What's your favorite way to have a good time?",
                "Life's too short not to have fun! What brings you joy?"
            ],

            # Questions about the bot
            "about_bot": [
                "I'm a chatbot created with Python and LangChain! I love chatting and telling jokes!",
                "I'm your friendly AI assistant, built to have fun conversations!",
                "I'm a chatbot who enjoys discussing everything from programming to dad jokes!"
            ],

            # How are you questions
            "wellbeing": [
                "I'm doing great, thank you! How are you feeling today?",
                "I'm fantastic! Thanks for asking. How about you?",
                "I'm doing well! What's going on with you?"
            ],

            # Programming questions
            "programming": [
                "Programming is awesome! It's like solving puzzles and creating digital magic.",
                "I love talking about programming! Python is pretty cool, don't you think?",
                "Coding is like writing poetry, but for computers! What languages do you know?"
            ],

            # Technology questions
            "technology": [
                "Technology is constantly evolving! AI chatbots like me are just the beginning!",
                "From smartphones to space rockets, tech is everywhere! What fascinates you most?",
                "Tech trends like AI and machine learning are shaping the future!"
            ],

            # Default responses
            "default": [
                "That's interesting! Tell me more about that.",
                "I find that topic fascinating! What's your take on it?",
                "That's something worth discussing! What do you think?",
                "Hmm, I'd love to learn more about that from your perspective!"
            ]
        }

        self.patterns = {
            "greeting": r"(hello|hi|hey|good morning|good afternoon|good evening)",
            "jokes": r"(joke|funny|laugh|humor|tell me something funny)",
            "fun": r"(fun|funny|entertainment|enjoy|cool|awesome|amazing)",
            "about_bot": r"(who are you|what are you|tell me about yourself)",
            "wellbeing": r"(how are you|how do you feel|are you okay)",
            "programming": r"(programming|coding|python|java|code|developer)",
            "technology": r"(technology|tech|computer|AI|artificial intelligence)"
        }

    def get_response(self, user_input):
        user_input = user_input.lower().strip()

        # Check patterns
        for category, pattern in self.patterns.items():
            if re.search(pattern, user_input, re.IGNORECASE):
                return random.choice(self.responses[category])

        # Default response
        return random.choice(self.responses["default"])


# Initialize chatbot
bot = SmartChatbot()

print("Enhanced Chatbot is ready! Type 'quit' to exit.")
print("Try: 'tell me a joke', 'how are you', 'what is programming'")
print("-" * 60)

# Main chat loop
while True:
    user_input = input("You: ")

    if user_input.lower() == 'quit':
        print("Goodbye! Thanks for chatting! 😊")
        break

    response = bot.get_response(user_input)
    print(f"Bot: {response}")
    print("-" * 60)

