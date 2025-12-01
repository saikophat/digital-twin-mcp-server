# Digital Twin RAG System

Your AI-powered interview preparation assistant using RAG (Retrieval-Augmented Generation).

## 🚀 Quick Start

### Run the Complete RAG Application (Recommended):
```bash
.venv/Scripts/python.exe digitaltwin_rag.py
```

This production-ready application will:
- Connect to Upstash Vector Database
- Automatically load your profile data (if database is empty)
- Initialize Groq AI for responses
- Start an interactive chat interface

### Alternative: Use the Original Implementation

**1. First, embed your data into Upstash Vector Database:**
```bash
.venv/Scripts/python.exe embed_digitaltwin.py
```

**2. Run the interactive RAG system:**
```bash
.venv/Scripts/python.exe digital_twin_mcp_server.py
```

Or test with sample questions:
```bash
.venv/Scripts/python.exe digital_twin_mcp_server.py --test
```

## 📁 Project Structure

```
digital-twin-workshop/
├── .env                          # API keys (Upstash, Groq)
├── digitaltwin.json              # Your professional data with content chunks
├── digitaltwin_rag.py            # Main RAG application (recommended)
├── embed_digitaltwin.py          # Embedding script (alternative)
├── digital_twin_mcp_server.py    # RAG query system (alternative)
├── README.md                     # This file
└── data/                         # Additional data files
```

## 🛠️ How It Works

### Main Application (`digitaltwin_rag.py`):
1. **Initialization**:
   - Connects to Upstash Vector Database with built-in embeddings
   - Initializes Groq AI client
   - Checks if data is already loaded

2. **Data Loading** (automatic if database is empty):
   - Reads `content_chunks` from your digitaltwin.json
   - Creates enriched text for each chunk
   - Uploads to Upstash with metadata

3. **Query Processing**:
   - Takes your natural language questions
   - Performs semantic search to find relevant chunks
   - Uses Groq LLM to generate contextual responses
   - Responds in first person as your digital twin

### Alternative Implementation:
- **Embedding Phase** (`embed_digitaltwin.py`): Manually chunks and embeds data
- **Query Phase** (`digital_twin_mcp_server.py`): Provides advanced querying features

## 💡 Example Questions

Try asking your digital twin:
- "Tell me about your work experience"
- "What are your technical skills?"
- "Describe your career goals"
- "Tell me about your portfolio website project"
- "What makes you a good fit for this role?"
- "How do you stay updated with new technologies?"
- "What are your strengths?"

## 🔧 Configuration

All configuration is in `.env`:
- `UPSTASH_VECTOR_REST_URL` - Your Upstash Vector database URL
- `UPSTASH_VECTOR_REST_TOKEN` - Your Upstash authentication token
- `GROQ_API_KEY` - Your Groq API key for LLM responses

## 📝 Customization

Edit `digitaltwin.json` to update your profile. Make sure to include:
- Personal information and contact details
- Education background and achievements
- Technical and soft skills
- Projects with descriptions and technologies
- Work experience (academic or professional)
- Career goals and aspirations
- **content_chunks** - Pre-formatted chunks for RAG retrieval

The `content_chunks` array should contain objects with:
- `id`: Unique identifier
- `title`: Chunk title
- `type`: Content type (summary, skills, project, etc.)
- `content`: The actual text content
- `metadata`: Additional metadata (category, tags)

After updating, the main application will automatically reload data on next run if the database is reset.

## 🎯 Features

✅ **Automatic Data Loading** - Detects empty database and loads data
✅ **Semantic Search** - Finds relevant information using vector similarity
✅ **AI-Powered Responses** - Uses Groq's fast LLM inference
✅ **First-Person Responses** - Speaks as you in interview scenarios
✅ **Interactive Chat** - Natural conversation interface
✅ **Built-in Embeddings** - Upstash handles embedding generation
✅ **Production Ready** - Based on proven implementation patterns
