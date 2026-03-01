# 🦙 Ollama Setup Guide - FREE Local AI

Ollama lets you run AI models locally for FREE! No API costs, works offline.

## Step 1: Install Ollama

### Windows:
1. Download from: https://ollama.com/download/windows
2. Run the installer
3. Ollama will start automatically

### Verify Installation:
```bash
ollama --version
```

## Step 2: Pull Required Models

Open a terminal and run:

```bash
# Pull the chat model (3.2GB)
ollama pull llama3.2

# Pull the embedding model (274MB)
ollama pull nomic-embed-text
```

This will download the models. First time takes a few minutes.

## Step 3: Verify Models Are Running

```bash
# Test chat model
ollama run llama3.2 "Hello, how are you?"

# List installed models
ollama list
```

## Step 4: Start ScienceOS

Your `.env` is already configured for Ollama! Just restart the backend:

```bash
cd backend
python main.py
```

## ✅ That's It!

ScienceOS will now use Ollama (FREE, local) instead of OpenAI.

## 📊 Model Options

You can use different models by changing `LLM_MODEL` in `.env`:

- `llama3.2` - Fast, good quality (3.2GB) ⭐ Recommended
- `llama3.2:1b` - Smaller, faster (1.3GB)
- `mistral` - Alternative model (4.1GB)
- `phi3` - Microsoft's model (2.3GB)

## 🔄 Switch Between Providers

Edit `backend/.env`:

```env
# Use Ollama (FREE, local)
LLM_PROVIDER=ollama

# Or use OpenAI (requires credits)
LLM_PROVIDER=openai

# Or use Groq (free tier)
LLM_PROVIDER=groq
```

## 🐛 Troubleshooting

### "Connection refused" error?
Make sure Ollama is running:
```bash
ollama serve
```

### Models not found?
Pull them again:
```bash
ollama pull llama3.2
ollama pull nomic-embed-text
```

### Slow responses?
Try a smaller model:
```bash
ollama pull llama3.2:1b
```
Then change `LLM_MODEL=llama3.2:1b` in `.env`

---
**Enjoy FREE AI-powered science! 🚀**
