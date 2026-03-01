# 🚀 Getting Started with ScienceOS

Welcome! You're about to build something that could genuinely accelerate scientific discovery. Let's get you up and running.

## ⚡ Quick Start (5 Minutes)

### Option 1: Automated Setup (Recommended)

```bash
# Run the setup script
python setup.py
```

This will:
- Check prerequisites
- Create virtual environment
- Install all dependencies
- Create configuration files
- Set up data directories

### Option 2: Manual Setup

See [QUICKSTART.md](QUICKSTART.md) for detailed manual setup instructions.

## 📋 Prerequisites

Before you start, make sure you have:

- ✅ **Python 3.13+** ([Download](https://www.python.org/downloads/))
- ✅ **Node.js 18+** ([Download](https://nodejs.org/))
- ✅ **OpenAI API Key** ([Get one](https://platform.openai.com/api-keys))
- ✅ **Git** (for version control)
- ✅ **Code Editor** (VS Code recommended)

## 🎯 What You're Building

ScienceOS is an AI-powered platform that:

1. **Searches** millions of scientific papers semantically
2. **Generates** novel, testable research hypotheses
3. **Designs** optimal experiments using Bayesian methods
4. **Explains** complex research through conversational AI

Think of it as "GitHub Copilot meets Wolfram Alpha for scientific research."

## 🏗️ Project Structure

```
science-os/
├── backend/          # Python FastAPI server
│   ├── api/          # REST endpoints
│   ├── engines/      # AI engines (LLM, Vector DB)
│   ├── services/     # Business logic
│   └── models/       # Data models
├── frontend/         # React TypeScript app
│   ├── src/
│   │   ├── pages/    # Main pages
│   │   └── components/
└── data/             # Local database storage
```

## 🔑 Configuration

### 1. Get Your OpenAI API Key

1. Go to https://platform.openai.com/api-keys
2. Create a new API key
3. Copy it (you won't see it again!)

### 2. Configure Backend

Edit `backend/.env`:

```env
# Required
OPENAI_API_KEY=sk-your-key-here

# Optional (defaults are fine for development)
LLM_MODEL=gpt-4o-mini
EMBEDDING_MODEL=text-embedding-3-small
```

### 3. Start the Application

**Terminal 1 - Backend:**
```bash
cd backend
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

python main.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

### 4. Open Your Browser

Navigate to: http://localhost:5173

You should see the ScienceOS homepage!

## 🎓 Your First Research Session

### Step 1: Ingest Papers

Let's add some papers about machine learning:

```bash
curl -X POST "http://localhost:8000/api/literature/ingest/arxiv" \
  -H "Content-Type: application/json" \
  -d '{"query": "machine learning protein folding", "max_results": 20}'
```

This will take 1-2 minutes. Watch the backend logs to see progress.

### Step 2: Search Papers

1. Go to the **Search** page
2. Enter: "deep learning for protein structure prediction"
3. Click Search
4. Browse the results!

### Step 3: Generate Hypotheses

1. Go to the **Hypothesis** page
2. Enter a research question:
   ```
   Why do some protein folding algorithms work better than others?
   ```
3. Click "Generate Hypotheses"
4. Review the AI-generated hypotheses with scores!

### Step 4: Chat with AI

1. Go to the **Chat** page
2. Ask: "What are the latest approaches to protein folding?"
3. Follow up: "What research gaps exist?"
4. Ask: "Generate a hypothesis for the most promising gap"

## 📚 Learn More

### Documentation
- **[README.md](README.md)** - Project overview
- **[PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md)** - Detailed architecture
- **[ROADMAP.md](ROADMAP.md)** - Development roadmap
- **[QUICKSTART.md](QUICKSTART.md)** - Detailed setup guide

### API Documentation
Once the backend is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Example Use Cases

#### Drug Discovery
```
Research Question: "Why do some cancer drugs fail in clinical trials?"
→ Generate hypotheses about drug resistance mechanisms
→ Design experiments to test top hypotheses
```

#### Climate Science
```
Research Question: "How can we improve climate model predictions?"
→ Identify gaps in current models
→ Generate hypotheses about missing factors
→ Suggest validation experiments
```

#### Materials Science
```
Research Question: "What makes some battery materials more efficient?"
→ Analyze materials science literature
→ Generate hypotheses about material properties
→ Design synthesis experiments
```

## 🛠️ Development Tips

### Hot Reload
Both backend and frontend automatically reload when you edit files. Just save and refresh!

### Debugging

**Backend logs:**
```bash
# Check logs/scienceos.log
tail -f backend/logs/scienceos.log
```

**Frontend console:**
Open browser DevTools (F12) → Console tab

### Testing API Endpoints

Use the interactive API docs at http://localhost:8000/docs

Or use curl:
```bash
# Health check
curl http://localhost:8000/api/health

# Search papers
curl -X POST http://localhost:8000/api/literature/search \
  -H "Content-Type: application/json" \
  -d '{"query": "neural networks", "max_results": 5}'
```

### Database Inspection

```python
# Check what's in ChromaDB
import chromadb

client = chromadb.PersistentClient(path="./backend/data/chroma")
collection = client.get_collection("scientific_papers")
print(f"Total papers: {collection.count()}")
```

## 🐛 Troubleshooting

### "Module not found" errors
```bash
# Backend
cd backend
pip install -r requirements.txt

# Frontend
cd frontend
npm install
```

### "Port already in use"
```bash
# Find and kill process on port 8000 (backend)
# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Mac/Linux:
lsof -ti:8000 | xargs kill -9
```

### "OpenAI API error"
- Check your API key in `backend/.env`
- Verify you have credits: https://platform.openai.com/usage
- Make sure there are no extra spaces in the `.env` file

### "No papers found"
- First ingest papers using the `/ingest/arxiv` endpoint
- Check backend logs for errors
- Verify `backend/data/chroma/` directory exists

## 🎯 Next Steps

### Immediate
1. ✅ Get the app running
2. ✅ Ingest 20-50 papers in your domain
3. ✅ Try searching and generating hypotheses
4. ✅ Explore the chat interface

### This Week
1. [ ] Ingest 100+ papers in your research area
2. [ ] Generate hypotheses for real research questions
3. [ ] Customize the system for your domain
4. [ ] Share with colleagues for feedback

### This Month
1. [ ] Build a knowledge base of 1,000+ papers
2. [ ] Use generated hypotheses in actual research
3. [ ] Contribute improvements to the codebase
4. [ ] Help shape the roadmap

## 🤝 Get Help

### Resources
- **Documentation**: See docs in this repo
- **API Docs**: http://localhost:8000/docs
- **Issues**: Open a GitHub issue
- **Discussions**: GitHub Discussions (coming soon)

### Common Questions

**Q: How much does it cost to run?**
A: Mainly OpenAI API costs. Expect $5-20/month for moderate use.

**Q: Can I use a different LLM?**
A: Yes! The LLM engine is modular. You can swap in Claude, Llama, etc.

**Q: Is my data private?**
A: Yes! Everything runs locally. Only API calls go to OpenAI.

**Q: Can I add my own papers?**
A: Yes! We'll add PDF upload soon. For now, use ArXiv ingestion.

**Q: How accurate are the hypotheses?**
A: They're AI-generated starting points, not proven facts. Always validate with domain expertise.

## 🌟 Make It Your Own

### Customize for Your Domain

1. **Add domain-specific papers**
   ```bash
   # Example: Oncology
   curl -X POST "http://localhost:8000/api/literature/ingest/arxiv" \
     -d '{"query": "cancer immunotherapy", "max_results": 100}'
   ```

2. **Adjust LLM parameters** in `backend/.env`:
   ```env
   LLM_TEMPERATURE=0.3  # Lower = more focused
   LLM_MODEL=gpt-4o     # Better quality, higher cost
   ```

3. **Customize prompts** in `backend/services/`:
   - Edit hypothesis generation prompts
   - Adjust scoring criteria
   - Add domain-specific instructions

### Extend the System

- Add new data sources (PubMed, bioRxiv)
- Implement custom scoring algorithms
- Build domain-specific visualizations
- Create specialized AI agents

## 🎉 You're Ready!

You now have a working AI-powered research assistant. Start exploring, generate hypotheses, and accelerate your research!

Remember: This is an MVP. It will improve rapidly. Your feedback is invaluable!

---

**Questions?** Check the docs or open an issue.

**Excited?** Star the repo and share with colleagues!

**Want to contribute?** See CONTRIBUTING.md (coming soon).

Let's accelerate scientific discovery together! 🚀🔬
