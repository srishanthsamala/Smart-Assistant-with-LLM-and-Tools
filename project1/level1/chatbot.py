import os
from openai import OpenAI

# Initialize client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def ask_llm(user_input):
    """
    Sends user input to LLM with structured prompt.
    """
    system_prompt = """
You are a smart assistant. Always:
1. Think step by step.
2. Provide clear structured reasoning.
3. If the user asks for math (like addition, subtraction, etc.), refuse and suggest using a calculator instead.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",  # Fast & cheap, works well
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_input}
        ],
        temperature=0.5,
        max_tokens=300
    )

    return response.choices[0].message.content.strip()

def main():
    print("🤖 Smart Assistant (Level 1 - LLM Only)")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Assistant: Goodbye 👋")
            break

        answer = ask_llm(user_input)
        print(f"Assistant: {answer}\n")

if __name__ == "__main__":
    main()
