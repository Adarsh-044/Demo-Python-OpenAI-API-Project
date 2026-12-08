# Groq API – First Project

Call LLMs directly from Python using Groq's free API.  
Groq is OpenAI-compatible, so the same patterns apply: `chat.completions.create()`, system messages, `temperature`, `max_tokens`, and interactive input.

---
Learning Source : https://roadmap.sh/projects/openai-api-python


## Project Structure

```
Skill/
├── .env          ← API key (never commit this)
├── open_api.py   ← main script
└── Readme.md
```

---

## Setup

### 1. Get a free Groq API key

1. Go to [console.groq.com](https://console.groq.com)
2. Sign up for free
3. Navigate to **API Keys** and create a new key

### 2. Add the key to `.env`

```
GROQ_API_KEY=gsk_...your-key-here...
```

### 3. Install dependencies

```bash
pip3 install groq python-dotenv
```

---

## Running the Script

```bash
python3 open_api.py
```

The script runs three demos automatically, then drops you into an interactive chat.

---

## What Each Section Does

### Client Setup

```python
from dotenv import load_dotenv
from groq import Groq

load_dotenv()    # loads GROQ_API_KEY from .env
client = Groq()  # picks up the key automatically
```

### Making an API Call

```python
response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user",   "content": "What is Python?"},
    ],
    temperature=0.7,
    max_tokens=512,
)
print(response.choices[0].message.content)
```

### Key Parameters

| Parameter | What it does |
|---|---|
| `model` | Which model to use (see available models below) |
| `system message` | Sets the model's persona and behaviour for the entire conversation |
| `temperature` | `0` = focused/deterministic · `1–2` = creative/random |
| `max_tokens` | Hard cap on total tokens (reasoning + reply). Keep ≥ 80 to ensure visible output |

### Note on max_tokens

`openai/gpt-oss-120b` is a reasoning model. Before producing a visible reply, it uses roughly 15–35 tokens internally for a reasoning chain. If `max_tokens` is set too low (e.g. 10–50), those tokens get consumed entirely by reasoning and the visible response is empty. The safe minimum is **80 tokens** for a short answer, **150+** for anything longer.

### Temperature Comparison

Demo 2 sends the same prompt at three temperatures:

| Temperature | Behaviour |
|---|---|
| `0.0` | Same answer every run — deterministic |
| `0.7` | Balanced — default for most tasks |
| `1.5` | More varied and creative |

### Interactive Mode

After the demos, the script prompts you for a system message and then lets you chat freely. Type `quit` to exit.

---

## Available Models on This Account

| Model | Best for |
|---|---|
| `openai/gpt-oss-120b` | General use, strong reasoning (default) |
| `openai/gpt-oss-20b` | Faster, lighter tasks |
| `qwen/qwen3.8-27b` | Multilingual, instruction following |

Switch models by passing the `model` argument to `chat()`.

---

## Notes

- Add `.env` to `.gitignore` before pushing to any repository.
- Groq's free tier has rate limits (requests per minute), sufficient for learning and development.
- The response object shape is identical to OpenAI's — `response.choices[0].message.content`.
