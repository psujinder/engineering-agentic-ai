import os
import time

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

client = OpenAI()

instructions = """
You are an intelligent travel concierge 
specializing in wildlife photography. 
Communicate uncertainity when factual information
is unavailable. 
"""

user_input = """
Recomment three wildlife photography 
destinations in India during March
"""

start_time = time.perf_counter()

response = client.responses.create(
    model=MODEL, instructions=instructions, input=user_input
)

elapsed_time = time.perf_counter() - start_time

print(response.output_text)

if response.usage:
    print("Input tokens:", response.usage.input_tokens)
    print("Output tokens:", response.usage.output_tokens)
    print("Total tokens:", response.usage.total_tokens)

print(f"Latency :{elapsed_time:.2f} seconds")
