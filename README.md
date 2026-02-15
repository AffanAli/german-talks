# German Language Tutor 🇩🇪

A Flutter-based German language learning app with flashcards and vocabulary organized by CEFR levels (A1-B2).

---

## Table of Contents

- [Project Overview](#project-overview)
- [Setup Instructions](#setup-instructions)
  - [Part 1: Vocabulary Data Generation (Python)](#part-1-vocabulary-data-generation-python)
  - [Part 2: iOS Development Setup (macOS only)](#part-2-ios-development-setup-macos-only)
  - [Part 3: Flutter App Setup](#part-3-flutter-app-setup)
- [Running the App](#running-the-app)
- [Project Structure](#project-structure)

---

## Project Overview

This project consists of two main components:

1. **Vocabulary Data Pipeline** (Python): Extracts German vocabulary from Wiktionary dumps and generates JSON files organized by CEFR levels.
2. **Flutter Mobile App**: A cross-platform mobile application for learning German vocabulary through interactive flashcards.

---

## Setup Instructions

### Part 1: Vocabulary Data Generation (Python)

#### Prerequisites

- macOS (ARM64 or Intel)
- Internet connection for downloading Wiktionary dump (~500-800MB)

#### Step 1: Install Miniconda (Python Environment Manager)

1. Create the miniconda directory:

   ```bash
   mkdir -p ~/miniconda3
   ```

2. Download Miniconda installer:

   ```bash
   curl https://repo.anaconda.com/miniconda/Miniconda3-latest-MacOSX-arm64.sh -o ~/miniconda3/miniconda.sh
   ```

3. Install Miniconda:

   ```bash
   bash ~/miniconda3/miniconda.sh -b -u -p ~/miniconda3
   ```

4. Clean up installer:

   ```bash
   rm ~/miniconda3/miniconda.sh
   ```

5. **Important:** Close and reopen your terminal application.

#### Step 2: Initialize Conda

1. Activate conda base environment:

   ```bash
   source ~/miniconda3/bin/activate
   ```

2. Initialize conda for all shells:

   ```bash
   conda init --all
   ```

3. **Important:** Close and reopen your terminal again for changes to take effect.

#### Step 3: Create Python Environment

Create a dedicated conda environment with Python 3.10:

```bash
conda create -n german_vocab python=3.10
```

Activate the environment:

```bash
conda activate german_vocab
```

#### Step 4: Install Python Dependencies

Navigate to the `scripts` folder

```bash
cd ./scripts
```

Install required packages:

```bash
pip install -r requirements.txt
```

#### Step 5: Generate Vocabulary Data

Run the Wiktionary pipeline script from `scripts` folder:

```bash
python wiktionary_pipeline.py
```

**Expected Duration:** 20-40 minutes

**What it does:**

- Downloads German Wiktionary dump (~500-800MB)
- Extracts German vocabulary entries
- Filters for nouns, verbs, and adjectives
- Generates 4 JSON files in `data/vocab/`:
  - `german_vocab_A1.json`
  - `german_vocab_A2.json`
  - `german_vocab_B1.json`
  - `german_vocab_B2.json`

**Progress tracking:** The script shows timestamps and progress updates during execution.

---

### Part 2: iOS Development Setup (macOS only)

**Note:** Skip this section if you're only developing for Android or web.

#### 2.1: Complete Xcode Installation

##### 1️⃣ Install Xcode

1. Open **App Store**
2. Search for **Xcode**
3. Click **Install** (this can take 30-60 minutes)
4. ⚠️ **Important:** Open Xcode at least once after installation to complete setup

##### 2️⃣ Select Xcode Developer Tools

Run the following command to set the active developer directory:

```bash
sudo xcode-select --switch /Applications/Xcode.app/Contents/Developer
```

Enter your Mac password when prompted.

##### 3️⃣ Finish Xcode Setup

Run the first launch command to:

- Accept the Xcode license
- Install iOS SDKs
- Configure iOS simulators

```bash
sudo xcodebuild -runFirstLaunch
```

⏳ This takes approximately 2-5 minutes.

##### 4️⃣ Verify Xcode Installation

Check that Xcode is properly installed:

```bash
xcodebuild -version
```

You should see output similar to:

```
Xcode 15.x
Build version xxxxx
```

#### 2.2: Install CocoaPods

CocoaPods is **required** for Flutter iOS apps to manage native dependencies.

##### 1️⃣ Install CocoaPods

```bash
sudo gem install cocoapods
```

If you encounter permission errors, use:

```bash
sudo gem install cocoapods --no-document
```

##### 2️⃣ Verify CocoaPods Installation

```bash
pod --version
```

You should see a version number (e.g., `1.15.2`).

---

### Part 3: Flutter App Setup

#### Prerequisites

- Flutter SDK installed ([Installation Guide](https://docs.flutter.dev/get-started/install))
- Completed Part 1 (Vocabulary Data Generation)
- For iOS: Completed Part 2 (iOS Development Setup)

#### Step 1: Navigate to Flutter App Directory

```bash
cd flutter_app
```

#### Step 2: Clean Previous Builds (if any)

```bash
flutter clean
```

#### Step 3: Install Flutter Dependencies

```bash
flutter pub get
```

#### Step 4: Install iOS Pods (iOS only)

If developing for iOS, install CocoaPods dependencies:

```bash
cd ios
pod install
cd ..
```

#### Step 5: Verify Setup

Check that Flutter can detect your devices:

```bash
flutter doctor
```

Resolve any issues reported by `flutter doctor` before proceeding.

---

## Running the App

### Run on iOS Simulator (macOS only)

1. Start the iOS Simulator:

   ```bash
   open -a Simulator
   ```

2. Run the app:
   ```bash
   flutter run
   ```

### Run on Android Emulator

1. Start an Android emulator from Android Studio or:

   ```bash
   flutter emulators --launch <emulator_id>
   ```

2. Run the app:
   ```bash
   flutter run
   ```

### Run on Physical Device

1. Connect your device via USB
2. Enable developer mode and USB debugging on the device
3. Run:
   ```bash
   flutter run
   ```

---

## Project Structure

```
german-learning-app/
├── README.md                      # This file
├── scripts/                       # Python scripts for vocabulary generation
│   ├── requirements.txt           # Python dependencies
│   ├── wiktionary_pipeline.py     # Main vocabulary extraction script
│   ├── build_vocab.py             # Alternative vocab builder
│   ├── extract_wiktionary.py      # Wiktionary extractor
│   ├── split_by_level.py          # Level splitter utility
│   └── notes.txt                  # Development notes
├── data/                          # Generated vocabulary data
│   └── vocab/                     # JSON vocabulary files by level
│       ├── german_vocab_A1.json
│       ├── german_vocab_A2.json
│       ├── german_vocab_B1.json
│       └── german_vocab_B2.json
└── flutter_app/                   # Flutter mobile application
    ├── lib/
    │   ├── main.dart              # App entry point
    │   ├── models/                # Data models
    │   │   └── vocab_word.dart
    │   ├── services/              # Business logic
    │   │   └── vocab_loader.dart
    │   └── widgets/               # UI components
    │       └── flash_card.dart
    ├── assets/                    # App assets (images, fonts, etc.)
    ├── ios/                       # iOS-specific code
    ├── android/                   # Android-specific code
    └── pubspec.yaml               # Flutter dependencies
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
