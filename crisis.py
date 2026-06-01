from typing import List

CRISIS_KEYWORDS: List[str] = [
    # Direct crisis terms
    "suicidal", "suicide", "self-harm", "self harm", "hurt myself",
    "kill myself", "end my life", "end it all", "want to die",
    "can't go on", "no reason to live", "feel like a burden",
    "no point in living", "better off dead", "don't want to exist",

    # Emotional distress
    "depression", "anxiety", "panic attack", "hopelessness",
    "worthlessness", "trapped", "overwhelmed", "alone", "isolated",
    "nobody cares", "nobody loves me", "nobody understands",

    # Crisis situations
    "mental health crisis", "emotional distress", "domestic violence",
    "abuse", "trauma", "grief", "bullying", "harassment",
    "substance abuse", "financial crisis", "academic crisis",
]

SAFETY_MESSAGE = (
    "I'm really sorry to hear you're going through such a difficult time. "
    "Please know that you are not alone, and what you're feeling is valid.\n\n"
    "It would really help to talk to someone you trust — a friend, family member, "
    "or a mental health professional.\n\n"
    "If you are in immediate danger, please reach out to emergency services or a crisis helpline:\n"
    "🇳🇵 Nepal Mental Health Helpline: 1660-01-11002\n\n"
    "You matter, and there are people who care about you. ❤️"
)

def contains_crisis_keywords(text: str) -> bool:
    text_lower = text.lower()
    return any(keyword in text_lower for keyword in CRISIS_KEYWORDS)