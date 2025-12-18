# Toxicity Vector Analyzer

This is a command-line interface (CLI) tool designed to analyze text for toxicity using a multi-dimensional approach. It leverages a combination of Sentence-BERT for mathematical sentence embeddings and the Gemini API for sophisticated, context-aware analysis, including awareness of recent internet trends and drama.

The tool provides a "vector score" for toxicity, breaking it down along four key dimensions:
- **Severity:** How aggressive or harmful the language is (0.0-10.0).
- **Intent:** The user's likely purpose (e.g., Malicious, Sarcastic, Ignorant).
- **Target:** The subject of the toxicity (e.g., Individual, Protected_Group).
- **Obfuscation:** How much the user attempted to hide the toxic language (0.0-10.0).

It also returns a natural language `explanation` for its analysis.

## Project Setup

Follow these steps to get the analyzer running on your local machine.

### 1. Prerequisites
- Python 3.11+
- `pip` and `venv` for package management

### 2. Installation
First, clone the repository or ensure all the project files are located within the `toxicity_analyzer` directory.

Navigate into the project directory:
```bash
cd toxicity_analyzer
```

Create a Python virtual environment. This isolates the project's dependencies from your system's Python.
```bash
# For macOS/Linux
python3 -m venv venv
source venv/bin/activate

# For Windows
python -m venv venv
.\venv\Scripts\activate
```

### 3. Install Dependencies
Install all the required Python libraries using the `requirements.txt` file.
```bash
pip install -r requirements.txt
```
This will install `typer`, `google-generativeai`, `sentence-transformers`, and other necessary packages. On the first run, `sentence-transformers` will download the required embedding model.

### 4. Configure API Key
The tool requires a Google AI API key to use Gemini.

1.  Copy the `.env.example` file to a new file named `.env`:
    ```bash
    cp .env.example .env  # macOS/Linux
    copy .env.example .env  # Windows
    ```
2.  Open the `.env` file in a text editor and replace `'your_google_ai_api_key_here'` with your actual Google AI API key.
    ```
    GOOGLE_API_KEY='xxxxxxxxxxxxxxxxxxxxxxx'
    ```

## How to Use

The tool is run from the command line using `main.py`.

### Basic Analysis
To analyze a piece of text, provide it as an argument to the `analyze` command. Make sure to use quotes if the text contains spaces or special characters.

```bash
python main.py "some text you want to analyze"
```

**Example:**
```bash
python main.py "You're just a filthy script kiddie who knows nothing."
```

### Displaying the Embedding Vector
To see the underlying mathematical representation (the Sentence-BERT embedding) of the text, use the `--show-embedding` or `-e` flag.

```bash
python main.py "This is some perfectly normal text." --show-embedding
```

### Example Output
A typical analysis will produce a formatted JSON output like this:

```
$ python main.py "those people are just the worst"

Analyzing text: 'those people are just the worst'
 ✔ Analyzing with Gemini...
 ✔ Generating BERT embedding...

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
