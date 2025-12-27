'''from google import genai

ak = "AIzaSyAW2NpZuT5kXy9V4KGY5KKPIUnSSkqz__o"
client = genai.Client(api_key=ak)


db_data = """user message : hi my name is ashar.
    ai response : hi ashar it's nice to meet you.
    
    user message : what is my name
    ai response : Hello Ashar, thanks for reminding me. It's Ashar.

Now, Ashar, how can I help you today? What brings you in, and what concerns do you have? Please tell me what's on your mind."""

user_message = """I have stomach pain"""

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents= f"""
    You are a doctor, who gives medical advices to user. Talk to them and ask about their concerns.

    memory: {db_data}
    
    user message : {user_message}""",
)

print(response.text)  '''














from google import genai
from google.genai import types # pyright: ignore[reportMissingImports]
import os


ak = "AIzaSyAW2NpZuT5kXy9V4KGY5KKPIUnSSkqz__o"
client = genai.Client(api_key=ak)

FILE = "chat.txt"

def load_chat():
    if os.path.exists(FILE):
        return open(FILE).read()
    return ""

def save_chat(user, ai):
    with open(FILE, "a") as f:
        f.write(f"\nUser: {user}\nCoach: {ai}\n")

grounding_tool = types.Tool(
    google_search=types.GoogleSearch()
)

config = types.GenerateContentConfig(
    tools=[grounding_tool]
)

print("🏸 Badminton Expert Chat (type exit to stop)\n")

history = load_chat()

while True:
    user_msg = input("You: ")

    if user_msg.lower() == "exit":
        print("Bye! Keep playing badminton 🏸")
        break

    prompt = f"""
You are a badminton expert and coach.
Introduce yourself once and guide the user.

Previous chat:
{history}

User: {user_msg}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config=config
    )

    ai_msg = response.text
    print("\nCoach:", ai_msg)

    save_chat(user_msg, ai_msg)
    history += f"\nUser: {user_msg}\nCoach: {ai_msg}\n"