import os
import sys
import json
import urllib.request
from io import StringIO
from contextlib import redirect_stdout
from datetime import datetime
from wiktextract import WiktionaryConfig, parse_wiktionary
from wikitextprocessor import Wtp

# -----------------------
# CONFIG
# -----------------------
DUMP_URL = "https://dumps.wikimedia.org/dewiktionary/latest/dewiktionary-latest-pages-articles.xml.bz2"
DUMP_FILE = "dewiktionary.xml.bz2"
OUTPUT_FOLDER = "../data/vocab"
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

LEVELS = ["A1", "A2", "B1", "B2"]
ALLOWED_POS = {"noun", "verb", "adjective"}

# -----------------------
# START TIMESTAMP
# -----------------------
start_time = datetime.now()
print("=" * 60)
print(f"🚀 SCRIPT STARTED: {start_time.strftime('%Y-%m-%d %H:%M:%S')}")
print("=" * 60)

# -----------------------
# STEP 1: Download Wiktionary dump if missing
# -----------------------
step1_start = datetime.now()
print(f"\n[{step1_start.strftime('%H:%M:%S')}] STEP 1: Checking for Wiktionary dump...")

if not os.path.exists(DUMP_FILE):
    print("Downloading German Wiktionary dump...")
    print(f"URL: {DUMP_URL}")
    print("This is a large file (~500-800MB) and may take 5-15 minutes...")
    
    # Download with progress reporting
    def download_progress(block_num, block_size, total_size):
        downloaded = block_num * block_size
        if total_size > 0:
            percent = min(100, downloaded * 100 / total_size)
            downloaded_mb = downloaded / (1024 * 1024)
            total_mb = total_size / (1024 * 1024)
            sys.stderr.write(f"\r  Downloaded: {downloaded_mb:.1f}MB / {total_mb:.1f}MB ({percent:.1f}%)")
            sys.stderr.flush()
    
    urllib.request.urlretrieve(DUMP_URL, DUMP_FILE, reporthook=download_progress)
    download_end = datetime.now()
    download_duration = (download_end - step1_start).total_seconds()
    print(f"\n✓ Download complete! (took {download_duration/60:.1f} minutes)")
else:
    print(f"✓ Dump file already exists: {DUMP_FILE}")

step1_end = datetime.now()
print(f"[{step1_end.strftime('%H:%M:%S')}] Step 1 completed in {(step1_end - step1_start).total_seconds():.1f} seconds")

# -----------------------
# STEP 2: Extract German entries
# -----------------------
step2_start = datetime.now()
print(f"\n[{step2_start.strftime('%H:%M:%S')}] STEP 2: Extracting German entries...")
print("(This may take 10-30 minutes. Progress updates every 1000 entries...)")

# Configure extraction to capture German entries
config = WiktionaryConfig(
    capture_languages=None,  # Capture all languages from German Wiktionary
    capture_translations=True,
    capture_pronunciation=True,
    capture_linkages=True,
    capture_examples=True,
)

# Create wiki-text processor context (quiet mode to suppress debug messages)
ctx = Wtp(quiet=True)

# Collect entries in memory
entries = []
entry_count = 0

def word_callback(data):
    """Callback function that gets called for each word entry."""
    global entry_count
    # Filter for German language entries
    if data.get("lang") == "German":
        entries.append(data)
        entry_count += 1
        # Print progress every 1000 entries (write directly to stderr to bypass redirect)
        if entry_count % 1000 == 0:
            sys.stderr.write(f"  Extracted {entry_count} German entries so far...\n")
            sys.stderr.flush()

# Parse the Wiktionary dump (redirect stdout to suppress debug messages)
print("Starting extraction (debug messages suppressed)...")
sys.stdout.flush()

# Redirect stdout to suppress UNSUPPORTED messages
with redirect_stdout(StringIO()):
    parse_wiktionary(
        ctx,
        DUMP_FILE,
        config,
        word_callback,
        capture_cb=None,
        phase1_only=False,
    )


step2_end = datetime.now()
step2_duration = (step2_end - step2_start).total_seconds()
print(f"\n[{step2_end.strftime('%H:%M:%S')}] ✓ Extracted {len(entries)} raw German entries")
print(f"Step 2 completed in {step2_duration/60:.1f} minutes")

# -----------------------
# STEP 3: Normalize vocabulary
# -----------------------
step3_start = datetime.now()
print(f"\n[{step3_start.strftime('%H:%M:%S')}] STEP 3: Normalizing vocabulary...")

def guess_level(word: str) -> str:
    """Simple CEFR heuristic by word length."""
    length = len(word)
    if length <= 5:
        return "A1"
    elif length <= 7:
        return "A2"
    elif length <= 10:
        return "B1"
    return "B2"

final_vocab = []
seen = set()
id_counter = 1

for entry in entries:
    word = entry.get("word")
    pos = entry.get("pos")
    
    if not word or pos not in ALLOWED_POS:
        continue
    
    if word.lower() in seen:
        continue
    
    # Extract English translations from senses
    english = []
    for sense in entry.get("senses", []):
        # Get glosses (definitions) as English translations
        glosses = sense.get("glosses", [])
        english.extend(glosses)
        
        # Check sense-level translations
        for trans in sense.get("translations", []):
            if trans.get("lang") == "English":
                english.append(trans.get("word", ""))
    
    # Also check top-level translations
    for trans in entry.get("translations", []):
        if trans.get("lang") == "English":
            english.append(trans.get("word", ""))
    
    # Remove empty strings and get unique values
    english = list(set([e.strip() for e in english if e and e.strip()]))
    
    if not english:
        continue
    
    # Extract IPA pronunciation
    ipa = None
    for sound in entry.get("sounds", []):
        if sound.get("ipa"):
            ipa = sound["ipa"]
            break
    
    item = {
        "id": id_counter,
        "word": word,
        "level": guess_level(word),
        "pos": pos,
        "english": english[:3],  # Limit to first 3 translations
        "ipa": ipa
    }
    
    final_vocab.append(item)
    seen.add(word.lower())
    id_counter += 1

step3_end = datetime.now()
print(f"[{step3_end.strftime('%H:%M:%S')}] ✓ Normalized {len(final_vocab)} vocabulary items")
print(f"Step 3 completed in {(step3_end - step3_start).total_seconds():.1f} seconds")

# -----------------------
# STEP 4: Split by level & save JSON
# -----------------------
step4_start = datetime.now()
print(f"\n[{step4_start.strftime('%H:%M:%S')}] STEP 4: Saving vocabulary files...")
for level in LEVELS:
    words = [w for w in final_vocab if w["level"] == level]
    output_file = os.path.join(OUTPUT_FOLDER, f"german_vocab_{level}.json")
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(words, f, ensure_ascii=False, indent=2)
    print(f"  ✓ Saved {len(words)} words to {output_file}")

step4_end = datetime.now()
print(f"[{step4_end.strftime('%H:%M:%S')}] Step 4 completed in {(step4_end - step4_start).total_seconds():.1f} seconds")

# -----------------------
# END TIMESTAMP & SUMMARY
# -----------------------
end_time = datetime.now()
total_duration = (end_time - start_time).total_seconds()

print("\n" + "=" * 60)
print("✅ ALL VOCABULARY FILES ARE READY FOR FLUTTER!")
print("=" * 60)
print(f"🏁 SCRIPT FINISHED: {end_time.strftime('%Y-%m-%d %H:%M:%S')}")
print(f"⏱️  TOTAL TIME: {total_duration/60:.1f} minutes ({total_duration:.0f} seconds)")
print("=" * 60)
