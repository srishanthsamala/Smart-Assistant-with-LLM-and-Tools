# Smart Assistant (Level 2 — LLM + Tool Integration)

## Overview
This project is a chatbot that uses OpenAI's LLM along with a **calculator tool**.  
It detects math-related queries and delegates them to the calculator, otherwise uses the LLM.

## Files
- `chatbot_with_tool.py` → Main chatbot logic with tool integration
- `calculator_tool.py` → Math parser & calculator utility
- `logs.json` → Example interaction logs
- `README.md` → Documentation

## Setup
1. Install dependencies:
   ```bash
   pip install openai
   ```

2. Set your OpenAI API key:
   - On Linux/macOS:
     ```bash
     export OPENAI_API_KEY="your_api_key"
     ```
   - On Windows PowerShell:
     ```powershell
     setx OPENAI_API_KEY "your_api_key"
     ```

3. Run the chatbot:
   ```bash
   python chatbot_with_tool.py
   ```

## Example Interactions
- `What is 12 times 7?` → Uses calculator tool  
- `Add 45 and 30` → Uses calculator tool  
- `What is the capital of France?` → LLM answers  
- `Multiply 9 and 8, and also tell me the capital of Japan.` → Graceful failure (multi-step not supported yet)  
