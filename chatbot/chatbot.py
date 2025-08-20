import json
import random
from difflib import get_close_matches # A simple way to find close matches for learning

def load_knowledge_base(file_path: str) -> dict:
    with open("intent.json", 'r') as file:
        data = json.load(file)
    return data

def save_knowledge_base(file_path: str, data: dict):
    with open("intent.json", 'w') as file:
        json.dump(data, file, indent=2)

def find_best_match(user_question: str, intents: list) -> str | None:
    # This is a simplified example. For better accuracy, use NLP techniques.
    for intent in intents:
        for pattern in intent["patterns"]:
            if user_question.lower() == pattern.lower():
                return intent["tag"]
    return None

def get_response(tag: str, intents: list) -> str:
    for intent in intents:
        if intent["tag"] == tag:
            return random.choice(intent["responses"])
    return "I'm sorry, I don't know the answer to that." # Should not happen if tag is valid

def chat():
    knowledge_base = load_knowledge_base('intents.json')

    while True:
        user_input = input("You: ")
        if user_input.lower() == 'exit':
            break

        best_match_tag = find_best_match(user_input, knowledge_base["intents"])

        if best_match_tag:
            response = get_response(best_match_tag, knowledge_base["intents"])
            print(f"Bot: {response}")
        else:
            print("Bot: I don't know the answer to that. Can you teach me?")
            new_answer = input("Bot: What should I respond? (Type 'skip' to skip): ")
            if new_answer.lower() != 'skip':
                # Add the new question and answer to the knowledge base
                # You might want to ask for a "tag" too for better organization
                new_tag = input("Bot: What category does this question belong to (e.g., 'new_faq')? ")
                
                # Check if the tag already exists
                tag_exists = False
                for intent in knowledge_base["intents"]:
                    if intent["tag"] == new_tag:
                        intent["patterns"].append(user_input)
                        intent["responses"].append(new_answer)
                        tag_exists = True
                        break
                
                if not tag_exists:
                    knowledge_base["intents"].append({
                        "tag": new_tag,
                        "patterns": [user_input],
                        "responses": [new_answer]
                    })

                save_knowledge_base('intents.json', knowledge_base)
                print("Bot: Thank you! I've learned that.")

if __name__ == "__main__":
    chat()