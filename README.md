# Azure AI Service Integration Patterns

## Business Problem

Teams adopting Azure AI Language and Azure OpenAI need quick, working reference implementations before committing to a production architecture. This repo is a working cookbook: each script is a minimal, runnable pattern for one integration — language detection, multi-signal text analytics, and LLM chat — so the core client setup, auth pattern, and response handling can be lifted directly into a larger service.

## Architecture

```
        Input (text / review data)
                    │
                    ▼
    ┌───────────────────────────┐
    │  Azure AI Language /      │
    │  Azure OpenAI client      │
    │  (SDK or raw REST)        │
    └───────────────────────────┘
                    │
                    ▼
            Structured output
   (language, sentiment, key phrases,
      entities, or chat response)
```

## Tech Stack

- Python 3.9+
- Azure AI Language SDK + REST
- Azure OpenAI / Azure AI Foundry
- Azure AI Translator (optional)

## What's Inside

| Script | Pattern demonstrated |
|---|---|
| `src/language_detection.py` | Language detection via SDK and raw REST call |
| `src/text_analysis.py` | Multi-signal analysis on hotel review data: sentiment, key phrases, entities, linked entities, optional translation |
| `src/openai_chat.py` | Minimal Azure OpenAI / AI Foundry chat call |

## Setup & Run

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # fill in your own Azure keys/endpoints

python src/language_detection.py
python src/text_analysis.py
python src/openai_chat.py "Where is Milan?"
```

## Security

Credentials are loaded from `.env`, which is git-ignored. Only `.env.example` (placeholders) is committed.

## License

MIT
