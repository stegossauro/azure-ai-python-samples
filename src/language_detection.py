"""Detect the language of user-supplied text with Azure AI Language.

Demonstrates two ways to call the same service:
  * GetLanguageSDK  – via the azure-ai-textanalytics SDK
  * GetLanguageRest – via a raw REST call to the Text Analytics endpoint

Run:  python src/language_detection.py
"""

import os
import json
import http.client
from pathlib import Path

from dotenv import load_dotenv
from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential

# Load credentials from the project-root .env (one level up from src/).
load_dotenv(dotenv_path=Path(__file__).resolve().parent.parent / ".env")


def main():
    cog_endpoint = os.getenv("COG_SERVICE_ENDPOINT")
    cog_key = os.getenv("COG_SERVICE_KEY")

    if not cog_endpoint or not cog_key:
        print("Missing COG_SERVICE_ENDPOINT / COG_SERVICE_KEY. Copy .env.example to .env and fill them in.")
        return

    print("Type some text to detect its language, or 'quit' to exit.\n")
    while True:
        user_text = input("Enter text to analyze (or 'quit' to exit): ").strip()
        if user_text.lower() == "quit":
            break
        if not user_text:
            continue

        print(f"Analyzing: {user_text}")
        get_language_rest(cog_endpoint, cog_key, user_text)
        print("*" * 20)
        get_language_sdk(cog_endpoint, cog_key, user_text)


def get_language_sdk(endpoint, key, text):
    """Detect language using the Azure SDK."""
    client = TextAnalyticsClient(endpoint=endpoint, credential=AzureKeyCredential(key))
    for doc in client.detect_language(documents=[text]):
        lang = doc.primary_language
        print(f"[SDK]  Language: {lang.name} ({lang.iso6391_name}), "
              f"confidence: {lang.confidence_score}")


def get_language_rest(endpoint, key, text):
    """Detect language using a raw REST call to the Text Analytics API."""
    body = {"documents": [{"id": "1", "text": text}]}
    headers = {
        "Ocp-Apim-Subscription-Key": key,
        "Content-Type": "application/json",
    }
    host = endpoint.rstrip("/").replace("https://", "")
    conn = http.client.HTTPSConnection(host)
    try:
        conn.request(
            "POST",
            "/text/analytics/v3.1/languages",
            json.dumps(body).encode("utf-8"),
            headers,
        )
        response = conn.getresponse()
        data = response.read().decode("utf-8")

        if response.status == 200:
            results = json.loads(data)
            for doc in results.get("documents", []):
                name = doc.get("detectedLanguage", {}).get("name", "Unknown")
                print(f"[REST] Language: {name}")
        else:
            print(f"[REST] Error: {response.status} {response.reason}")
    except http.client.HTTPException as e:
        print(f"[REST] HTTP error: {e}")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
