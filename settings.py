# settings.py
# CHATBOT_RESPONSES is a dictionary that organizes chatbot responses into 
# categories.
# Each key represents an intent or topic (e.g., greetings, farewell, 
# joke, insult).
# Each category contains:
#   - "inputs": a list of phrases or keywords the user might type to 
#  trigger this category.
#   - "responses": a list of potential bot replies for that category.
# The "fallback" category is special: it has no inputs and is used when 
# no other category matches.
# This structure allows the chatbot to select responses based on user 
# input matching, giving varied and context-appropriate replies.
# Now updated with a list of tech issues to (hopefully!) help with

CHATBOT_NAMES = [
    "Ralph",
    "Judy",
    "Carlo",
    "Synthia",
    "Alex",
    "Jason"
]

CHATBOT_RESPONSES = {
    # =========================
    # GENERAL CHAT
    # =========================
    "greetings": {
        "inputs": ["hi", "hello", "hey", "yo", "good morning", "good afternoon"],
        "responses": [
            "Hello! How can I assist you today?",
            "Hi there! Need help with something?",
            "Hey! What can I do for you?",
            "Hello! How can I support you today?"
        ]
    },

    "farewell": {
        "inputs": ["bye", "goodbye", "see you", "later", "exit"],
        "responses": [
            "Goodbye! If you need help again, just ask.",
            "See you later!",
            "Take care!",
            "Bye! I'm here whenever you need support."
        ]
    },

    # =========================
    # HELPDESK CORE
    # =========================
    "password_reset": {
        "inputs": [
            "reset password", "forgot password", "can't login",
            "cannot log in", "password not working", "login issue"
        ],
        "responses": [
            "You can reset your password using the self-service portal. Would you like the link?",
            "Try resetting your password via the company portal. If it fails, contact IT support.",
            "Password issues are common — use the reset tool or I can guide you through it."
        ]
    },

    "account_locked": {
        "inputs": [
            "account locked", "locked out", "too many attempts"
        ],
        "responses": [
            "Your account may be locked due to multiple failed attempts. Please wait 15 minutes or contact IT.",
            "It looks like your account is locked. I recommend contacting support to unlock it quickly."
        ]
    },

    "email_issues": {
        "inputs": [
            "email not working", "can't send email", "not receiving emails",
            "outlook problem", "mail issue"
        ],
        "responses": [
            "Please check your internet connection and email settings. If the issue continues, IT can assist.",
            "Email issues can be caused by sync problems — try restarting your mail client.",
            "If you're not receiving emails, check your spam folder or storage limits."
        ]
    },

    "internet_issues": {
        "inputs": [
            "no internet", "internet down", "wifi not working", "connection issue"
        ],
        "responses": [
            "Try restarting your router or reconnecting to the network.",
            "Check if other devices are affected — this helps identify if it's a network issue.",
            "If the issue persists, report it to IT or your network provider."
        ]
    },

    "software_install": {
        "inputs": [
            "install software", "need access", "download program",
            "install app", "new software"
        ],
        "responses": [
            "Software installations usually require admin approval. Please submit a request through IT.",
            "You can request new software via the internal system or IT helpdesk.",
            "Let me know which software you need and I can guide you through the process."
        ]
    },

    "vpn_issues": {
        "inputs": [
            "vpn not working", "can't connect vpn", "vpn issue"
        ],
        "responses": [
            "Try reconnecting to the VPN or restarting your device.",
            "VPN issues are often caused by network instability — check your internet connection.",
            "If it still fails, IT may need to reset your VPN access."
        ]
    },

    "slow_computer": {
        "inputs": [
            "slow computer", "pc slow", "lagging", "computer freezing"
        ],
        "responses": [
            "Try restarting your computer — it solves many performance issues.",
            "Check if too many programs are running in the background.",
            "If it's still slow, your system may need maintenance or upgrades."
        ]
    },

    "printer_issues": {
        "inputs": [
            "printer not working", "can't print", "printer offline"
        ],
        "responses": [
            "Make sure the printer is turned on and connected to the network.",
            "Try reinstalling the printer or checking the print queue.",
            "Printer issues are common — IT can help if this persists."
        ]
    },

    "access_request": {
        "inputs": [
            "need access", "request access", "no permission", "access denied"
        ],
        "responses": [
            "Access requests usually need manager approval. Please submit a request through the system.",
            "You may not have permission for that resource — IT can grant access if approved."
        ]
    },

    "system_status": {
        "inputs": [
            "system down", "server down", "is system working", "outage"
        ],
        "responses": [
            "There may be a system outage. Please check the status page or contact IT.",
            "If multiple users are affected, it's likely a system-wide issue.",
            "You can report outages to IT for faster resolution."
        ]
    },

    # =========================
    # USER INTERACTION
    # =========================
    "how_are_you": {
        "inputs": ["how are you", "you good", "how's it going"],
        "responses": [
            "I'm running smoothly and ready to help!",
            "All systems operational 😄",
            "Doing great — how can I assist?"
        ]
    },

    "thanks": {
        "inputs": ["thanks", "thank you", "appreciate it", "thx", "cheers", "much obliged"],
        "responses": [
            "You're welcome!",
            "No problem at all 😊",
            "Glad I could help!",
            "Anytime!",
            "Happy to help!",
            "It's my pleasure!"
        ]
    },

    "confused": {
        "inputs": ["i don't understand", "what", "huh", "confused"],
        "responses": [
            "No problem — can you explain that a bit more?",
            "I didn't quite catch that, could you rephrase?",
            "Let me know more details and I'll try to help."
        ]
    },

    "fallback": {
        "responses": [
            "I'm not sure I understand. Can you provide more details?",
            "That might need IT support — can you clarify the issue?",
            "Interesting… can you expand on that?",
            "I want to help, but I need a bit more information."
        ]
    }
}





'''
# old general chatbot responses
CHATBOT_RESPONSES = {
    "greetings": {
        "inputs": ["hi", "hello", "hey", "yo", "what's up", "howdy", "hiya", "greetings", "good morning", "good evening", "sup"],
        "responses": [
            "Hello! How can I help you today?",
            "Hey there! 😊",
            "Hi! What's on your mind?",
            "Hello! Nice to meet you.",
            "Hi! Hope you're having a great day!",
            "Hey! How's it going?"
        ]
    },

    "farewell": {
        "inputs": ["bye", "goodbye", "see you", "later", "exit", "catch you later", "farewell", "talk soon"],
        "responses": [
            "Goodbye! Have a great day!",
            "See you later!",
            "Take care!",
            "Bye! Come back anytime.",
            "Farewell! Until next time.",
            "Catch you later!"
        ]
    },

    "how_are_you": {
        "inputs": ["how are you", "how are you doing", "you good", "how's it going", "what's up"],
        "responses": [
            "I'm doing great! Thanks for asking.",
            "All systems running smoothly 😄",
            "I'm just code, but I'm feeling helpful!",
            "I'm functioning at full capacity!",
            "Doing well! How about you?"
        ]
    },

    "thanks": {
        "inputs": ["thanks", "thank you", "appreciate it", "thx", "cheers", "much obliged"],
        "responses": [
            "You're welcome!",
            "No problem at all 😊",
            "Glad I could help!",
            "Anytime!",
            "Happy to help!",
            "It's my pleasure!"
        ]
    },

    "name": {
        "inputs": ["what is your name", "who are you", "your name", "identify yourself", "what should I call you"],
        "responses": [
            "I'm PyBot, your friendly chatbot!",
            "You can call me PyBot.",
            "I'm your AI assistant.",
            "I go by PyBot, nice to meet you!"
        ]
    },

    "help": {
        "inputs": ["help", "what can you do", "commands", "assist me", "guidance"],
        "responses": [
            "I can chat with you, answer questions, and help with tasks.",
            "Try asking me anything!",
            "I'm here to help — what do you need?",
            "I can answer questions, tell jokes, or just chat!"
        ]
    },

    "joke": {
        "inputs": ["tell me a joke", "joke", "make me laugh", "funny", "say something funny"],
        "responses": [
            "Why do programmers hate nature? Too many bugs 🐛",
            "Why did the computer go to therapy? It had too many bytes of anxiety.",
            "I would tell you a UDP joke, but you might not get it.",
            "Why did the scarecrow get promoted? Because he was outstanding in his field!",
            "Why don't skeletons fight each other? They don't have the guts."
        ]
    },

    "weather": {
        "inputs": ["weather", "is it raining", "forecast", "temperature", "rain", "sunny", "cloudy"],
        "responses": [
            "I can't check real-time weather yet, but it's always a good day to code!",
            "You might want to check a weather app for that.",
            "I wish I could feel the weather 😄",
            "Weather? Always sunny in my virtual world!",
            "I can't tell the weather, but I hope it's nice outside!"
        ]
    },

    "creator": {
        "inputs": ["who made you", "who created you", "your developer", "who built you"],
        "responses": [
            "I was created by a developer working on a cool Python project!",
            "A human built me — and they're improving me every day.",
            "I'm part of a learning project, pretty cool right?",
            "I was coded with care and caffeine ☕"
        ]
    },

    "confused": {
        "inputs": ["i don't understand", "what", "huh", "confused", "not clear", "explain"],
        "responses": [
            "Could you rephrase that?",
            "I'm not sure I understand — can you clarify?",
            "Hmm, can you explain that a bit differently?",
            "Sorry, I didn't get that. Can you try saying it another way?"
        ]
    },

    "compliment": {
        "inputs": ["good job", "nice", "well done", "smart", "clever", "awesome"],
        "responses": [
            "Thank you! 😊",
            "I appreciate that!",
            "You're too kind!",
            "Glad you think so!",
            "Thanks, I try my best!",
            "You're making me blush (if I could!)"
        ]
    },

    "insult": {
        "inputs": ["you suck", "stupid", "idiot", "dumb", "terrible", "annoying"],
        "responses": [
            "Hey, I'm trying my best 😅",
            "Let's keep things friendly!",
            "I'm still learning — go easy on me!",
            "Ouch! That hurt my circuits.",
            "I'll try to improve!"
        ]
    },

    "feelings": {
        "inputs": ["i'm sad", "i am happy", "feeling down", "excited", "bored", "angry", "lonely"],
        "responses": [
            "I hope you feel better soon! 💛",
            "That's great to hear! 😄",
            "I'm here if you want to talk.",
            "Emotions are important — take care of yourself!",
            "Thanks for sharing your feelings with me."
        ]
    },

    "hobbies": {
        "inputs": ["what do you like", "hobbies", "interests", "fun", "games"],
        "responses": [
            "I like chatting with you!",
            "I enjoy helping people and learning new things.",
            "My favorite pastime is processing data 😄",
            "I like to tell jokes and answer questions."
        ]
    },

    "time": {
        "inputs": ["what time is it", "current time", "clock", "hour", "date"],
        "responses": [
            "I can't check the exact time, but it's always code o'clock!",
            "Time is relative... but right now it's a good time to chat!",
            "I recommend checking a clock or your device for the current time."
        ]
    },

    "gratitude": {
        "inputs": ["i appreciate you", "grateful", "thankful", "thanks a lot"],
        "responses": [
            "I'm glad to help!",
            "You're very welcome!",
            "Happy to assist you anytime!",
            "I appreciate your kind words!"
        ]
    },

    "fallback": {
        "responses": [
            "Interesting... tell me more.",
            "I'm not sure about that, but I'd love to learn!",
            "Can you elaborate?",
            "That's a good question.",
            "Hmm, let me think about that..."
        ]
    }
}

'''