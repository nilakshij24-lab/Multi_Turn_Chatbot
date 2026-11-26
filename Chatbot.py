import os
from groq import Groq
from dotenv import load_dotenv

# Load API key
load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# System prompt
messages = [
    {
        "role": "system",
        "content": "You are a friendly Python tutor. "
                   "Explain concepts in simple language "
                   "with examples."
    }
]

# Store the last N messages
MAX_HISTORY = 6

print("Welcome to Multi-Turn Chatbot!")
print("Type 'exit' to stop the chatbot.")

while True:

    # Get user input
    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        print("Chatbot: Goodbye!")
        break

    # Add user message to history
    messages.append({
        "role": "user",
        "content": user_input
    })

    # Generate AI response
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages,
        temperature=1.0,
        max_tokens=500,
        top_p=1.0
    )

    # Extract assistant response
    bot_reply = response.choices[0].message.content

    print("\nChatbot:", bot_reply)

    # Add assistant response to history
    messages.append({
        "role": "assistant",
        "content": bot_reply
    })

    # Keep only the last N conversation messages
    messages = [messages[0]] + messages[-MAX_HISTORY:]
