# Architecture

Detailed architecture documentation for Physical AI & Humanoid Robotics Textbook.

---

## System Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                  PHYSICAL AI TEXTBOOK SYSTEM                     │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  ┌──────────────┐                          ┌──────────────┐     │
│  │   CLIENT     │                          │   SERVER     │     │
│  │              │                          │              │     │
│  │  Browser     │◄─────── HTTPS ──────────►│  FastAPI     │     │
│  │  (User)      │                          │  Backend     │     │
│  └──────────────┘                          └──────────────┘     │
│         │                                        │               │
│         │                                        │               │
│         ▼                                        ▼               │
│  ┌──────────────┐                          ┌──────────────┐     │
│  │   Docusaurus │                          │   RAG        │     │
│  │   React SPA  │                          │   Pipeline   │     │
│  │   TypeScript │                          │   FastAPI    │     │
│  └──────────────┘                          └──────────────┘     │
│                                               │    │             │
│                                               │    │             │
│                                               ▼    ▼             │
│                                        ┌──────────┐              │
│                                        │ Qdrant   │              │
│                                        │ Vectors  │              │
│                                        └──────────┘              │
│                                               │                  │
│                                               ▼                  │
│                                        ┌──────────┐              │
│                                        │ Neon     │              │
│                                        │ Postgres │              │
│                                        └──────────┘              │
└─────────────────────────────────────────────────────────────────┘
```

---

## Frontend Architecture

### Tech Stack
- **Framework**: Docusaurus 3.9.2
- **Library**: React 19.0.0
- **Language**: TypeScript 5.6.2
- **Styling**: Custom CSS + Bootstrap
- **Build**: Webpack (via Docusaurus)

### Component Hierarchy

```
App
├── Navbar
│   ├── Logo
│   ├── Navigation Links
│   └── GitHub/LinkedIn Links
├── Main Content
│   ├── Chapter Page
│   │   ├── Sidebar Navigation
│   │   ├── Chapter Content
│   │   │   ├── Learning Objectives
│   │   │   ├── Sections
│   │   │   └── Summary
│   │   └── Chatbot Widget
│   └── Landing Page
│       ├── Hero Section
│       ├── Table of Contents
│       └── Call to Action
└── Footer
    ├── Quick Links
    ├── Resources
    └── Social Links
```

### Data Flow

```
User Action → React Component → API Call → Backend
                                      │
                                      ▼
User Display ← Render Response ← JSON Data
```

---

## Backend Architecture

### Tech Stack
- **Framework**: FastAPI 0.110+
- **Language**: Python 3.14
- **Vector DB**: Qdrant 1.8+
- **Metadata DB**: Neon PostgreSQL 2.9+
- **Embeddings**: sentence-transformers 2.6+
- **Rate Limiting**: slowapi 0.1.9

### Application Structure

```
backend/
├── app/
│   ├── main.py              # FastAPI app, middleware, routes
│   ├── config.py            # Settings, environment variables
│   ├── models.py            # Database models
│   ├── schemas.py           # Pydantic schemas
│   ├── api/
│   │   ├── health.py        # Health check endpoint
│   │   └── query.py         # Query endpoint with RAG
│   ├── services/
│   │   ├── embedding_service.py   # Load model, generate embeddings
│   │   ├── qdrant_service.py      # Vector operations
│   │   └── rag_service.py         # RAG pipeline orchestration
│   └── utils/
│       └── helpers.py       # Utility functions
└── scripts/
    ├── setup_db.py          # Database initialization
    ├── index_chapters.py    # Content indexing
    └── download_model.py    # Model download
```

### RAG Pipeline

```
1. User Query
       │
       ▼
2. Input Validation & Sanitization
       │
       ▼
3. Embedding Generation (sentence-transformers)
       │
       ▼
4. Vector Search (Qdrant) → Top 5 chunks
       │
       ▼
5. Re-ranking & Filtering
       │
       ▼
6. Metadata Lookup (Neon PostgreSQL)
       │
       ▼
7. Response Generation with Citations
       │
       ▼
8. Return JSON Response
```

### API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Root endpoint, API info |
| `/health` | GET | Health check |
| `/api/query` | POST | RAG query endpoint |

### Request/Response Schema

**Query Request:**
```json
{
  "question": "What is Physical AI?",
  "context": "optional selected text",
  "max_results": 5
}
```

**Query Response:**
```json
{
  "answer": "Physical AI refers to...",
  "sources": [
    {
      "chapter_id": 1,
      "section_id": "1.1",
      "section_title": "Introduction to Physical AI",
      "preview_text": "Physical AI represents...",
      "relevance_score": 0.95
    }
  ],
  "query_time_ms": 45.2
}
```

---

## Database Architecture

### Qdrant (Vector Database)

**Collection**: `textbook-chunks`

**Vector**: 384 dimensions (sentence-transformers)

**Payload Schema:**
```json
{
  "chunk_id": "uuid",
  "chapter_id": 1,
  "section_id": "1.1",
  "chapter_title": "Introduction to Physical AI",
  "section_title": "What is Physical AI?",
  "content_type": "text|code|table",
  "page_number": 1,
  "token_count": 256,
  "created_at": "2025-01-01T00:00:00Z"
}
```

### Neon PostgreSQL (Metadata Store)

**Tables:**

1. **chunks**
   - `chunk_id` (UUID, PK)
   - `chapter_id` (INT)
   - `section_id` (VARCHAR)
   - `content` (TEXT)
   - `metadata` (JSONB)
   - `created_at` (TIMESTAMP)
   - `updated_at` (TIMESTAMP)

2. **queries** (Analytics)
   - `query_id` (UUID, PK)
   - `user_ip_hash` (VARCHAR)
   - `question` (TEXT)
   - `response_time_ms` (INT)
   - `timestamp` (TIMESTAMP)

---

## Data Models

### Chapter
```python
class Chapter:
    id: int                    # 1-6
    title: str                 # "Introduction to Physical AI"
    slug: str                  # "introduction-to-physical-ai"
    content: str               # Markdown content
    sections: List[Section]
```

### Section
```python
class Section:
    id: str                    # "1.1", "1.2", etc.
    title: str                 # "What is Physical AI?"
    heading_level: int         # 2, 3, or 4
    content: str               # Markdown content
    parent_chapter_id: int
```

### Content Chunk
```python
class ContentChunk:
    chunk_id: UUID
    chapter_id: int
    section_id: str
    content: str               # Plain text (no markdown)
    token_count: int
    embedding: List[float]     # 384 dimensions
    metadata: dict
```

### Chat Query
```python
class ChatQuery:
    query_id: UUID
    user_ip_hash: str
    question: str
    context: Optional[str]
    embedding: List[float]
    retrieved_chunks: List[str]
    response: str
    confidence_score: float
    response_time_ms: int
    timestamp: datetime
```

---

## Deployment Architecture

### Frontend (GitHub Pages)

```
┌─────────────────┐
│  GitHub Repo    │
│  (website/)     │
└────────┬────────┘
         │
         │ git push
         ▼
┌─────────────────┐
│  GitHub Actions │
│  Build Step     │
└────────┬────────┘
         │
         │ npm run build
         ▼
┌─────────────────┐
│  GitHub Pages   │
│  Static Hosting │
└─────────────────┘
```

### Backend (Railway/Render)

```
┌─────────────────┐
│  GitHub Repo    │
│  (backend/)     │
└────────┬────────┘
         │
         │ git push
         ▼
┌─────────────────┐
│  Railway/Render │
│  Auto Deploy    │
└────────┬────────┘
         │
         │ Docker/Buildpack
         ▼
┌─────────────────┐
│  FastAPI App    │
│  (0.0.0.0:PORT) │
└─────────────────┘
```

---

## Security Architecture

### CORS Policy
```python
allow_origins = ["https://yourdomain.com"]
allow_credentials = True
allow_methods = ["GET", "POST"]
allow_headers = ["*"]
```

### Rate Limiting
- **Limit**: 10 requests/minute per IP
- **Implementation**: slowapi
- **Response**: 429 Too Many Requests

### Input Sanitization
- XSS prevention
- SQL injection prevention (parameterized queries)
- Prompt injection prevention

### Secrets Management
```bash
# Environment Variables (.env)
QDRANT_URL=
QDRANT_API_KEY=
NEON_DATABASE_URL=
EMBEDDING_MODEL=
```

---

## Performance Optimization

### Frontend
- **Static Site Generation**: Pre-built HTML
- **Code Splitting**: Lazy loading
- **Image Optimization**: WebP, lazy loading
- **CDN**: GitHub Pages CDN

### Backend
- **Embedding Cache**: In-memory caching
- **Connection Pooling**: Database connections
- **Async Operations**: FastAPI async/await
- **Vector Index**: HNSW index in Qdrant

### Targets
| Metric | Target |
|--------|--------|
| FCP | <1.5s |
| TTI | <3s |
| API p95 | <2s |
| API p50 | <1s |
| Lighthouse | >90 |

---

## Monitoring & Observability

### Logging
```python
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
```

### Health Checks
- `/health` - Backend health
- Qdrant connection check
- Neon connection check

### Metrics to Track
- API response times (p50, p95, p99)
- Query volume
- Error rates
- Rate limit hits

---

## Free-Tier Limits

| Service | Limit | Usage |
|---------|-------|-------|
| Qdrant | 1GB vectors | ~50K chunks |
| Neon | 0.5GB storage | Metadata |
| Neon | 100hrs compute | ~3 months |
| GitHub Pages | Unlimited | Static files |

---

**Last Updated**: 2025-02-28
