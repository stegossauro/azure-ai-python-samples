# azure-ai-python-samples

A small collection of Python samples for **Azure AI Services**, built while working
through the Microsoft **AI-102 (Azure AI Engineer)** material. Each sample is a single,
runnable script that demonstrates one capability.

## Features

| Script | What it does |
| --- | --- |
| [`src/language_detection.py`](src/language_detection.py) | Detects the language of text you type, shown two ways: via the **SDK** and via a raw **REST** call. |
| [`src/text_analysis.py`](src/text_analysis.py) | Analyzes the hotel reviews in [`data/reviews/`](data/reviews/): language detection, optional translation to Italian, sentiment, key phrases, entities, and linked entities. |
| [`src/openai_chat.py`](src/openai_chat.py) | Sends a prompt to an **Azure OpenAI / Azure AI Foundry** deployment and prints the reply. |

## Prerequisites

- An **Azure subscription** ([free trial](https://azure.microsoft.com)).
- An **Azure AI Language** resource (for language detection & text analysis).
- An **Azure OpenAI / Azure AI Foundry** deployment (for the chat sample).
- *(Optional)* an **Azure AI Translator** resource to enable the translation step.
- Python 3.9+.

## Setup

```bash
# 1. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure credentials
cp .env.example .env              # then edit .env with your own keys/endpoints
```

## Usage

```bash
python src/language_detection.py
python src/text_analysis.py
python src/openai_chat.py "Where is Milan?"
```

## Project structure

```
.
├── src/                  # the samples
│   ├── language_detection.py
│   ├── text_analysis.py
│   └── openai_chat.py
├── data/reviews/         # sample hotel reviews used by text_analysis.py
├── docs/                 # lab background / instructions
├── .env.example          # template for your credentials
├── requirements.txt
└── LICENSE
```

## Security

- **Never commit `.env`.** It holds real keys and is gitignored; only `.env.example`
  (placeholders) is tracked.
- The keys used during development have been exposed in plaintext locally — **rotate
  them in the Azure portal** before relying on this repo publicly.
- The scripts use standard TLS verification. If you hit SSL/certificate errors locally,
  fix the certificate setup (e.g. install root certificates) rather than disabling
  verification.

## Acknowledgements

These samples were built while working through Microsoft Learning's **AI-102 (Azure AI
Engineer)** labs.

## License

Original code in this repository is released under the [MIT License](LICENSE).
