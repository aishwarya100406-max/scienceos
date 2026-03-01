# ScienceOS - AI-Powered Research Assistant

An intelligent research platform that accelerates scientific discovery by ingesting academic papers from ArXiv, enabling semantic search through vector embeddings, generating research hypotheses using LLMs, and providing an interactive chat interface for literature exploration.

## 🚀 Live Demo

**Frontend Demo:** [https://scienceos-git-main-aishwarya100406-maxs-projects.vercel.app](https://scienceos-git-main-aishwarya100406-maxs-projects.vercel.app)

*Note: The live demo shows the frontend UI only. To experience full functionality (search, chat, hypothesis generation), please run the project locally following the instructions below.*

## ✨ Features

- **Smart Literature Search**: Semantic search across scientific papers using vector embeddings
- **AI-Powered Chat**: Ask questions and get intelligent answers from scientific literature
- **Hypothesis Generation**: Automatically generate research hypotheses from literature gaps
- **ArXiv Integration**: Ingest and index papers directly from ArXiv
- **Vector Database**: Efficient similarity search using ChromaDB
- **Modern UI**: Responsive React frontend with Tailwind CSS

## 🛠️ Tech Stack

**Backend:**
- Python 3.13
- FastAPI
- LangChain
- ChromaDB (Vector Database)
- Sentence Transformers
- OpenAI/Groq API
- SQLite

**Frontend:**
- React 18
- TypeScript
- Vite
- Tailwind CSS
- Lucide Icons

## 📋 Prerequisites

- Python 3.13+
- Node.js 18+
- Groq API Key (free at [console.groq.com](https://console.groq.com)) or OpenAI API Key

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/aishwarya100406-max/scienceos.git
cd scienceos
```

### 2. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create environment file
cp .env.example .env

# Edit .env and add your API key
# For Groq (FREE):
# GROQ_API_KEY=your_groq_api_key_here
# LLM_PROVIDER=groq

# Or for OpenAI:
# OPENAI_API_KEY=your_openai_api_key_here
# LLM_PROVIDER=openai
```

### 3. Run Backend

```bash
# Make sure you're in the backend directory with venv activated
python main.py
```

Backend will start at: **http://localhost:8000**

API Documentation: **http://localhost:8000/docs**

### 4. Frontend Setup (New Terminal)

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

Frontend will start at: **http://localhost:5173**

### 5. Test the Application

1. Open browser: **http://localhost:5173**
2. Try the Search page to search papers
3. Use Chat to ask questions
4. Generate hypotheses on the Hypothesis page

## 📚 Usage

### Ingest Papers from ArXiv

Use the API to ingest papers:

```bash
curl -X POST "http://localhost:8000/api/literature/ingest/arxiv" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "machine learning",
    "max_results": 10
  }'
```

### Search Papers

```bash
curl -X POST "http://localhost:8000/api/literature/search" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "neural networks",
    "max_results": 5
  }'
```

### Generate Hypotheses

```bash
curl -X POST "http://localhost:8000/api/hypothesis/generate" \
  -H "Content-Type: application/json" \
  -d '{
    "research_question": "How can we improve battery efficiency?",
    "num_hypotheses": 3
  }'
```

## 🔧 Configuration

### Backend Configuration (backend/.env)

```env
# API Keys
GROQ_API_KEY=your_groq_key_here
OPENAI_API_KEY=your_openai_key_here

# LLM Provider (groq, openai, or ollama)
LLM_PROVIDER=groq
LLM_MODEL=llama-3.3-70b-versatile

# Database
CHROMA_PERSIST_DIR=./data/chroma
DATABASE_URL=sqlite:///./data/scienceos.db

# API Settings
API_PORT=8000
CORS_ORIGINS=http://localhost:5173,http://localhost:3000
```

### Get Free API Keys

**Groq (Recommended - FREE & Fast):**
1. Go to [console.groq.com](https://console.groq.com)
2. Sign up with Google/GitHub
3. Create API Key
4. Copy key to `.env`

**OpenAI (Paid):**
1. Go to [platform.openai.com](https://platform.openai.com)
2. Create account and add credits
3. Generate API key
4. Copy key to `.env`

## 📁 Project Structure

```
scienceos/
├── backend/
│   ├── api/              # API routes
│   ├── core/             # Configuration
│   ├── engines/          # LLM and vector store
│   ├── models/           # Data models
│   ├── services/         # Business logic
│   ├── main.py           # FastAPI app
│   └── requirements.txt  # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── components/   # React components
│   │   ├── pages/        # Page components
│   │   └── main.tsx      # Entry point
│   ├── package.json      # Node dependencies
│   └── vite.config.ts    # Vite configuration
└── README.md
```

## 🐛 Troubleshooting

### Backend won't start

```bash
# Check Python version
python --version  # Should be 3.13+

# Reinstall dependencies
pip install --upgrade -r requirements.txt

# Check if port 8000 is available
# Windows: netstat -ano | findstr :8000
# Mac/Linux: lsof -i :8000
```

### Frontend won't start

```bash
# Check Node version
node --version  # Should be 18+

# Clear cache and reinstall
rm -rf node_modules package-lock.json
npm install
```

### API Key Errors

- Verify API key is correct in `.env`
- Ensure no extra spaces in `.env` file
- Check API key has credits (for OpenAI)
- For Groq, verify key starts with `gsk_`

### No Papers Found

- First ingest papers using `/api/literature/ingest/arxiv` endpoint
- Check backend logs for errors
- Verify ChromaDB directory exists: `backend/data/chroma/`

## 🎯 Features Roadmap

- [ ] User authentication
- [ ] Save search history
- [ ] Export research notes
- [ ] Multi-language support
- [ ] Advanced filtering
- [ ] Citation management
- [ ] Collaborative features

## 📄 License

MIT License - feel free to use this project for learning and portfolio purposes.

## 👤 Author

**Aishwarya**
- GitHub: [@aishwarya100406-max](https://github.com/aishwarya100406-max)
- Project: [ScienceOS](https://github.com/aishwarya100406-max/scienceos)

## 🙏 Acknowledgments

- ArXiv for providing open access to scientific papers
- Groq for free LLM API access
- LangChain for LLM orchestration framework
- ChromaDB for vector database

---

**⭐ If you find this project useful, please consider giving it a star!**
