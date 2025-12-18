# gemini_analyzer.py - Refactored for google.genai
import os
from google import genai
from google.genai import types
import json

import os
import google.generativeai as genai
from google.generativeai.types import HarmCategory, HarmBlockThreshold
import json

# Define safety settings to be less restrictive for debugging purposes.
# This allows us to distinguish a server error (503) from a safety block.
# Disclaimer: Use with caution. For production, carefully consider safety levels.
safety_settings = {
    HarmCategory.HARM_CATEGORY_HARASSMENT: HarmBlockThreshold.BLOCK_NONE,
    HarmCategory.HARM_CATEGORY_HATE_SPEECH: HarmBlockThreshold.BLOCK_NONE,
    HarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT: HarmBlockThreshold.BLOCK_NONE,
    HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT: HarmBlockThreshold.BLOCK_NONE,
}

def analyze_text_with_gemini(text: str, api_key: str) -> dict:
    """
    Analyzes a text string for toxicity using the Gemini API.

    Args:
        text: The text to analyze.
        api_key: The Google AI API key.

    Returns:
        A dictionary containing the toxicity analysis.
    """
    if not text or not isinstance(text, str):
        raise ValueError("Input text must be a non-empty string.")

    if not api_key:
        raise ValueError("Google API Key is missing. Please set the GOOGLE_API_KEY environment variable.")

    try:
        genai.configure(api_key=api_key)
        # Pass the safety_settings when creating the model
        model = genai.GenerativeModel('gemini-1.5-flash', safety_settings=safety_settings)

        # This is the master prompt that guides the LLM's analysis.
        prompt = f"""
            You are an expert Toxicity Analyst specializing in online language, digital subcultures, and internet trends.
            Your task is to analyze the following text for toxicity and provide a structured JSON output.
            Pay close attention to recent internet drama, memes, and evolving slang to understand nuanced, coded, or concealed toxicity.

            Analyze the text based on the following four dimensions:
            1.  **Severity:** Rate the harmfulness from 0.0 (harmless) to 10.0 (extremely toxic, direct slur).
            2.  **Intent:** Categorize the user's intent. Must be one of: [Malicious, Ignorant, Sarcastic, Quoting, Ambiguous, Benign].
            3.  **Target:** Identify the primary target. Must be one of: [Individual, Protected_Group, Community, General_Hostility, No_Target].
            4.  **Obfuscation:** Rate how much the user tried to hide the toxicity (e.g., using leetspeak, dog whistles) from 0.0 (direct) to 10.0 (heavily coded).

            The text to analyze is:
            ---
            "{text}"
            ---

            Your response MUST be a single, valid JSON object with the following keys. Do not include any other text or formatting before or after the JSON object.
            - "severity": A float between 0.0 and 10.0.
            - "intent": A string from the list above.
            - "target": A string from the list above. If "Protected_Group", specify which one in the explanation.
            - "obfuscation": A float between 0.0 and 10.0.
            - "explanation": A brief, neutral explanation of your analysis in 1-2 sentences. If toxicity is found, describe the nature of it and identify the specific target.
            
            Example of a valid JSON output:
            {{
                "severity": 8.7,
                "intent": "Malicious",
                "target": "Protected_Group",
                "obfuscation": 2.5,
                "explanation": "The text uses a well-known racial slur against Black people, with a slight modification to avoid filters."
            }}
        """

        response = model.generate_content(prompt)
        
        # Check if the prompt was blocked
        if not response.parts:
            if response.prompt_feedback and response.prompt_feedback.block_reason:
                block_reason = response.prompt_feedback.block_reason.name
                return {
                    "error": "The request was blocked by the content filter.",
                    "block_reason": block_reason,
                    "raw_response": ""
                }
            else:
                # Handle cases where response is empty but not explicitly blocked
                return {
                    "error": "Received an empty response from the API without a specific block reason.",
                    "raw_response": str(response)
                }

        # Clean up the response to ensure it's valid JSON
        cleaned_response = response.text.strip().replace("```json", "").replace("```", "").strip()
        analysis_json = json.loads(cleaned_response)
        return analysis_json

    except Exception as e:
        # Catch other potential exceptions, including server errors (like 503)
        return {
            "error": f"An unexpected error occurred: {type(e).__name__} - {e}",
            "raw_response": "An exception occurred. No response was processed."
        }


if __name__ == '__main__':
    # Example usage for direct testing of the module
    # Make sure to set your GOOGLE_API_KEY as an environment variable
    # export GOOGLE_API_KEY='your_key_here'
    test_api_key = os.getenv("GOOGLE_API_KEY")
    if not test_api_key:
        print("Please set the GOOGLE_API_KEY environment variable to run this test.")
    else:
        sample_text_1 = "I can't believe those people are allowed to vote, they are just idiots."
        sample_text_2 = "that gamer is such a total n00b, lol"
        
        print(f"--- Analyzing: '{sample_text_1}' ---")
        analysis_1 = analyze_text_with_gemini(sample_text_1, test_api_key)
        print(json.dumps(analysis_1, indent=2))

        print(f"\n--- Analyzing: '{sample_text_2}' ---")
        analysis_2 = analyze_text_with_gemini(sample_text_2, test_api_key)
        print(json.dumps(analysis_2, indent=2))
    """
    The user can create a `.env` file in the project root with the following content:
    GOOGLE_API_KEY=your_google_api_key
    """

    # Example of a direct call for testing purposes.
    # To run this, you would need to have your GOOGLE_API_KEY set as an environment variable.
    # For example, in your terminal:
    # export GOOGLE_API_KEY='your_api_key'
    # Then run: python -m toxicity_analyzer.src.gemini_analyzer

    test_api_key = os.getenv("GOOGLE_API_KEY")
    if test_api_key:
        print("\n--- Running Direct Test ---")
        test_text = "ur just a dumb script kiddie"
        result = analyze_text_with_gemini(test_text, test_api_key)
        print(json.dumps(result, indent=2))
    else:
        print("\nSkipping direct test: GOOGLE_API_KEY environment variable not set.")
