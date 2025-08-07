import json
import os
from collections import defaultdict

# Path to memory file
MEMORY_FILE = "app/feedback_memory.json"

# Create the file if it doesn’t exist
if not os.path.exists(MEMORY_FILE):
    with open(MEMORY_FILE, "w") as f:
        json.dump({}, f)

# Load memory from file
def load_memory():
    with open(MEMORY_FILE, "r") as f:
        return json.load(f)

# Save memory to file
def save_memory(memory):
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=2)

# Update reward for tags based on feedback (+1 or -1)
def update_reward(text, tags, reward):
    memory = load_memory()
    text_hash = hash_text(text)
    if text_hash not in memory:
        memory[text_hash] = {}

    for tag in tags:
        current = memory[text_hash].get(tag, 0)
        memory[text_hash][tag] = current + reward
    save_memory(memory)


# Get top 3 tags based on stored rewards
import json
import os
import hashlib

MEMORY_FILE = "app/feedback_memory.json"

def hash_text(text):
    return hashlib.sha256(text.encode()).hexdigest()

def get_best_tags(text):
    if not os.path.exists(MEMORY_FILE):
        return []

    with open(MEMORY_FILE, "r", encoding="utf-8") as f:
        memory = json.load(f)

    text_hash = hash_text(text)
    if text_hash not in memory:
        return []

    # Combine tag reward + model confidence (if available)
    tag_rewards = memory[text_hash]
    combined_scores = {}
    for tag, reward in tag_rewards.items():
        # Optionally you can include a default confidence like 0.5 if needed
        combined_scores[tag] = reward  # currently just reward

    # Sort by score and return top 3
    sorted_tags = sorted(combined_scores.items(), key=lambda x: x[1], reverse=True)
    return [tag for tag, _ in sorted_tags[:3]]

def reset_memory():
    with open(MEMORY_FILE, "w") as f:
        json.dump({}, f)
