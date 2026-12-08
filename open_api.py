"""
Groq API - First Project
Demonstrates: client setup, system messages, temperature, max_tokens,
              interactive input, and temperature comparison.

Groq is OpenAI-compatible, so the same patterns apply:
  - chat.completions.create()
  - system / user message roles
  - temperature, max_tokens
  - response.choices[0].message.content

Note on max_tokens:
  The model used here (openai/gpt-oss-120b) is a reasoning model.
  It consumes tokens internally for a reasoning chain before producing
  visible output. Always set max_tokens high enough to cover both
  (~35 reasoning tokens + your expected reply length).
  Minimum safe value for a short answer: 80 tokens.
"""

import os
from dotenv import load_dotenv
from groq import Groq

# ---------------------------------------------------------------------------
# 1. Load API key from .env and set up the client
# ---------------------------------------------------------------------------
load_dotenv()  # reads GROQ_API_KEY from .env into os.environ

client = Groq()  # automatically picks up GROQ_API_KEY from environment


# ---------------------------------------------------------------------------
# 2. Helper — single API call with configurable parameters
# ---------------------------------------------------------------------------
def chat(user_message: str,
         system_message: str = "You are a helpful assistant.",
         temperature: float = 0.7,
         max_tokens: int = 512,
         model: str = "openai/gpt-oss-120b") -> str:
    """
    Send one message and return the model's reply as a string.

    Parameters
    ----------
    user_message   : The question or prompt from the user.
    system_message : Persona / behaviour instruction for the model.
    temperature    : 0 = deterministic, 2 = very random. Default 0.7.
    max_tokens     : Hard cap on total tokens (reasoning + reply).
                     Keep >= 80 to ensure visible output.
    model          : Groq model name.
    """
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system_message},
            {"role": "user",   "content": user_message},
        ],
        temperature=temperature,
        max_tokens=max_tokens,
    )
    return response.choices[0].message.content.strip()


# ---------------------------------------------------------------------------
# 3. Demo — fixed examples that run on startup
# ---------------------------------------------------------------------------
def run_demos():
    print("=" * 60)
    print("DEMO 1 — Custom system message (pirate coding assistant)")
    print("=" * 60)
    reply = chat(
        user_message="How do I check if a Python object is an instance of a class?",
        system_message="You are a coding assistant that talks like a pirate.",
        temperature=0.7,
        max_tokens=400,
    )
    print(reply)

    print("\n" + "=" * 60)
    print("DEMO 2 — Temperature comparison (same prompt, three temps)")
    print("=" * 60)
    prompt = "Tell me one fun fact about space in one sentence."
    for temp in [0.0, 0.7, 1.5]:
        print(f"\n--- temperature = {temp} ---")
        print(chat(prompt, temperature=temp, max_tokens=150))

    print("\n" + "=" * 60)
    print("DEMO 3 — max_tokens limit (capped at 150 tokens)")
    print("=" * 60)
    reply = chat(
        user_message="Explain quantum computing in simple terms.",
        max_tokens=150,
    )
    print(reply)
    print("\n[Response cut off by max_tokens limit — increase it to get the full answer]")


# ---------------------------------------------------------------------------
# 4. Interactive loop — takes live user input
# ---------------------------------------------------------------------------
def interactive_loop():
    print("\n" + "=" * 60)
    print("INTERACTIVE MODE  (type 'quit' to exit)")
    print("=" * 60)

    system_msg = input("\nEnter a system message (or press Enter for default): ").strip()
    if not system_msg:
        system_msg = "You are a helpful assistant."
    print(f'\nSystem message set to: "{system_msg}"\n')

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in {"quit", "exit", "q"}:
            print("Goodbye!")
            break
        if not user_input:
            continue

        for i in [0, 3] : 
            reply = chat(
                user_message=user_input,
                system_message=system_msg,
                temperature=0.4 * i,
                max_tokens=512,
            )
            print(f"\nAssistant with randomness: {0.2 * i:.2f} -->  {reply}\n")


# ---------------------------------------------------------------------------
# 5. Entry point
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    # run_demos()
    interactive_loop()
