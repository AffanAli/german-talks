import json

INPUT = "raw_wiktionary.json"
OUTPUT = "german_vocab.json"

# CEFR approximation by frequency & simplicity
ALLOWED_POS = {"noun", "verb", "adjective"}
LEVELS = ["A1", "A2", "B1", "B2"]

def guess_level(word):
    length = len(word)
    if length <= 5:
        return "A1"
    elif length <= 7:
        return "A2"
    elif length <= 10:
        return "B1"
    return "B2"

with open(INPUT, encoding="utf-8") as f:
    raw = json.load(f)

final = []
seen = set()
id_counter = 1

for entry in raw:
    word = entry.get("word")
    pos = entry.get("pos")
    translations = entry.get("translations", [])
    sounds = entry.get("sounds", [])

    if not word or pos not in ALLOWED_POS:
        continue

    if word.lower() in seen:
        continue

    english = [
        t["word"]
        for t in translations
        if t.get("lang") == "en"
    ]

    if not english:
        continue

    ipa = None
    for s in sounds:
        if s.get("ipa"):
            ipa = s["ipa"]
            break

    item = {
        "id": id_counter,
        "word": word,
        "level": guess_level(word),
        "pos": pos,
        "english": english[:3],
        "ipa": ipa
    }

    final.append(item)
    seen.add(word.lower())
    id_counter += 1

with open(OUTPUT, "w", encoding="utf-8") as f:
    json.dump(final, f, ensure_ascii=False, indent=2)

print(f"Saved {len(final)} vocabulary items")
