import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
client = OpenAI()

instructions = """
You are Atlas, an intelligent travel concierge.
Use the previous conversation to interpret follow-up questions. 
"""

conversation_history = []

total_input_tokens = 0
total_output_tokens = 0

while True:
    user_input = input("\nYou:")

    if user_input.lower() == "exit":
        break

    if user_input.lower() == "reset":
        conversation_history.clear()
        total_input_tokens = 0
        total_output_tokens = 0
        print("Conversation reset")
        continue

    conversation_history.append({"role": "user", "content": user_input})

    response = client.responses.create(
        model=MODEL, instructions=instructions, input=conversation_history
    )

    assistant_response = response.output_text

    conversation_history.append({"role": "assistant", "content": assistant_response})

    if response.usage:
        total_input_tokens += response.usage.input_tokens
        total_output_tokens += response.usage.output_tokens

    print(f"/n Atlas :{assistant_response}")

    print(
        f"Cumulative usage: "
        f"{total_input_tokens} input tokens, "
        f"{total_output_tokens} output tokens"
    )
