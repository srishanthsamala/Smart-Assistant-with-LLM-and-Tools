
# Smart Assistant 🤖

This project is a simple but smart Python application that integrates LLMs with tool usage and multi-step reasoning.

## 📂 Project Structure
```
smart-assistant/
│── README.md
│── interaction_logs_level1.txt
│── interaction_logs_level2.txt
│── interaction_logs_level3.txt
│
├── level1/
│   └── chatbot.py
│
├── level2/
│   ├── chatbot_with_tool.py
│   └── calculator_tool.py
│
└── level3/
    └── chatbot_multistep.py
```

## 🚀 How to Run

### Setup API Key
For **PowerShell**:
```powershell
setx OPENAI_API_KEY "your_api_key"
```

For **Linux/Mac (bash/zsh)**:
```bash
export OPENAI_API_KEY="your_api_key"
```

### Install Dependencies
```bash
pip install openai
```

### Run Level 1
```bash
python level1/chatbot.py
```

### Run Level 2
```bash
python level2/chatbot_with_tool.py
```

### Run Level 3
```bash
python level3/chatbot_multistep.py
```

## 📝 Notes
- Level 1: Prompt engineering only
- Level 2: Adds a calculator tool
- Level 3: Multi-step reasoning with tool + LLM chaining
