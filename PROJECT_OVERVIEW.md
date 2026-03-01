# ScienceOS - Project Overview

## 🎯 Vision

ScienceOS aims to accelerate scientific discovery by 10x through AI-powered tools that combine:
- **Probabilistic Programming** for uncertainty quantification
- **Large Language Models** for understanding and reasoning
- **Causal Inference** for discovering mechanisms
- **Knowledge Graphs** for connecting ideas

## 🏗️ Architecture

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    Frontend (React)                      │
│  • Search Interface  • Hypothesis Explorer  • Chat UI   │
└─────────────────────────────────────────────────────────┘
                            ↓ HTTP/REST
┌─────────────────────────────────────────────────────────┐
│                   API Layer (FastAPI)                    │
│  • Literature Routes  • Hypothesis Routes  • Chat Routes│
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│                   Service Layer                          │
│  • LiteratureService  • HypothesisService  • ChatService│
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│                   Engine Layer                           │
│  • LLM Engine (OpenAI)  • Vector Store (ChromaDB)       │
│  • Probabilistic Engine (PyMC) • Causal Engine (DoWhy)  │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│                   Data Layer                             │
│  • ChromaDB (Vectors)  • SQLite (Metadata)              │
│  • Neo4j (Knowledge Graph - Future)                     │
└─────────────────────────────────────────────────────────┘
```

### Component Details

#### Frontend (React + TypeScript)
- **Technology**: React 18, TypeScript, TailwindCSS, D3.js
- **State Management**: React Query for server state
- **Routing**: React Router
- **Key Features**:
  - Semantic paper search
  - Interactive hypothesis explorer
  - Conversational AI interface
  - Knowledge graph visualization (future)

#### Backend (Python + FastAPI)
- **Framework**: FastAPI for async API
- **AI/ML**: OpenAI GPT-4, LangChain, PyMC, DoWhy
- **Database**: ChromaDB (vectors), SQLite (metadata)
- **Key Features**:
  - RESTful API with automatic docs
  - Async processing for performance
  - Modular service architecture
  - Extensible engine system

## 📁 Project Structure

```
science-os/
├── backend/
│   ├── api/                    # API endpoints
│   │   └── routes/
│   │       ├── health.py       # Health checks
│   │       ├── literature.py   # Paper search & ingestion
│   │       ├── hypothesis.py   # Hypothesis generation
│   │       └── chat.py         # Chat interface
│   ├── core/                   # Core configuration
│   │   ├── config.py           # Settings management
│   │   └── logging_config.py   # Logging setup
│   ├── engines/                # AI engines
│   │   ├── llm_engine.py       # LLM operations
│   │   ├── vector_store.py     # Vector database
│   │   ├── probabilistic.py    # Bayesian models (future)
│   │   └── causal.py           # Causal inference (future)
│   ├── models/                 # Data models
│   │   ├── paper.py            # Paper models
│   │   └── hypothesis.py       # Hypothesis models
│   ├── services/               # Business logic
│   │   ├── literature_service.py
│   │   ├── hypothesis_service.py
│   │   └── chat_service.py
│   ├── utils/                  # Utilities
│   ├── main.py                 # Application entry
│   └── requirements.txt        # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── components/         # React components
│   │   │   └── Layout.tsx
│   │   ├── pages/              # Page components
│   │   │   ├── HomePage.tsx
│   │   │   ├── SearchPage.tsx
│   │   │   ├── HypothesisPage.tsx
│   │   │   └── ChatPage.tsx
│   │   ├── services/           # API clients (future)
│   │   ├── App.tsx             # Root component
│   │   └── main.tsx            # Entry point
│   ├── package.json            # Node dependencies
│   └── vite.config.ts          # Vite configuration
├── data/                       # Local data storage
├── docs/                       # Documentation
├── tests/                      # Test suites
├── README.md                   # Main documentation
├── QUICKSTART.md               # Quick start guide
└── setup.py                    # Setup automation
```

## 🔄 Data Flow

### 1. Paper Ingestion Flow
```
ArXiv API → LiteratureService → LLM (embeddings) → ChromaDB
                                                  → SQLite (metadata)
```

### 2. Search Flow
```
User Query → LLM (embedding) → ChromaDB (similarity search) → Results
```

### 3. Hypothesis Generation Flow
```
Research Question → LiteratureService (search papers)
                 → LLM (analyze gaps)
                 → LLM (generate hypotheses)
                 → Probabilistic scoring
                 → Ranked hypotheses
```

### 4. Chat Flow
```
User Message → ChatService → LiteratureService (context)
                          → LLM (reasoning)
                          → Response + Sources
```

## 🧩 Key Components

### 1. Literature Intelligence Engine
**Purpose**: Ingest, index, and search scientific papers

**Features**:
- ArXiv integration (PubMed coming soon)
- Semantic search using embeddings
- Citation network analysis (future)
- Paper summarization

**Technology**:
- ChromaDB for vector storage
- OpenAI embeddings (text-embedding-3-small)
- ArXiv API for paper ingestion

### 2. Hypothesis Generation Engine
**Purpose**: Generate novel, testable hypotheses from literature

**Features**:
- Research gap identification
- Hypothesis generation using LLM
- Multi-criteria scoring (novelty, feasibility, impact)
- Experiment design suggestions

**Technology**:
- GPT-4 for reasoning
- Probabilistic models for scoring (PyMC - future)
- Causal inference for mechanism discovery (DoWhy - future)

### 3. Conversational Interface
**Purpose**: Natural language interaction with the system

**Features**:
- Context-aware conversations
- Paper-grounded responses
- Suggested follow-up actions
- Conversation history

**Technology**:
- GPT-4 for dialogue
- RAG (Retrieval Augmented Generation)
- Conversation state management

## 🔮 Future Enhancements

### Phase 2: Advanced Hypothesis Generation (Months 3-4)
- [ ] Causal discovery from literature
- [ ] Probabilistic hypothesis ranking
- [ ] Evidence synthesis with uncertainty
- [ ] Contradiction detection
- [ ] Cross-domain insights

### Phase 3: Experiment Design (Months 5-6)
- [ ] Bayesian experiment optimization
- [ ] Cost-benefit analysis
- [ ] Resource allocation
- [ ] Success probability estimation
- [ ] Experiment simulation

### Phase 4: Knowledge Graph (Months 7-8)
- [ ] Neo4j integration
- [ ] Concept extraction and linking
- [ ] Citation network analysis
- [ ] Research trend detection
- [ ] Interactive graph visualization

### Phase 5: Multi-Agent System (Months 9-10)
- [ ] Specialized AI agents (skeptic, creative, methodologist)
- [ ] Agent debate and consensus
- [ ] Collaborative hypothesis refinement
- [ ] Peer review simulation

### Phase 6: Production Features (Months 11-12)
- [ ] User authentication and authorization
- [ ] Team collaboration features
- [ ] API for integrations
- [ ] Custom domain models
- [ ] Export and reporting tools
- [ ] Mobile app

## 🎯 Success Metrics

### MVP (Phase 1)
- ✅ 1,000+ papers indexed
- ✅ Sub-second search response time
- ✅ 5+ hypotheses generated per query
- ✅ 10+ researchers using weekly

### Production (Phase 4)
- 100,000+ papers indexed
- 1,000+ active researchers
- 100+ hypotheses validated in experiments
- 10+ papers published using the platform

### Long-term (Year 2)
- 1M+ papers indexed
- 10,000+ active researchers
- Integration with major research institutions
- Measurable acceleration in discovery time

## 🛠️ Technology Stack

### Backend
| Component | Technology | Purpose |
|-----------|-----------|---------|
| API Framework | FastAPI | High-performance async API |
| LLM | OpenAI GPT-4 | Reasoning and generation |
| Embeddings | text-embedding-3-small | Semantic search |
| Vector DB | ChromaDB | Paper embeddings |
| Metadata DB | SQLite | Structured data |
| Probabilistic | PyMC | Bayesian modeling |
| Causal | DoWhy | Causal inference |
| Graph | NetworkX | Graph algorithms |

### Frontend
| Component | Technology | Purpose |
|-----------|-----------|---------|
| Framework | React 18 | UI framework |
| Language | TypeScript | Type safety |
| Styling | TailwindCSS | Utility-first CSS |
| Visualization | D3.js | Data visualization |
| State | React Query | Server state |
| Routing | React Router | Navigation |

## 🔐 Security & Privacy

### Current (MVP)
- Environment-based configuration
- API key protection
- CORS configuration
- Input validation

### Future
- User authentication (OAuth2)
- Role-based access control
- Data encryption at rest
- Audit logging
- Rate limiting
- API key management

## 📊 Performance Considerations

### Current Optimizations
- Async API endpoints
- Vector similarity search
- Caching (in-memory)
- Batch processing

### Future Optimizations
- Redis caching layer
- Database connection pooling
- CDN for static assets
- Query optimization
- Horizontal scaling
- GPU acceleration for embeddings

## 🧪 Testing Strategy

### Unit Tests
- Service layer logic
- Engine operations
- Data model validation

### Integration Tests
- API endpoint testing
- Database operations
- External API integration

### End-to-End Tests
- User workflows
- Search → Hypothesis → Chat flow
- Performance benchmarks

## 📚 Documentation

- **README.md**: Project overview and architecture
- **QUICKSTART.md**: Setup and getting started
- **PROJECT_OVERVIEW.md**: This file - detailed architecture
- **API Docs**: Auto-generated at `/docs` endpoint
- **Code Comments**: Inline documentation

## 🤝 Contributing

See CONTRIBUTING.md (coming soon) for:
- Code style guidelines
- Pull request process
- Development workflow
- Testing requirements

## 📄 License

MIT License (to be determined)

## 🎓 Research Applications

### Drug Discovery
- Analyze pharmacology literature
- Generate drug-target hypotheses
- Design clinical trial experiments
- Predict drug efficacy

### Climate Science
- Review climate models
- Identify research gaps
- Suggest mitigation strategies
- Quantify uncertainty

### Materials Science
- Search for novel materials
- Generate synthesis hypotheses
- Optimize material properties
- Predict performance

### Genomics
- Analyze genetic studies
- Discover gene interactions
- Generate mechanistic hypotheses
- Design validation experiments

## 🌟 Why ScienceOS is Different

1. **Probabilistic Foundation**: Not just predictions, but uncertainty quantification
2. **Causal Reasoning**: Understanding mechanisms, not just correlations
3. **Hypothesis-Driven**: Generates testable ideas, not just summaries
4. **Multi-Modal**: Combines literature, data, and domain knowledge
5. **Transparent**: Shows reasoning, sources, and confidence levels
6. **Collaborative**: Designed for team research workflows

## 🚀 Getting Started

See [QUICKSTART.md](QUICKSTART.md) for detailed setup instructions.

Quick start:
```bash
# Run setup script
python setup.py

# Add OpenAI API key to backend/.env
# Start backend and frontend (see QUICKSTART.md)
```

---

**Built with the vision of accelerating scientific discovery and solving humanity's greatest challenges.**
