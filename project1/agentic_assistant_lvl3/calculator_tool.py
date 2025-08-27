# calculator_tool.py
# Supports addition and multiplication operations described in natural language.
import re

def add_numbers(nums):
    return sum(nums)

def multiply_numbers(nums):
    res = 1
    for n in nums:
        res *= n
    return res

def parse_numbers(text):
    # find integers (including negative)
    nums = re.findall(r'-?\d+', text)
    return [int(n) for n in nums]

def calculate_from_text(text: str) -> str:
    """Detects add/multiply and computes result.
    Supports phrases like:
     - 'Add 10 and 20'
     - 'multiply 5 and 6'
     - 'Add 2 and 2 and multiply 3 and 3' (returns two results separated by ';')
    """
    t = text.lower()
    results = []
    # Split into sub-operations by ' and ' but keep "add X and Y and multiply"
    # We'll use simple patterns to find occurrences of add/multiply blocks.
    import re
    # pattern finds segments that contain add/plus/sum OR multiply/times/product
    seg_pattern = re.compile(r'(?:(?:add|plus|sum|subtract|minus|difference)[^;,.]*)|(?:(?:multiply|times|product|multiplied)[^;,.]*)', re.IGNORECASE)
    segments = seg_pattern.findall(text)
    if not segments:
        # fallback: if contains 'multiply' or 'add' anywhere, try whole text
        if 'multiply' in t or 'times' in t or 'add' in t or 'plus' in t:
            segments = [text]
    for seg in segments:
        s = seg.lower()
        nums = parse_numbers(s)
        if not nums:
            results.append("❌ No numbers found for: " + seg.strip())
            continue
        if any(word in s for word in ['multiply', 'times', 'product', 'multiplied']):
            results.append(str(multiply_numbers(nums)))
        elif any(word in s for word in ['add', 'plus', 'sum']):
            results.append(str(add_numbers(nums)))
        elif any(word in s for word in ['subtract', 'minus', 'difference']):
            if len(nums) >= 2:
                results.append(str(nums[0] - nums[1]))
            else:
                results.append('❌ Need two numbers to subtract.')
        else:
            results.append('❌ Unsupported math operation in: ' + seg.strip())
    return '; '.join(results) if results else '❌ No math operation detected.'
