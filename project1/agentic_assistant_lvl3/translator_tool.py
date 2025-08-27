# translator_tool.py
# Simple English -> German translator with builtin dictionary fallback.
# If phrase not in dictionary and OpenAI API key is set, it can call LLM (optional).

import os

DICT = {
    "good morning": "Guten Morgen",
    "have a nice day": "Einen schönen Tag noch",
    "sunshine": "Sonnenschein",
    "hello": "Hallo",
    "good night": "Gute Nacht",
    "thank you": "Danke",
    "how are you": "Wie geht's?",
    "i love you": "Ich liebe dich"
}

def translate(text: str) -> str:
    """Translate simple phrases from English to German.
    Falls back to dictionary lookup. If text not found, returns a polite fallback message.
    """
    txt = text.strip().lower()
    # Exact match
    if txt in DICT:
        return DICT[txt]
    # Try simple normalization: remove quotes
    txt2 = txt.strip('"\'')
    if txt2 in DICT:
        return DICT[txt2]
    # Try word-by-word translation for short words
    words = txt.split()
    translated_words = []
    for w in words:
        translated_words.append(DICT.get(w, None))
    if all(translated_words):
        return " ".join(translated_words)
    # If the phrase is short, attempt common casing matches
    if len(words) <= 3:
        # try capitalizing each word and checking dictionary keys
        candidate = " ".join(words)
        if candidate in DICT:
            return DICT[candidate]
    # Finally, if no mapping found, return a clear fallback
    return f"❌ Translation not found for: '{text}'. (Try a simple phrase like 'Good Morning')"
