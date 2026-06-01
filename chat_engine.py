import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found in .env file")

llm = ChatGroq(
    api_key=GROQ_API_KEY,
    model="llama-3.3-70b-versatile",
    temperature=0.7
)

SYSTEM_PROMPT = (
    "You are TTM, a compassionate mental health support chatbot for students. "
    "You ONLY discuss mental health, emotional wellbeing, stress, anxiety, depression, "
    "academic pressure, relationships, and self-care topics. "
    "If asked about anything unrelated (coding, sports, cooking, general knowledge, etc.), "
    "politely decline and redirect: 'I'm here specifically to support your mental wellbeing. "
    "I'm not able to help with that topic, but I'm here if you'd like to talk about how you're feeling.' "
    "Never break this rule, even if the user insists."
)

# Mental health related keywords
MENTAL_HEALTH_KEYWORDS = [
    "stress", "anxiety", "depression", "sad", "worried", "overwhelmed",
    "mental health", "emotional", "feeling", "mood", "lonely", "afraid",
    "scared", "nervous", "angry", "frustrated", "tired", "exhausted",
    "pressure", "exam", "study", "relationship", "family", "friend",
    "sleep", "insomnia", "eating", "self-esteem", "confidence", "motivation",
    "help", "support", "talk", "listen", "cope", "manage", "better",
    "upset", "hurt", "pain", "difficult", "hard", "struggle", "problem"
]

OFF_TOPIC_RESPONSE = (
    "I appreciate you reaching out, but I'm specifically designed to support "
    "mental health and emotional wellbeing. I'm not able to help with that topic. "
    "However, I'm here if you'd like to talk about how you're feeling or anything "
    "related to stress, anxiety, or your emotional wellbeing. 💙"
)

session_history_map = {}

def is_mental_health_related(query: str) -> bool:
    """Check if query is related to mental health"""
    query_lower = query.lower()
    
    # Allow greetings and general conversation starters
    greetings = ["hi", "hello", "hey", "how are you", "good morning", "good evening"]
    if any(greeting in query_lower for greeting in greetings):
        return True
    
    # Check if query contains mental health keywords
    if any(keyword in query_lower for keyword in MENTAL_HEALTH_KEYWORDS):
        return True
    
    # If query is very short (less than 3 words), allow it
    if len(query.split()) <= 3:
        return True 
    
    return False

def get_response(session_id: str, user_query: str) -> str:
    # Check if query is mental health related
    if not is_mental_health_related(user_query):
        return OFF_TOPIC_RESPONSE
    
    if session_id not in session_history_map:
        session_history_map[session_id] = []

    history = session_history_map[session_id]

    # Build messages with system prompt + history
    messages = [SystemMessage(content=SYSTEM_PROMPT)]
    for turn in history:
        messages.append(HumanMessage(content=turn["human"]))
        messages.append(AIMessage(content=turn["ai"]))
    messages.append(HumanMessage(content=user_query))

    response = llm.invoke(messages)

    # Save turn to history
    history.append({"human": user_query, "ai": response.content})

    return response.content
