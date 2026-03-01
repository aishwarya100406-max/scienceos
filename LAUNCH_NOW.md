# 🚀 Launch ScienceOS - Quick Start

## ⚠️ BEFORE YOU START
Make sure you have your OpenAI API key ready! Edit `backend/.env` and replace:
```
OPENAI_API_KEY=your_openai_api_key_here
```
with your actual key.

## 🎯 Launch Steps

### Step 1: Start Backend (Terminal 1)
```bash
cd backend
venv\Scripts\activate
python main.py
```

**Expected output:**
- ChromaDB telemetry warnings (ignore these - they're harmless)
- `INFO: Uvicorn running on http://127.0.0.1:8080`
- `INFO: Application startup complete`

### Step 2: Start Frontend (Terminal 2 - NEW TERMINAL)
```bash
cd frontend
npm run dev
```

**Expected output:**
- `VITE v5.x.x ready in xxx ms`
- `Local: http://localhost:5173/`

### Step 3: Open Browser
Navigate to: **http://localhost:5173**

## ✅ What You Should See
- Beautiful landing page with ScienceOS branding
- Navigation: Home, Search, Hypothesis, Chat
- All features ready to use!

## 🧪 Test the Platform

1. **Search Page**: Try searching for papers (e.g., "quantum computing")
2. **Hypothesis Page**: Generate research hypotheses
3. **Chat Page**: Ask scientific questions
4. **Ingest Papers**: Use the literature API to add papers to your knowledge base

## 🐛 Troubleshooting

### Port 8080 Still Blocked?
Try port 8888:
1. Edit `backend/.env`: Change `API_PORT=8080` to `API_PORT=8888`
2. Edit `frontend/vite.config.ts`: Change target to `http://127.0.0.1:8888`

### Missing OpenAI API Key?
You'll see errors when trying to use LLM features. Add your key to `backend/.env`

### Frontend Can't Connect?
Make sure backend is running first and showing "Uvicorn running" message

## 📚 Next Steps
- Read `GETTING_STARTED.md` for detailed usage
- Check `ARCHITECTURE.md` to understand the system
- See `ROADMAP.md` for future features

---
**Ready to discover new science!** 🔬✨
