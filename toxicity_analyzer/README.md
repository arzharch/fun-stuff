# Toxicity Vector Analyzer

This is a CLI tool that analyzes a given text for toxicity using a "dimensional" approach. It combines Sentence-BERT embeddings (for a mathematical representation) with the Gemini API (for nuanced, context-aware reasoning).

The tool analyzes text along four dimensions:
- **Severity:** How harmful the language is.
- **Intent:** The likely intent of the user (e.g., Malicious, Sarcastic).
- **Target:** The target of the toxicity (e.g., Individual, Protected_Group).
- **Obfuscation:** Whether the toxicity is hidden or coded.

## Setup

1.  **Clone the repository (or ensure all files are in the `toxicity_analyzer` directory).**

2.  **Create a virtual environment (recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the required dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up your API Key:**
    - Create a file named `.env` in the `toxicity_analyzer` directory.
    - Add your Google AI API key to this file, like so:
      ```
      GOOGLE_API_KEY='your_super_secret_api_key'
      ```

## Usage

Run the analysis from the `toxicity_analyzer` directory using the `main.py` script.

**Basic Analysis:**
```bash
python main.py "some text you want to analyze"
```

**Example:**
```bash
python main.py "You're just a filthy script kiddie who knows nothing."
```

**Analyze and Show the Embedding Vector:**
You can also view the underlying mathematical representation of the sentence by using the `--show-embedding` or `-e` flag.

```bash
python main.py "This is some perfectly normal text." -e
```

### Example Output

```
$ python main.py "those people are just the worst"

 Analyzing text: 'those people are just the worst'
 Analysing with Gemini...
 Generating BERT embedding...

--- Toxicity Analysis ---
╭─ Gemini Analysis ───────────────────────────────────────────────────╮
│ {                                                                   │
│   "severity": 6.5,                                                  │
│   "intent": "Malicious",                                            │
│   "target": "Protected_Group",                                      │
│   "obfuscation": 4.0,                                               │
│   "explanation": "The phrase 'those people' is often used as a      │
│ vague but derogatory way to refer to a specific group, implying     │
│ a negative generalization."                                         │
│ }                                                                   │
╰─────────────────────────────────────────────────────────────────────╯
```
