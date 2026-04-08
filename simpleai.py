# simpleai.py
# Implements the SimpleAI and ChatBot classes
# TO-DO: 
# - As we are now serving IT Helpdesk requests, build a ticketing system on top
# - Improve to go through technical issues procedurally, rather than random picks
# - Improve conversation flow, or improve answers to not ask for follow up questions.

from settings import CHATBOT_RESPONSES, CHATBOT_NAMES
import random
import re




class SimpleAI:
    def __init__(self):
        self.responses = CHATBOT_RESPONSES
        self.name = random.choice(CHATBOT_NAMES)


    # Take whatever the user typed and return a response from the chatbot.
    # This works by checking each category in CHATBOT_RESPONSES and seeing
    # if the user's input contains any of the trigger phrases.
    # If nothing matches, we just pick something from the fallback
    # reponses.
    def get_response(self, user_input) -> str:
        # lowercase the input so we can match phrases without worrying about capitalization
        user_input_lc = re.sub(r"[^\w\s]", "", user_input.lower()).strip()
        words = set(user_input_lc.split())

        best_category = None
        best_match = None
        best_score = 0

        # loop through each category and its data
        for category, data in self.responses.items():
            if category == "fallback":
                continue  # skip fallback in scoring
            
            # check all the phrases in this category
            for phrase in data.get("inputs", []):
                phrase_lc = phrase.lower()
                phrase_words = set(phrase_lc.split())

                score = 0

                # 1: exact phrase match
                if phrase_lc == user_input_lc.strip():
                    score += 20
                elif phrase_lc in words:
                    score += 10  # single word match

                # 2: word overlap
                score += len(words & phrase_words)

                # 3: substring match (only if phrase length > 2)
                if score == 0 and len(phrase_lc) > 2 and phrase_lc in user_input_lc:
                    score += 1

                # keep a record of the best match so far in the loop
                if score > best_score:
                    best_score = score
                    best_match = data["responses"]
                    best_category = category

        # fallback if nothing matched
        if best_score == 0 or best_match is None:
            best_match = self.responses["fallback"]["responses"]
            best_category = "fallback"

        print(f"🧪 [DEBUG] Matched category: {best_category} | Best Score: {best_score}")
        # return a random suitable response from the CHATBOT_RESPONSES
        return random.choice(best_match)
    

    def style_response(self, text):
        prefixes = ["Hmm,", "Well,", "Okay,", "Interesting,"]
        return f"{random.choice(prefixes)} {text}"




class ChatBot:
    def __init__(self, name):
        self.name = name
        self.ai = SimpleAI()
    
    def greet(self):
        print(f"🤖 {self.name}: Hello! My name is {self.ai.name}. Type 'bye' to exit. What seems to be the problem?")

    def chat(self):
        self.greet()
        while True:
            user_input = input("🧑 You: ")

            if user_input.lower() == "bye":
                print(f"🤖 {self.name}: Goodbye!")
                break

            response = self.ai.get_response(user_input)

            # Print and add assistant response
            print(f"🤖 {self.name}: {response}")





# Run the bot
if __name__ == "__main__":
    print(CHATBOT_RESPONSES["thanks"]["inputs"])
    bot = ChatBot("Technical Support Guru")
    bot.chat()

        