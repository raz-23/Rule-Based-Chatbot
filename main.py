import re, random
from datetime import datetime
from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)

# -------------------------------
# DATA
# -------------------------------
destinations = {
    "beaches": ["Bali", "Maldives", "Phuket"],
    "mountains": ["Swiss Alps", "Rocky Mountains", "Himalayas"],
    "cities": ["Tokyo", "Paris", "New York"]
}

jokes = [
    "Why don't programmers like nature? Too many bugs!",
    "Why did the computer go to the doctor? It caught a virus!",
    "Why do travelers feel warm? Because of hot spots!"
]

weather_data = {
    "tokyo": "Sunny, 25°C",
    "paris": "Cloudy, 18°C",
    "new york": "Rainy, 20°C"
}

news_samples = [
    "Tech companies are launching new AI tools.",
    "Tourism is increasing worldwide this year.",
    "New travel destinations are trending on social media."
]

# -------------------------------
# HELPER FUNCTIONS
# -------------------------------
def normalize_input(text):
    return re.sub(r"\s+", " ", text.strip().lower())

# -------------------------------
# FEATURES
# -------------------------------
def recommend():
    print(Fore.CYAN + "TravelBot: Beaches, mountains, or cities?")
    pref = normalize_input(input(Fore.YELLOW + "You: "))

    if pref in destinations:
        place = random.choice(destinations[pref])
        print(Fore.GREEN + f"TravelBot: How about {place}? 😊")
    else:
        print(Fore.RED + "TravelBot: I don't have that category.")

def packing_tips():
    print(Fore.CYAN + "TravelBot: How many days is your trip?")
    days = input(Fore.YELLOW + "You: ")
    print(Fore.GREEN + f"TravelBot: Packing tips for {days} days:")
    print(Fore.GREEN + "- Comfortable clothes")
    print(Fore.GREEN + "- Charger & documents")
    print(Fore.GREEN + "- Weather-appropriate items")

def tell_joke():
    print(Fore.YELLOW + f"TravelBot: {random.choice(jokes)} 😂")

def weather_info():
    print(Fore.CYAN + "TravelBot: Which city?")
    city = normalize_input(input(Fore.YELLOW + "You: "))
    info = weather_data.get(city, "Weather data not available.")
    print(Fore.GREEN + f"TravelBot: Weather in {city.title()} → {info}")

def news_update():
    print(Fore.GREEN + "TravelBot: Here's a news update 📰")
    print(Fore.GREEN + random.choice(news_samples))

def local_time():
    print(Fore.CYAN + "TravelBot: Showing local time ⏰")
    now = datetime.now().strftime("%H:%M:%S")
    print(Fore.GREEN + f"TravelBot: Current time is {now}")

# -------------------------------
# HELP MENU
# -------------------------------
def show_help():
    print(Fore.MAGENTA + "\nI can help with:")
    print(Fore.GREEN + "- Travel recommendations")
    print(Fore.GREEN + "- Packing tips")
    print(Fore.GREEN + "- Weather info")
    print(Fore.GREEN + "- News updates")
    print(Fore.GREEN + "- Local time")
    print(Fore.GREEN + "- Jokes")
    print(Fore.CYAN + "Type 'exit' to quit\n")

# -------------------------------
# MAIN CHAT LOOP
# -------------------------------
def chat():
    print(Fore.CYAN + Style.BRIGHT + "👋 Hello! I'm TravelBot")
    name = input(Fore.YELLOW + "Your name: ")
    print(Fore.GREEN + f"Nice to meet you, {name}!\n")

    show_help()

    while True:
        user_input = normalize_input(input(Fore.YELLOW + f"{name}: "))

        # Keyword matching (can be replaced with NLP intent detection later)
        if re.search(r"recommend|suggest|travel", user_input):
            recommend()
        elif re.search(r"pack|packing", user_input):
            packing_tips()
        elif re.search(r"weather", user_input):
            weather_info()
        elif re.search(r"news", user_input):
            news_update()
        elif re.search(r"time", user_input):
            local_time()
        elif re.search(r"joke|funny", user_input):
            tell_joke()
        elif re.search(r"help", user_input):
            show_help()
        elif re.search(r"exit|bye", user_input):
            print(Fore.CYAN + "TravelBot: Safe travels! ✈️")
            break
        else:
            print(Fore.RED + "TravelBot: I didn't understand that.")

    
# -------------------------------
# RUN
# -------------------------------
if __name__ == "__main__":
    chat()
