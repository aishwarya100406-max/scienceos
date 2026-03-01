# 📚 ScienceOS Documentation Index

Welcome to ScienceOS! This index will help you find exactly what you need.

## 🚀 Getting Started

**New to ScienceOS? Start here:**

1. **[GETTING_STARTED.md](GETTING_STARTED.md)** ⭐ START HERE
   - Quick 5-minute setup
   - Your first research session
   - Common troubleshooting

2. **[QUICKSTART.md](QUICKSTART.md)**
   - Detailed setup instructions
   - Configuration guide
   - Testing the system

3. **[README.md](README.md)**
   - Project overview
   - Key features
   - Architecture diagram

## 📖 Understanding the System

**Learn how ScienceOS works:**

4. **[PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md)**
   - Detailed architecture
   - Component breakdown
   - Data flow diagrams
   - Technology stack

5. **[ROADMAP.md](ROADMAP.md)**
   - Development phases
   - Feature timeline
   - Future enhancements
   - Success metrics

## 🎯 By Use Case

### I want to...

#### Search Scientific Literature
- **Start**: [GETTING_STARTED.md](GETTING_STARTED.md#step-2-search-papers)
- **API**: http://localhost:8000/docs → `/api/literature/search`
- **Code**: `backend/services/literature_service.py`

#### Generate Research Hypotheses
- **Start**: [GETTING_STARTED.md](GETTING_STARTED.md#step-3-generate-hypotheses)
- **API**: http://localhost:8000/docs → `/api/hypothesis/generate`
- **Code**: `backend/services/hypothesis_service.py`

#### Chat with AI Assistant
- **Start**: [GETTING_STARTED.md](GETTING_STARTED.md#step-4-chat-with-ai)
- **API**: http://localhost:8000/docs → `/api/chat/message`
- **Code**: `backend/services/chat_service.py`

#### Ingest Papers from ArXiv
- **Guide**: [QUICKSTART.md](QUICKSTART.md#ingest-more-papers)
- **API**: http://localhost:8000/docs → `/api/literature/ingest/arxiv`
- **Code**: `backend/services/literature_service.py`

#### Customize for My Domain
- **Guide**: [GETTING_STARTED.md](GETTING_STARTED.md#customize-for-your-domain)
- **Config**: `backend/.env`
- **Prompts**: `backend/services/`

#### Understand the Architecture
- **Overview**: [PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md#architecture)
- **Data Flow**: [PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md#data-flow)
- **Components**: [PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md#key-components)

#### Contribute to Development
- **Roadmap**: [ROADMAP.md](ROADMAP.md)
- **Next Steps**: [ROADMAP.md](ROADMAP.md#next-immediate-steps)
- **Code**: Browse `backend/` and `frontend/` directories

## 🔧 Technical Documentation

### Backend (Python/FastAPI)

**Core Files:**
- `backend/main.py` - Application entry point
- `backend/core/config.py` - Configuration management
- `backend/requirements.txt` - Python dependencies

**API Routes:**
- `backend/api/routes/literature.py` - Paper search & ingestion
- `backend/api/routes/hypothesis.py` - Hypothesis generation
- `backend/api/routes/chat.py` - Chat interface
- `backend/api/routes/health.py` - Health checks

**Services (Business Logic):**
- `backend/services/literature_service.py` - Literature operations
- `backend/services/hypothesis_service.py` - Hypothesis generation
- `backend/services/chat_service.py` - Chat functionality

**Engines (AI/ML):**
- `backend/engines/llm_engine.py` - LLM operations
- `backend/engines/vector_store.py` - Vector database

**Data Models:**
- `backend/models/paper.py` - Paper models
- `backend/models/hypothesis.py` - Hypothesis models

### Frontend (React/TypeScript)

**Core Files:**
- `frontend/src/App.tsx` - Root component
- `frontend/src/main.tsx` - Entry point
- `frontend/package.json` - Node dependencies

**Pages:**
- `frontend/src/pages/HomePage.tsx` - Landing page
- `frontend/src/pages/SearchPage.tsx` - Paper search
- `frontend/src/pages/HypothesisPage.tsx` - Hypothesis generation
- `frontend/src/pages/ChatPage.tsx` - Chat interface

**Components:**
- `frontend/src/components/Layout.tsx` - Main layout

**Configuration:**
- `frontend/vite.config.ts` - Vite configuration
- `frontend/tailwind.config.js` - Tailwind CSS
- `frontend/tsconfig.json` - TypeScript config

## 📊 Project Structure

```
science-os/
├── 📄 Documentation
│   ├── README.md              # Project overview
│   ├── GETTING_STARTED.md     # Quick start guide ⭐
│   ├── QUICKSTART.md          # Detailed setup
│   ├── PROJECT_OVERVIEW.md    # Architecture details
│   ├── ROADMAP.md             # Development roadmap
│   └── INDEX.md               # This file
│
├── 🐍 Backend (Python)
│   ├── api/                   # REST API endpoints
│   ├── core/                  # Configuration
│   ├── engines/               # AI engines
│   ├── models/                # Data models
│   ├── services/              # Business logic
│   ├── utils/                 # Utilities
│   ├── main.py                # Entry point
│   ├── requirements.txt       # Dependencies
│   └── .env.example           # Config template
│
├── ⚛️ Frontend (React)
│   ├── src/
│   │   ├── components/        # React components
│   │   ├── pages/             # Page components
│   │   ├── App.tsx            # Root component
│   │   └── main.tsx           # Entry point
│   ├── package.json           # Dependencies
│   └── vite.config.ts         # Vite config
│
├── 💾 Data
│   ├── chroma/                # Vector database
│   ├── scienceos.db           # SQLite database
│   └── logs/                  # Application logs
│
└── 🛠️ Tools
    ├── setup.py               # Automated setup
    └── .gitignore             # Git ignore rules
```

## 🎓 Learning Path

### Beginner (Day 1)
1. Read [GETTING_STARTED.md](GETTING_STARTED.md)
2. Run `python setup.py`
3. Complete "Your First Research Session"
4. Explore the web interface

### Intermediate (Week 1)
1. Read [PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md)
2. Ingest 100+ papers in your domain
3. Generate hypotheses for real questions
4. Customize prompts and settings

### Advanced (Month 1)
1. Read [ROADMAP.md](ROADMAP.md)
2. Understand the codebase
3. Implement a new feature
4. Contribute improvements

## 🔍 Quick Reference

### Common Commands

**Setup:**
```bash
python setup.py                    # Automated setup
```

**Backend:**
```bash
cd backend
source venv/bin/activate           # Activate venv (Mac/Linux)
venv\Scripts\activate              # Activate venv (Windows)
python main.py                     # Start server
```

**Frontend:**
```bash
cd frontend
npm install                        # Install dependencies
npm run dev                        # Start dev server
```

**Ingest Papers:**
```bash
curl -X POST "http://localhost:8000/api/literature/ingest/arxiv" \
  -H "Content-Type: application/json" \
  -d '{"query": "your topic", "max_results": 50}'
```

### Important URLs

- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **API Docs (Swagger)**: http://localhost:8000/docs
- **API Docs (ReDoc)**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/api/health

### Configuration Files

- **Backend Config**: `backend/.env`
- **Frontend Config**: `frontend/vite.config.ts`
- **Python Deps**: `backend/requirements.txt`
- **Node Deps**: `frontend/package.json`

## 🐛 Troubleshooting

**Problem?** Check these in order:

1. **[GETTING_STARTED.md](GETTING_STARTED.md#troubleshooting)** - Common issues
2. **[QUICKSTART.md](QUICKSTART.md#troubleshooting)** - Setup problems
3. **Backend logs**: `backend/logs/scienceos.log`
4. **Browser console**: F12 → Console tab
5. **API docs**: http://localhost:8000/docs - Test endpoints

## 📞 Getting Help

### Self-Service
1. Search this documentation
2. Check API docs: http://localhost:8000/docs
3. Review backend logs
4. Check browser console

### Community
- **GitHub Issues**: Report bugs
- **GitHub Discussions**: Ask questions (coming soon)
- **Documentation**: You're reading it!

## 🎯 Next Steps

**Choose your path:**

### I'm a Researcher
→ [GETTING_STARTED.md](GETTING_STARTED.md) → Start using ScienceOS

### I'm a Developer
→ [PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md) → Understand the architecture
→ [ROADMAP.md](ROADMAP.md) → See what to build next

### I'm a Contributor
→ [ROADMAP.md](ROADMAP.md) → Find tasks to work on
→ CONTRIBUTING.md (coming soon) → Learn the process

### I'm Curious
→ [README.md](README.md) → Learn what ScienceOS is
→ [PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md#why-scienceos-is-different) → See why it's unique

## 📚 Additional Resources

### External Documentation
- **FastAPI**: https://fastapi.tiangolo.com/
- **React**: https://react.dev/
- **OpenAI API**: https://platform.openai.com/docs
- **ChromaDB**: https://docs.trychroma.com/

### Research Papers
- Retrieval-Augmented Generation (RAG)
- Bayesian Optimization
- Causal Inference
- Knowledge Graphs

### Inspiration
- AlphaFold (protein folding)
- GitHub Copilot (code generation)
- Wolfram Alpha (computational knowledge)
- Semantic Scholar (paper search)

---

## 🎉 Ready to Start?

**New users**: [GETTING_STARTED.md](GETTING_STARTED.md) ⭐

**Developers**: [PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md)

**Contributors**: [ROADMAP.md](ROADMAP.md)

---

**Last Updated**: February 28, 2026

**Version**: 0.1.0 (MVP)

**Status**: Ready for beta testing! 🚀
