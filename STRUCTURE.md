# Project Structure

Complete directory tree for Physical AI & Humanoid Robotics Textbook.

```
physical-ai-humanoids robotic book/
│
├── 📁 .claude/                          # Claude Code Integration
│   └── commands/
│       ├── sp.adr.md                    # Create architectural decision records
│       ├── sp.analyze.md                # Analyze codebase
│       ├── sp.checklist.md              # Generate checklists
│       ├── sp.clarify.md                # Clarify requirements
│       ├── sp.constitution.md           # Update project constitution
│       ├── sp.git.commit_pr.md          # Commit and create PR
│       ├── sp.implement.md              # Implement features
│       ├── sp.phr.md                    # Create prompt history records
│       ├── sp.plan.md                   # Generate implementation plan
│       ├── sp.specify.md                # Create feature specification
│       └── sp.tasks.md                  # Create task breakdown
│
├── 📁 .specify/                         # Spec-Driven Development Framework
│   ├── memory/
│   │   └── constitution.md              # Project principles & guidelines
│   └── templates/
│       ├── adr-template.md              # ADR template
│       ├── agent-file-template.md       # Agent file template
│       ├── checklist-template.md        # Checklist template
│       ├── phr-template.prompt.md       # PHR template
│       ├── plan-template.md             # Plan template
│       ├── spec-template.md             # Spec template
│       └── tasks-template.md            # Tasks template
│
├── 📁 api/                              # Root API Files
│   └── query.js                         # API query handler
│
├── 📁 backend/                          # FastAPI Backend
│   ├── app/
│   │   ├── __init__.py
│   │   ├── config.py                    # Configuration management
│   │   ├── main.py                      # FastAPI application entry
│   │   ├── models.py                    # Database models
│   │   ├── schemas.py                   # Pydantic schemas
│   │   ├── api/                         # API Routes
│   │   │   ├── __init__.py
│   │   │   ├── health.py                # Health check endpoint
│   │   │   └── query.py                 # Query endpoint
│   │   ├── services/                    # Business Logic
│   │   │   ├── __init__.py
│   │   │   ├── embedding_service.py     # Embedding generation
│   │   │   ├── qdrant_service.py        # Vector DB operations
│   │   │   └── rag_service.py           # RAG pipeline
│   │   └── utils/                       # Utilities
│   │       ├── __init__.py
│   │       └── helpers.py
│   ├── scripts/
│   │   ├── download_model.py            # Download embedding model
│   │   ├── index_chapters.py            # Index textbook chapters
│   │   └── setup_db.py                  # Database setup
│   ├── venv/                            # Python virtual environment
│   ├── models_cache/                    # Cached ML models
│   ├── .ruff.toml                       # Ruff linter config
│   ├── Procfile                         # Deployment procfile
│   ├── requirements.txt                 # Python dependencies
│   ├── requirements-simple.txt          # Simple requirements
│   ├── requirements-render.txt          # Render deployment requirements
│   ├── runtime.txt                      # Python runtime version
│   └── simple_server.py                 # Mock server for testing
│
├── 📁 history/                          # Prompt History Records (PHRs)
│   └── prompts/
│       ├── constitution/
│       │   ├── 001-initial-constitution-ratification.constitution.prompt.md
│       │   └── 002-constitution-completion-sync-report.constitution.prompt.md
│       └── textbook-generation/
│           ├── 001-textbook-generation-specification.spec.prompt.md
│           ├── 002-textbook-generation-implementation-plan.plan.prompt.md
│           └── 003-textbook-generation-task-breakdown.tasks.prompt.md
│
├── 📁 specs/                            # Feature Specifications
│   └── textbook-generation/
│       ├── spec.md                      # Feature specification (582 lines)
│       ├── plan.md                      # Implementation plan
│       ├── tasks.md                      # Task breakdown
│       ├── data-model.md                # Data models & entities
│       ├── quickstart.md                # Quickstart guide
│       ├── research.md                  # Research notes
│       └── contracts/
│           ├── openapi.yaml             # OpenAPI specification
│           └── rag-pipeline.md          # RAG pipeline contract
│
├── 📁 website/                          # Docusaurus Frontend
│   ├── .claude/                         # Website-specific Claude commands
│   │   └── commands/
│   ├── .specify/                        # Website-specific spec templates
│   │   ├── memory/
│   │   │   └── constitution.md
│   │   └── templates/
│   ├── api/
│   │   └── query.js                     # Vercel API function
│   ├── blog/
│   │   ├── 2019-05-28-first-blog-post.md
│   │   ├── 2019-05-29-long-blog-post.md
│   │   ├── 2021-08-01-mdx-blog-post.mdx
│   │   ├── 2021-08-26-welcome/
│   │   ├── authors.yml
│   │   └── tags.yml
│   ├── docs/
│   │   ├── tutorial-basics/
│   │   │   ├── congratulations.md
│   │   │   ├── create-a-blog-post.md
│   │   │   ├── create-a-document.md
│   │   │   ├── create-a-page.md
│   │   │   └── deploy-your-site.md
│   │   ├── tutorial-extras/
│   │   │   ├── manage-docs-versions.md
│   │   │   └── translate-your-site.md
│   │   ├── chapter-1-introduction-to-physical-ai.md
│   │   ├── chapter-2-basics-of-humanoid-robotics.md
│   │   ├── chapter-3-ros-2-fundamentals.md
│   │   ├── chapter-4-digital-twin-simulation.md
│   │   ├── chapter-5-vision-language-action-systems.md
│   │   ├── chapter-6-capstone-ai-robot-pipeline.md
│   │   └── intro.md
│   ├── src/
│   │   ├── components/                  # React components
│   │   ├── css/                         # Custom CSS
│   │   ├── hooks/                       # Custom hooks
│   │   ├── pages/                       # Custom pages
│   │   └── theme/                       # Theme customization
│   ├── static/
│   │   └── img/
│   │       ├── docusaurus-social-card.jpg
│   │       ├── docusaurus.png
│   │       ├── favicon.ico
│   │       ├── logo.svg
│   │       ├── undraw_docusaurus_mountain.svg
│   │       ├── undraw_docusaurus_react.svg
│   │       ├── undraw_docusaurus_tree.svg
│   │       └── README.md
│   ├── .env.example                     # Environment variables template
│   ├── .eslintrc.js                     # ESLint configuration
│   ├── .gitignore
│   ├── .prettierrc                      # Prettier configuration
│   ├── CLAUDE.md                        # Claude agent config
│   ├── docusaurus.config.ts             # Docusaurus configuration
│   ├── package.json                     # Node dependencies
│   ├── package-lock.json
│   ├── README.md
│   ├── sidebars.ts                      # Sidebar navigation
│   └── tsconfig.json                    # TypeScript configuration
│
├── .gitignore                           # Git ignore rules
├── CLAUDE.md                            # Root Claude agent configuration
├── README.md                            # Main documentation
├── CHATBOT_FIX.md                       # Chatbot fix notes
├── CHATBOT_STATUS.md                    # Chatbot status notes
├── PHASE_8_COMPLETION_SUMMARY.md        # Phase 8 completion summary
├── STRUCTURE.md                         # This file - complete project structure
└── test_rag.py                          # RAG test file
```

---

## Key Files

| File | Purpose |
|------|---------|
| `README.md` | Main documentation |
| `CLAUDE.md` | Claude Code configuration |
| `.specify/memory/constitution.md` | Project principles |
| `specs/textbook-generation/spec.md` | Feature specification |
| `backend/app/main.py` | Backend entry point |
| `website/docusaurus.config.ts` | Frontend configuration |
| `backend/simple_server.py` | Mock server for testing |

---

## File Counts

| Category | Count |
|----------|-------|
| Claude Commands | 11 files |
| Spec Templates | 7 files |
| Backend Python Files | 15+ files |
| Frontend TypeScript Files | 20+ files |
| Textbook Chapters | 6 chapters |
| PHR Records | 5 records |
| Spec Documents | 6 files |

---

**Last Updated**: 2025-02-28
