"""Analyze hotel reviews with Azure AI Language.

For each review in data/reviews/ this script reports:
  * detected language (and, optionally, an Italian translation)
  * overall sentiment
  * key phrases
  * recognized entities
  * linked entities (Wikipedia URLs)

Translation is optional: it runs only when TRANSLATOR_KEY is configured in .env,
otherwise that step is skipped gracefully.

Run:  python src/text_analysis.py
"""

import os
from pathlib import Path

from dotenv import load_dotenv
from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential

load_dotenv(dotenv_path=Path(__file__).resolve().parent.parent / ".env")

REVIEWS_DIR = Path(__file__).resolve().parent.parent / "data" / "reviews"


def build_translation_client():
    """Return a TextTranslationClient if Translator creds are set, else None."""
    key = os.getenv("TRANSLATOR_KEY")
    endpoint = os.getenv("TRANSLATOR_ENDPOINT")
    region = os.getenv("TRANSLATOR_REGION")
    if not key:
        return None
    try:
        from azure.ai.translation.text import TextTranslationClient
        return TextTranslationClient(
            endpoint=endpoint,
            credential=AzureKeyCredential(key),
            region=region,
        )
    except Exception as e:  # missing package or bad config: skip translation
        print(f"(Translation disabled: {e})")
        return None


def translate_to_italian(translation_client, text):
    """Translate text to Italian, returning the original text on any failure."""
    try:
        response = translation_client.translate(content=[text], to=["it"])
        return response[0].translations[0].text
    except Exception as e:
        print(f"(Translation failed, using original text: {e})")
        return text


def main():
    cog_endpoint = os.getenv("COG_SERVICE_ENDPOINT")
    cog_key = os.getenv("COG_SERVICE_KEY")

    if not cog_endpoint or not cog_key:
        print("Missing COG_SERVICE_ENDPOINT / COG_SERVICE_KEY. Copy .env.example to .env and fill them in.")
        return

    cog_client = TextAnalyticsClient(endpoint=cog_endpoint, credential=AzureKeyCredential(cog_key))
    translation_client = build_translation_client()

    if not REVIEWS_DIR.is_dir():
        print(f"Reviews folder not found: {REVIEWS_DIR}")
        return

    for review_path in sorted(REVIEWS_DIR.glob("*.txt")):
        print("\n-------------\n" + review_path.name)
        text = review_path.read_text(encoding="utf8")
        print("\n" + text)

        # Language detection (and optional translation to Italian)
        detected = cog_client.detect_language(documents=[text])[0]
        print(f"\nLanguage: {detected.primary_language.name}")

        if translation_client and detected.primary_language.iso6391_name != "it":
            text = translate_to_italian(translation_client, text)
            print("\nTesto tradotto: " + text)

        # Sentiment
        sentiment = cog_client.analyze_sentiment(documents=[text])[0]
        print(f"Sentiment: {sentiment.sentiment}")

        # Key phrases
        phrases = cog_client.extract_key_phrases(documents=[text])[0].key_phrases
        if phrases:
            print("\nKey phrases:")
            for phrase in phrases:
                print(f"  {phrase}")

        # Entities
        entities = cog_client.recognize_entities(documents=[text])[0].entities
        if entities:
            print("\nEntities:")
            for entity in entities:
                print(f"  {entity.text} ({entity.category})")

        # Linked entities
        linked = cog_client.recognize_linked_entities(documents=[text])[0].entities
        if linked:
            print("\nLinks:")
            for entity in linked:
                print(f"  {entity.name}: {entity.url}")


if __name__ == "__main__":
    main()
