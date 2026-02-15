import json
import os

# INPUT: raw vocabulary JSON (from build_vocab.py)
INPUT_FILE = "german_vocab.json"

# OUTPUT folder for level-split JSONs
OUTPUT_FOLDER = "../data/vocab"
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# Levels we want to split
LEVELS = ["A1", "A2", "B1", "B2"]

# Load full vocab
with open(INPUT_FILE, "r", encoding="utf-8") as f:
    vocab = json.load(f)

# Initialize dictionary to hold level splits
level_dict = {level: [] for level in LEVELS}

# Split words by their 'level' field
for entry in vocab:
    level = entry.get("level")
    if level in LEVELS:
        level_dict[level].append(entry)

# Save each level to its own JSON
for level, words in level_dict.items():
    output_file = os.path.join(OUTPUT_FOLDER, f"german_vocab_{level}.json")
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(words, f, ensure_ascii=False, indent=2)
    print(f"Saved {len(words)} words to {output_file}")

print("✅ Vocabulary split by level completed!")
