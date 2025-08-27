# full_agent.py
# Agentic assistant for Level 3 — breaks queries into steps and uses tools:
# - translator_tool.translate(text)
# - calculator_tool.calculate_from_text(text)
#
# It also logs history to logs.json and stores simple memory in memory.json

import os, json, re
from datetime import datetime
# Optional LLM support via OpenAI if API key is present
OPENAI_KEY = os.getenv('OPENAI_API_KEY')
try:
    if OPENAI_KEY:
        from openai import OpenAI
        client = OpenAI(api_key=OPENAI_KEY)
    else:
        client = None
except Exception:
    client = None

from translator_tool import translate as translator_translate
from calculator_tool import calculate_from_text as calculator_compute

LOG_FILE = 'logs.json'
MEMORY_FILE = 'memory.json'

def load_memory():
    if os.path.exists(MEMORY_FILE):
        try:
            with open(MEMORY_FILE, 'r') as f:
                return json.load(f)
        except Exception:
            return {}
    return {}

def save_memory(mem):
    with open(MEMORY_FILE, 'w') as f:
        json.dump(mem, f, indent=2)

def log_entry(entry):
    data = []
    if os.path.exists(LOG_FILE):
        try:
            with open(LOG_FILE, 'r') as f:
                data = json.load(f)
        except Exception:
            data = []
    data.append(entry)
    with open(LOG_FILE, 'w') as f:
        json.dump(data, f, indent=2)

def plan_steps(query: str):
    """Produce a list of step dicts in order from the user's query.
    Each step is {'type': 'translate'|'math'|'llm', 'text': <text>}"""
    q = query.strip()
    # Split by ' then ' or ';' or ' and then '
    parts = re.split(r'\b(?:then|and then|;|\band then\b)\b', q, flags=re.IGNORECASE)
    parts = [p.strip(' ,') for p in parts if p.strip()]
    steps = []
    for p in parts:
        low = p.lower()
        if low.startswith('translate') or 'translate' in low:
            # extract quoted text or the phrase after translate
            m = re.search(r"translate\s+['\"](?P<t>[^'\"]+)['\"]\s*into\s+german", p, re.IGNORECASE)
            if m:
                steps.append({'type':'translate','text': m.group('t')})
            else:
                # try to capture text after translate ... into german
                m2 = re.search(r"translate\s+(?P<t>.*?)\s+into\s+german", p, re.IGNORECASE)
                if m2:
                    steps.append({'type':'translate','text': m2.group('t').strip(" '\"")})
                else:
                    # fallback: whole part
                    steps.append({'type':'translate','text': p})
        elif any(word in low for word in ['add','plus','sum','multiply','times','product','subtract','minus']):
            # math step
            steps.append({'type':'math','text': p})
        else:
            # default to LLM question
            steps.append({'type':'llm','text': p})
    return steps

def run_llm(question: str):
    if not client:
        return "❌ No LLM available — set OPENAI_API_KEY to enable LLM answers."
    try:
        resp = client.chat.completions.create(
            model='gpt-4o-mini',
            messages=[{'role':'user','content': question}],
            max_tokens=200,
            temperature=0.2
        )
        return resp.choices[0].message.content.strip()
    except Exception as e:
        return f"❌ LLM error: {e}"

def execute_steps(steps):
    outputs = []
    for i, step in enumerate(steps, start=1):
        stype = step['type']
        text = step['text']
        if stype == 'translate':
            res = translator_translate(text)
            outputs.append({'step': i, 'type': 'translate', 'input': text, 'output': res})
        elif stype == 'math':
            res = calculator_compute(text)
            outputs.append({'step': i, 'type': 'math', 'input': text, 'output': res})
        elif stype == 'llm':
            res = run_llm(text)
            outputs.append({'step': i, 'type': 'llm', 'input': text, 'output': res})
        else:
            outputs.append({'step': i, 'type': 'unknown', 'input': text, 'output': '❌ Unknown step type'})
    return outputs

def pretty_print_results(outputs):
    lines = []
    for o in outputs:
        if o['type'] == 'translate':
            lines.append(f"Step {o['step']}: Translate -> '{o['input']}' => {o['output']}")
        elif o['type'] == 'math':
            lines.append(f"Step {o['step']}: Math -> '{o['input']}' => {o['output']}")
        else:
            # llm or other
            lines.append(f"Step {o['step']}: LLM -> '{o['input']}' => {o['output']}")
    return '\n'.join(lines)

def main():
    print("Agentic Assistant (Level 3) — type 'exit' to quit") 
    memory = load_memory()
    while True:
        q = input("You: ").strip()
        if not q:
            continue
        if q.lower() in ['exit','quit']:
            print('Goodbye 👋')
            break
        # special memory commands
        if q.lower().startswith('remember:'):
            # format: remember: key = value
            m = re.match(r'remember:\s*(?P<k>[^=]+)=\s*(?P<v>.+)', q, re.IGNORECASE)
            if m:
                key = m.group('k').strip()
                val = m.group('v').strip()
                memory[key] = val
                save_memory(memory)
                print(f"Saved memory: {key} = {val}")
                continue
            else:
                print("To save memory, use: remember: key = value") 
                continue
        # planning
        steps = plan_steps(q)
        # simple check: if mixed math+llm in single step string without explicit 'then', we try to split more aggressively
        # (handled by plan_steps splitting by 'then', but for "Add 2 and 2 and multiply 3 and 3" plan_steps will produce one math step
        # calculator supports multiple ops in one text and returns ';' separated results)
        outputs = execute_steps(steps)
        entry = {
            'timestamp': datetime.utcnow().isoformat() + 'Z',
            'query': q,
            'plan': steps,
            'results': outputs
        }
        log_entry(entry)
        # print nicely
        print('\n' + pretty_print_results(outputs) + '\n')

if __name__ == '__main__':
    main()
