# 🚀 Production Deployment Guide

## Overview
This guide covers deploying ScienceOS to production with real data.

## 1. Data Ingestion Strategy

### Option A: ArXiv Papers (Recommended for Science)
Ingest papers from ArXiv using the built-in API:

```python
# Use the /api/literature/ingest/arxiv endpoint
POST http://your-domain.com/api/literature/ingest/arxiv
{
  "query": "machine learning",
  "max_results": 1000,
  "categories": ["cs.LG", "cs.AI"]
}
```

**Popular ArXiv Categories:**
- `cs.AI` - Artificial Intelligence
- `cs.LG` - Machine Learning
- `cs.CL` - Computation and Language
- `q-bio.QM` - Quantitative Methods
- `physics.bio-ph` - Biological Physics
- `quant-ph` - Quantum Physics

### Option B: PubMed Papers (Medical/Biology)
Add PubMed integration (requires API key from NCBI)

### Option C: Custom Papers
Upload your own research papers via API

## 2. Initial Data Loading

### Step 1: Create a data loading script

```bash
# Load papers by domain
python scripts/ingest_papers.py --domain "machine learning" --count 500
python scripts/ingest_papers.py --domain "quantum computing" --count 300
python scripts/ingest_papers.py --domain "genetics" --count 400
```

### Step 2: Verify data loaded
```bash
curl http://localhost:3001/api/literature/stats
```

## 3. Production Deployment Options

### Option A: Cloud Platforms (Easiest)

#### Vercel (Frontend) + Railway (Backend)
**Frontend (Vercel):**
```bash
cd frontend
npm run build
# Deploy to Vercel
vercel deploy
```

**Backend (Railway):**
1. Push code to GitHub
2. Connect Railway to your repo
3. Add environment variables
4. Deploy automatically

#### Render (Full Stack)
1. Create account at render.com
2. Create Web Service for backend
3. Create Static Site for frontend
4. Add environment variables
5. Deploy

### Option B: VPS (DigitalOcean, AWS, etc.)

#### Requirements:
- Ubuntu 22.04 LTS
- 4GB RAM minimum
- 50GB storage
- Python 3.11+
- Node.js 18+

#### Setup Script:
```bash
# Install dependencies
sudo apt update
sudo apt install python3.11 python3-pip nodejs npm nginx

# Clone your repo
git clone https://github.com/yourusername/scienceos.git
cd scienceos

# Backend setup
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Frontend setup
cd ../frontend
npm install
npm run build

# Configure Nginx
sudo nano /etc/nginx/sites-available/scienceos
```

**Nginx Configuration:**
```nginx
server {
    listen 80;
    server_name your-domain.com;

    # Frontend
    location / {
        root /var/www/scienceos/frontend/dist;
        try_files $uri $uri/ /index.html;
    }

    # Backend API
    location /api {
        proxy_pass http://127.0.0.1:3001;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
    }
}
```

### Option C: Docker (Recommended for Production)

**docker-compose.yml:**
```yaml
version: '3.8'

services:
  backend:
    build: ./backend
    ports:
      - "3001:3001"
    environment:
      - GROQ_API_KEY=${GROQ_API_KEY}
      - DATABASE_URL=postgresql://user:pass@db:5432/scienceos
    volumes:
      - ./backend/data:/app/data
    depends_on:
      - db

  frontend:
    build: ./frontend
    ports:
      - "80:80"
    depends_on:
      - backend

  db:
    image: postgres:15
    environment:
      - POSTGRES_DB=scienceos
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=password
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:
```

## 4. Environment Variables for Production

Create `.env.production`:

```env
# API Configuration
API_HOST=0.0.0.0
API_PORT=3001
CORS_ORIGINS=https://your-domain.com

# LLM Provider
LLM_PROVIDER=groq
GROQ_API_KEY=your_production_key

# Database (Production)
DATABASE_URL=postgresql://user:pass@host:5432/scienceos

# Vector Database
CHROMA_PERSIST_DIR=/data/chroma

# Security
DEBUG=False
ENVIRONMENT=production
```

## 5. Data Persistence

### ChromaDB Data
- Location: `backend/data/chroma/`
- Backup regularly: `tar -czf chroma-backup.tar.gz backend/data/chroma/`
- Restore: `tar -xzf chroma-backup.tar.gz`

### PostgreSQL (Optional - for production)
Replace SQLite with PostgreSQL for better performance:

```bash
pip install psycopg2-binary
```

Update `DATABASE_URL` in `.env`

## 6. Monitoring & Maintenance

### Health Checks
```bash
# Check backend health
curl https://your-domain.com/api/health

# Check database stats
curl https://your-domain.com/api/literature/stats
```

### Logs
```bash
# Backend logs
tail -f backend/logs/scienceos.log

# System logs (if using systemd)
journalctl -u scienceos-backend -f
```

### Backup Strategy
1. Daily ChromaDB backups
2. Weekly full system backups
3. Database exports before updates

## 7. Scaling Considerations

### For 1000+ Users:
- Use PostgreSQL instead of SQLite
- Add Redis for caching
- Use CDN for frontend assets
- Consider managed vector DB (Pinecone, Weaviate)

### For 10,000+ Users:
- Kubernetes deployment
- Load balancer
- Separate embedding service
- Managed database (AWS RDS, etc.)

## 8. Cost Estimates

### Small Scale (100 users/day):
- **Groq Free Tier**: $0/month (14,400 requests/day)
- **Railway/Render**: $5-10/month
- **Total**: ~$10/month

### Medium Scale (1000 users/day):
- **Groq Paid**: ~$50/month
- **VPS (4GB RAM)**: $20/month
- **Storage**: $10/month
- **Total**: ~$80/month

### Large Scale (10,000+ users/day):
- **Groq/OpenAI**: $500+/month
- **Cloud Infrastructure**: $200+/month
- **Database**: $100+/month
- **Total**: $800+/month

## 9. Security Checklist

- [ ] Use HTTPS (Let's Encrypt)
- [ ] Set strong API keys
- [ ] Enable rate limiting
- [ ] Use environment variables (never commit secrets)
- [ ] Regular security updates
- [ ] Database backups
- [ ] Monitor API usage
- [ ] Add authentication (if needed)

## 10. Quick Deploy Commands

### Deploy to Railway:
```bash
# Install Railway CLI
npm i -g @railway/cli

# Login and deploy
railway login
railway init
railway up
```

### Deploy to Render:
```bash
# Push to GitHub
git push origin main

# Connect Render to GitHub repo
# Add environment variables in Render dashboard
# Deploy automatically on push
```

## 11. Post-Deployment

### Load Initial Data:
```bash
# SSH into your server
ssh user@your-server.com

# Run data ingestion
cd scienceos/backend
source venv/bin/activate
python load_demo_data.py

# Or ingest real papers
curl -X POST https://your-domain.com/api/literature/ingest/arxiv \
  -H "Content-Type: application/json" \
  -d '{"query": "machine learning", "max_results": 1000}'
```

### Test Everything:
1. Visit https://your-domain.com
2. Try Chat feature
3. Search for papers
4. Generate hypotheses
5. Check API docs at /docs

---

## Need Help?

- Check logs: `backend/logs/scienceos.log`
- Test API: `https://your-domain.com/docs`
- Monitor health: `https://your-domain.com/api/health`

**Your ScienceOS is ready for the world! 🚀**
