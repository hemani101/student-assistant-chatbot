"""Student Assistant Chatbot

A simple rule-based chatbot for student support tasks such as greeting users,
remembering a name/module/deadline, answering basic study-related prompts, and
logging detected intents.
"""

import json
import random
import re
from pathlib import Path

import pandas as pd


STOPWORDS = {
    "a", "an", "the", "is", "am", "are", "was", "were", "be", "been", "being",
    "i", "me", "my", "you", "your", "yours", "we", "our", "ours", "they", "their",
    "to", "of", "in", "on", "at", "for", "from", "and", "or", "but", "with",
    "please", "can", "could", "would", "should", "tell",
}


def load_intents(filepath: str = "intents.json") -> dict:
    with open(filepath, "r", encoding="utf-8") as file:
        return json.load(file)


def simple_stem(word: str) -> str:
    for suffix in ("ing", "edly", "ed", "ly", "s"):
        if len(word) > 4 and word.endswith(suffix):
            return word[: -len(suffix)]
    return word


def preprocess_text(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^\w\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    tokens = text.split()
    tokens = [token for token in tokens if token not in STOPWORDS]
    tokens = [simple_stem(token) for token in tokens]
    return " ".join(tokens)


def match_intent(user_input: str, intents_data: dict):
    raw = user_input.strip()
    cleaned = preprocess_text(raw)

    best_intent = None
    best_match = None
    best_score = -1

    for intent in intents_data["intents"]:
        for pattern in intent["patterns"]:
            raw_match = re.search(pattern, raw)
            cleaned_match = re.search(pattern, cleaned)

            if raw_match or cleaned_match:
                match = raw_match if raw_match else cleaned_match
                score = len(match.group(0)) if match else 0
                if score > best_score:
                    best_score = score
                    best_intent = intent["intent"]
                    best_match = raw_match

    return best_intent, best_match


def generate_response(intent_name: str, intents_data: dict, memory: dict, match_obj=None) -> str:
    intent = next((item for item in intents_data["intents"] if item["intent"] == intent_name), None)
    if not intent:
        return "Sorry, I didn't understand that. Type 'help' to see what I can do."

    memory.setdefault("name", "there")

    if intent_name == "set_name" and match_obj:
        memory["name"] = match_obj.group(1)

    if intent_name == "set_module" and match_obj:
        for group in match_obj.groups():
            if group and re.fullmatch(r"CM\d{4}", group, flags=re.IGNORECASE):
                memory["module"] = group.upper()

    if intent_name == "set_deadline" and match_obj:
        module = match_obj.group(1).upper()
        deadline_text = match_obj.group(2).strip()
        memory["module"] = module
        memory["deadline"] = deadline_text

    template = random.choice(intent["responses"])
    return template.format(
        name=memory.get("name", "there"),
        module=memory.get("module", "your module"),
        deadline=memory.get("deadline", "not set"),
        day=memory.get("day", ""),
        time=memory.get("time", ""),
    )


def run_chatbot() -> pd.DataFrame:
    intents_path = Path(__file__).with_name("intents.json")
    intents_data = load_intents(str(intents_path))
    memory = {}
    chat_log = pd.DataFrame(columns=["user_input", "cleaned_input", "intent"])

    print(f"🤖 {intents_data.get('title', 'Student Assistant Chatbot')}")
    print("Type 'exit' or 'quit' to end. Type 'help' for options.\n")

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() in {"exit", "quit"}:
            print("Chatbot: Goodbye!")
            break

        intent_name, match_obj = match_intent(user_input, intents_data)
        cleaned = preprocess_text(user_input)
        chat_log.loc[len(chat_log)] = [user_input, cleaned, intent_name]

        if intent_name:
            response = generate_response(intent_name, intents_data, memory, match_obj)
            print("Chatbot:", response)
        else:
            print("Chatbot: Sorry, I didn't understand. Type 'help'.")

    return chat_log


if __name__ == "__main__":
    run_chatbot()
