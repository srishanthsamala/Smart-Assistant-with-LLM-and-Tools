# Agentic Assistant (Level 3 — HARD)

This project implements a simple agent that can break multi-step user queries into steps
and call tools for each step. Tools included:
- translator_tool.py (English -> German)
- calculator_tool.py (Addition & Multiplication)
- full_agent.py (orchestrator / agent)

## Run
1. Unzip and `cd` into folder.
2. (Optional) set OPENAI_API_KEY for LLM answers:
   - PowerShell temporary: `$env:OPENAI_API_KEY="sk-..."`
   - Permanent: `setx OPENAI_API_KEY "sk-..."` then restart terminal.
3. Install dependencies (only if using LLM):
   ```bash
   pip install openai
   ```
4. Run:
   ```bash
   python full_agent.py
   ```

## Example commands to try
- `Translate 'Good Morning' into German and then multiply 5 and 6.`
- `Add 10 and 20, then translate 'Have a nice day' into German.`
- `Tell me the capital of Italy, then multiply 12 and 12.`
- `Translate 'Sunshine' into German.`
- `Add 2 and 2 and multiply 3 and 3.`
- `What is the distance between Earth and Mars?`

## Memory
Save memories using: `remember: favorite_color = blue`
Retrieve them later — memory saved in memory.json
