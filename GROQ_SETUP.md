# ⚡ Groq Setup Guide - FREE & SUPER FAST

Groq is FREE, cloud-based, and incredibly fast! No downloads needed.

## Why Groq?
- ✅ **100% FREE** tier with generous limits
- ✅ **No downloads** - cloud-based
- ✅ **Super fast** - fastest inference available
- ✅ **No credit card** required for free tier

## Step 1: Get Your FREE API Key (2 minutes)

1. Go to: **https://console.groq.com**
2. Sign up with Google/GitHub (free)
3. Go to **API Keys** section
4. Click **Create API Key**
5. Copy your key (starts with `gsk_...`)

## Step 2: Add Key to .env

Open `backend/.env` and replace:
```env
GROQ_API_KEY=your_groq_api_key_here
```

With your actual key:
```env
GROQ_API_KEY=gsk_your_actual_key_here
```

## Step 3: Restart Backend

```bash
cd backend
python main.py
```

## ✅ Done!

Your `.env` is already configured to use Groq. Just add the key and restart!

## 📊 Free Tier Limits

- **30 requests/minute** (plenty for development)
- **14,400 requests/day**
- No credit card required
- No expiration

## 🎯 Available Models

Your `.env` uses `llama-3.3-70b-versatile` (best quality). Other options:

- `llama-3.3-70b-versatile` - Best quality ⭐ (default)
- `llama-3.1-8b-instant` - Faster, smaller
- `mixtral-8x7b-32768` - Good for long context
- `gemma2-9b-it` - Google's model

Change in `.env`:
```env
LLM_MODEL=llama-3.1-8b-instant
```

## 🔄 Switch Providers Anytime

Edit `backend/.env`:

```env
# Use Groq (FREE, cloud, fast) ⭐ Recommended
LLM_PROVIDER=groq

# Or use Ollama (FREE, local, needs 3GB)
LLM_PROVIDER=ollama

# Or use OpenAI (requires credits)
LLM_PROVIDER=openai
```

## 🐛 Troubleshooting

### "Invalid API key" error?
- Make sure you copied the full key (starts with `gsk_`)
- No spaces before/after the key in `.env`

### Rate limit errors?
- Free tier: 30 requests/minute
- Wait a minute or upgrade to paid tier

### Still not working?
- Check your key at: https://console.groq.com/keys
- Make sure you restarted the backend after adding the key

---
**Enjoy blazing fast FREE AI! ⚡🚀**
