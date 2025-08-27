import json
from openai import OpenAI
from calculator_tool import calculate

client = OpenAI()

LOG_FILE = "logs.json"

def log_interaction(user_input, response):
    log_entry = {"user": user_input, "assistant": response}
    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(log_entry) + "\n")

def detect_math(query: str) -> bool:
    keywords = ["add", "plus", "sum", "subtract", "minus", "difference",
                "multiply", "times", "product", "divide", "divided"]
    return any(word in query.lower() for word in keywords)

def ask_llm(question: str) -> str:
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": question}],
        max_tokens=100
    )
    return response.choices[0].message.content

def main():
    print("Chatbot with Calculator Tool (Level 2) — type 'quit' to exit")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["quit", "exit"]:
            print("Goodbye!")
            break

        if detect_math(user_input):
            try:
                result = calculate(user_input)
                answer = f"Calculator result: {result}"
            except Exception as e:
                answer = f"Error: {str(e)}"
        else:
            answer = ask_llm(user_input)

        print("Bot:", answer)
        log_interaction(user_input, answer)

if __name__ == "__main__":
    main()
