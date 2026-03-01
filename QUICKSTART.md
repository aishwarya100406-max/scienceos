# ScienceOS - Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Prerequisites
- Python 3.13+
- Node.js 18+
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

### Step 1: Clone and Setup Backend

```bash
# Navigate to backend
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

# Create .env file
cp .env.example .env

# Edit .env and add your OpenAI API key
# OPENAI_API_KEY=your_key_here
```

### Step 2: Setup Frontend

```bash
# Open new terminal, navigate to frontend
cd frontend

# Install dependencies
npm install
```

### Step 3: Run the Application

**Terminal 1 - Backend:**
```bash
cd backend
# Make sure venv is activated
python main.py
```

Backend will start at: http://localhost:8000
API docs at: http://localhost:8000/docs

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

Frontend will start at: http://localhost:5173

### Step 4: Test the System

1. **Open browser**: http://localhost:5173

2. **Ingest some papers** (using API):
```bash
curl -X POST "http://localhost:8000/api/literature/ingest/arxiv" \
  -H "Content-Type: application/json" \
  -d '{"query": "machine learning protein folding", "max_results": 10}'
```

3. **Search for papers**: Go to Search page and try searching

4. **Generate hypotheses**: Go to Hypothesis page and ask a research question

5. **Chat with AI**: Go to Chat page and start a conversation

## 📚 Next Steps

### Ingest More Papers

Use the ArXiv ingestion endpoint to build your database:

```python
import requests

# Ingest papers on a topic
response = requests.post(
    "http://localhost:8000/api/literature/ingest/arxiv",
    json={
        "query": "quantum computing",
        "max_results": 100,
        "categories": ["quant-ph"]
    }
)
print(response.json())
```

### Example Research Workflows

**1. Literature Review:**
```
1. Ingest papers on your topic
2. Use Search to find relevant papers
3. Use Chat to ask questions about the literature
4. Generate hypotheses from gaps
```

**2. Hypothesis Generation:**
```
1. Go to Hypothesis page
2. Enter research question: "Why do some cancer drugs fail in clinical trials?"
3. Review generated hypotheses
4. Explore suggested experiments
```

**3. Interactive Research:**
```
1. Go to Chat page
2. Ask: "What are the latest approaches to Alzheimer's treatment?"
3. Follow up: "What research gaps exist in this area?"
4. Request: "Generate hypotheses for the most promising gap"
```

## 🔧 Configuration

### Backend Configuration (backend/.env)

```env
# Required
OPENAI_API_KEY=your_key_here

# Optional - Adjust as needed
LLM_MODEL=gpt-4o-mini          # or gpt-4o for better quality
LLM_TEMPERATURE=0.7            # 0.0-1.0, lower = more focused
EMBEDDING_MODEL=text-embedding-3-small

# Database
CHROMA_PERSIST_DIR=./data/chroma
DATABASE_URL=sqlite:///./data/scienceos.db

# API
API_PORT=8000
CORS_ORIGINS=http://localhost:5173,http://localhost:3000
```

### Frontend Configuration

The frontend proxies API requests to the backend automatically. No configuration needed!

## 📊 Data Storage

All data is stored locally:
- **Vector DB**: `backend/data/chroma/` - Paper embeddings
- **SQLite**: `backend/data/scienceos.db` - Metadata
- **Logs**: `backend/logs/` - Application logs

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

# Check if port 5173 is available
```

### OpenAI API errors
- Verify API key is correct in `.env`
- Check API key has credits: https://platform.openai.com/usage
- Ensure no extra spaces in `.env` file

### No papers found in search
- First ingest papers using the `/ingest/arxiv` endpoint
- Check backend logs for errors
- Verify ChromaDB is working: check `backend/data/chroma/` exists

## 🎯 Development Tips

### Hot Reload
Both backend and frontend support hot reload:
- Backend: Automatically reloads on file changes
- Frontend: Vite hot module replacement

### API Documentation
Interactive API docs available at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Testing API Endpoints

```bash
# Health check
curl http://localhost:8000/api/health

# Search papers
curl -X POST http://localhost:8000/api/literature/search \
  -H "Content-Type: application/json" \
  -d '{"query": "neural networks", "max_results": 5}'

# Generate hypotheses
curl -X POST http://localhost:8000/api/hypothesis/generate \
  -H "Content-Type: application/json" \
  -d '{"research_question": "How can we improve battery efficiency?", "num_hypotheses": 3}'
```

### Database Inspection

```python
# Python script to inspect ChromaDB
import chromadb

client = chromadb.PersistentClient(path="./data/chroma")
collection = client.get_collection("scientific_papers")

print(f"Total papers: {collection.count()}")
print(f"Sample: {collection.peek()}")
```

## 🚀 Production Deployment

For production deployment, see `docs/DEPLOYMENT.md` (coming soon).

Key considerations:
- Use PostgreSQL instead of SQLite
- Deploy Neo4j for knowledge graph
- Use Redis for caching
- Set up proper authentication
- Configure rate limiting
- Use production-grade LLM endpoints

## 📖 Learn More

- [Architecture Overview](README.md#architecture)
- [API Documentation](http://localhost:8000/docs)
- [Contributing Guide](CONTRIBUTING.md) (coming soon)

## 💡 Example Use Cases

1. **Drug Discovery**: Analyze pharmacology papers, generate hypotheses about drug-target interactions
2. **Climate Science**: Review climate models, identify research gaps, suggest experiments
3. **Materials Science**: Search for novel materials, generate testable hypotheses
4. **Genomics**: Analyze genetic studies, discover patterns, suggest research directions

## 🎉 You're Ready!

Start exploring and accelerating your research with ScienceOS!

Questions? Issues? Check the logs or open an issue on GitHub.
