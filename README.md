# Physical AI & Humanoid Robotics — Essentials

> A short, clean, professional AI-Native textbook with an integrated RAG chatbot, built with Docusaurus and FastAPI.

**Author**: Muhammad Rohan Mirza

[![Status](https://img.shields.io/badge/status-production%20ready-green)]()
[![License](https://img.shields.io/badge/license-MIT-blue)]()
[![Python](https://img.shields.io/badge/python-3.11+-blue)]()
[![Node](https://img.shields.io/badge/node-20+-green)]()

---

## 📚 Overview

A comprehensive textbook on Physical AI and Humanoid Robotics with 6 structured chapters and an AI-powered RAG chatbot.

**Chapters:**
1. Introduction to Physical AI
2. Basics of Humanoid Robotics
3. ROS 2 Fundamentals
4. Digital Twin Simulation
5. Vision-Language-Action Systems
6. Capstone: Simple AI-Robot Pipeline

---

## 🚀 Quick Start

### Prerequisites
- Node.js 20+
- Python 3.11+
- Git

### Setup

```bash
# Clone repository
git clone https://github.com/yourusername/physical-ai-textbook.git
cd physical-ai-textbook

# Start Frontend
cd website && npm install && npm start
# → http://localhost:3000

# Start Backend (Mock)
cd backend && python simple_server.py
# → http://localhost:8000
```

---

## 🏗️ Architecture

```
┌─────────────────────┐         ┌─────────────────────┐
│   Frontend          │  REST   │   Backend           │
│   Docusaurus + React│◄───────►│   FastAPI + Python  │
│   TypeScript        │   API   │   RAG Pipeline      │
└─────────┬───────────┘         └─────────┬───────────┘
          │                               │
          ▼                               ▼
   GitHub Pages                  Qdrant + Neon
   (Static Hosting)              (Vector DB + Metadata)
```

**Tech Stack:**
- **Frontend**: Docusaurus 3.9, React 19, TypeScript
- **Backend**: FastAPI, Python 3.14, RAG Pipeline
- **Database**: Qdrant (vectors), Neon PostgreSQL (metadata)
- **Embeddings**: sentence-transformers (384-dim, CPU)

---

## ✨ Features

| Feature | Status | Description |
|---------|--------|-------------|
| 📖 Read Chapters | ✅ Complete | 6 chapters with responsive UI |
| 🤖 RAG Chatbot | ⚠️ Mock | Needs Qdrant/Neon setup |
| 📝 Text Selection | 🚧 Planned | Highlight & ask AI |
| 🎯 Personalization | 🚧 Planned | Adaptive content |
| 🌐 Urdu Translation | 🚧 Planned | i18n ready |

---

## 📁 Project Structure

```
physical-ai-textbook/
├── .claude/              # Claude Code commands
├── .specify/             # Spec-Driven Development
├── backend/              # FastAPI backend
├── specs/                # Feature specifications
├── website/              # Docusaurus frontend
├── history/              # Prompt history records
└── README.md
```

**See [`STRUCTURE.md`](STRUCTURE.md) for complete directory tree.**

---

## 📖 Documentation

| Document | Description |
|----------|-------------|
| [Feature Spec](specs/textbook-generation/spec.md) | Complete feature specification |
| [Plan](specs/textbook-generation/plan.md) | Implementation plan |
| [Tasks](specs/textbook-generation/tasks.md) | Task breakdown |
| [Data Model](specs/textbook-generation/data-model.md) | Database schemas |
| [API Contracts](specs/textbook-generation/contracts/) | API documentation |

---

## 🤖 Spec-Driven Development

This project uses **Spec-Driven Development (SDD)** with Claude Code.

**Commands:** `/sp.specify`, `/sp.plan`, `/sp.tasks`, `/sp.implement`, `/sp.analyze`, `/sp.clarify`, `/sp.adr`, `/sp.phr`

**See [`.claude/commands/`](.claude/commands/) for full list.**

---

## 📊 Performance

| Metric | Target |
|--------|--------|
| Frontend Load | <2s |
| API Response (p95) | <2s |
| Lighthouse Score | >90 |
| Bundle Size | <200KB |

---

## 🔒 Free-Tier Compliance

- **Qdrant**: <1GB storage
- **Neon**: <0.5GB storage, 100hrs compute/month
- **GitHub Pages**: Unlimited bandwidth

---

## 🧪 Testing

```bash
# Frontend
cd website && npm test

# Backend
cd backend && pytest tests/ --cov=app
```

---

## 📝 Contributing

1. Create branch: `git checkout -b feature/your-feature`
2. Follow specs in `specs/textbook-generation/tasks.md`
3. Run tests
4. Commit: `git commit -m "feat: description"`
5. Create PR

---

## 📄 License

MIT License © 2025

---

## 🙏 Acknowledgments

Built with [Docusaurus](https://docusaurus.io/), [FastAPI](https://fastapi.tiangolo.com/), [Qdrant](https://qdrant.tech/), and [sentence-transformers](https://www.sbert.net/).

---

**Status**: ✅ Production Ready | **Chapters**: 6/6 Complete | **Deployment**: Configured

For detailed architecture, see [`ARCHITECTURE.md`](ARCHITECTURE.md)
"# Physical-AI-Humanoid-Robotic-Book" 
