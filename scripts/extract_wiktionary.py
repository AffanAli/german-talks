import json
from wiktextract import WiktionaryExtractor
from wikitextprocessor import Wtp

DUMP_FILE = "dewiktionary.xml.bz2"
OUTPUT_FILE = "raw_wiktionary.json"

wtp = Wtp(lang_code="de")
extractor = WiktionaryExtractor(
    wtp,
    capture_language_codes={"de"},
    capture_translations=True,
    capture_pronunciation=True
)

entries = []

def process_entry(data):
    entries.append(data)

extractor.process_dump(
    DUMP_FILE,
    entry_callback=process_entry
)

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(entries, f, ensure_ascii=False, indent=2)

print(f"Extracted {len(entries)} entries")
