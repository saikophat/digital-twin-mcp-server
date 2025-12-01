# Digital Twin System Architecture & Requirements
**Student:** Micaela Duran  
**Course:** Week 5 Deliverable - Digital Twin Workshop  
**Date:** November 18, 2025

---

## Executive Summary

This document presents a comprehensive digital twin system architecture designed for AI-powered interview preparation and recruiter interactions. The system leverages Retrieval-Augmented Generation (RAG) technology, vector databases, and Model Context Protocol (MCP) to create an intelligent professional assistant accessible across multiple platforms.

---

## 1. PREREQUISITES VALIDATION ✅

### 1.1 Environment Setup Validation

**Development Tools:**
- ✅ **Python 3.8+**: Installed and configured
- ✅ **VS Code Insiders**: Installed with GitHub Copilot
- ✅ **Node.js v22.19.0**: Verified and operational
- ✅ **pnpm v10.22.0**: Package manager configured
- ✅ **Git**: Version control system active

**Cloud Infrastructure (Week 3):**
- ✅ **Upstash Vector Database**: 
  - URL: `https://natural-toad-26617-gcp-usc1-vector.upstash.io`
  - 14 content chunks embedded
  - Using `mxbai-embed-large-v1` model
- ✅ **Groq API**: 
  - Model: `llama-3.1-8b-instant`
  - API key configured and tested
  - Fast inference verified

**MCP Server Integration (Week 1):**
- ✅ **Production Deployment**: 
  - URL: `https://digital-twin-mcp-server-r8opc7s6l-micaelas-projects-cbfad424.vercel.app/api/mcp`
  - Status: Operational 24/7
  - JSON-RPC 2.0 protocol implemented
- ✅ **VS Code MCP Config**: `.vscode/mcp.json` configured
- ✅ **Claude Desktop Config**: Bridge script created

**Web Deployment (Week 4):**
- ✅ **Portfolio Application**: 
  - URL: `https://v0-e-portfolio-rag-app-yz.vercel.app/`
  - Integrated with MCP server
  - Public-facing interview interface
- ✅ **GitHub Repository**: `saikophat/digital-twin-mcp-server`
- ✅ **Vercel Deployment**: Automatic CI/CD configured

### 1.2 Validation Report

**System Status:** All prerequisites validated and operational  
**Integration Tests:** Passed (ping, query, health endpoints verified)  
**Environment Variables:** Configured across all platforms  
**Network Connectivity:** Verified for all cloud services

---

## 2. SYSTEM ARCHITECTURE DESIGN 🏗️

### 2.1 High-Level Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                     USER INTERACTION LAYER                       │
├─────────────────────────────────────────────────────────────────┤
│  VS Code Copilot  │  Claude Desktop  │  Portfolio Website       │
│  (Development)    │  (Conversation)  │  (Public Interface)      │
└─────────────┬───────────────┬─────────────────┬─────────────────┘
              │               │                 │
              └───────────────┼─────────────────┘
                              │
                    ┌─────────▼──────────┐
                    │   MCP SERVER       │
                    │  (Next.js/Vercel)  │
                    │  JSON-RPC 2.0 API  │
                    └─────────┬──────────┘
                              │
              ┌───────────────┼───────────────┐
              │               │               │
    ┌─────────▼────┐  ┌──────▼──────┐  ┌────▼──────┐
    │ Query        │  │ Vector      │  │ LLM       │
    │ Processor    │  │ Search      │  │ Response  │
    │              │  │ (Upstash)   │  │ (Groq)    │
    └─────────┬────┘  └──────┬──────┘  └────┬──────┘
              │               │               │
              └───────────────┼───────────────┘
                              │
                    ┌─────────▼──────────┐
                    │ PROFESSIONAL       │
                    │ PROFILE DATABASE   │
                    │ (Vector Embeddings)│
                    └────────────────────┘
```

### 2.2 Digital Twin RAG System Components

#### 2.2.1 **Data Ingestion Layer**
- **Source:** `digitaltwin.json` professional profile
- **Processing:** Content chunking and enrichment
- **Embedding:** Vector generation using Upstash's built-in `mxbai-embed-large-v1`
- **Storage:** Upstash Vector Database with metadata

**Data Flow:**
```
digitaltwin.json → Content Chunks → Vector Embeddings → Upstash Vector DB
```

#### 2.2.2 **Query Processing Layer**
- **Input:** User questions (recruiter, technical, behavioral)
- **Classification:** Question type detection (technical/behavioral/cultural)
- **Enhancement:** Query optimization for better search results
- **Routing:** Context-aware processing

**Query Types Supported:**
1. **Technical Questions**: Skills, technologies, project details
2. **Behavioral Questions**: STAR methodology responses
3. **Experience Questions**: Work history, achievements
4. **Cultural Fit**: Values, interests, work style
5. **Salary/Location**: Compensation expectations, preferences

#### 2.2.3 **Vector Search Layer (Upstash Vector)**
- **Semantic Search**: Find relevant content chunks
- **Top-K Retrieval**: Return most relevant 3-5 results
- **Metadata Filtering**: Category and tag-based refinement
- **Score Ranking**: Relevance scoring for result quality

**Search Configuration:**
```javascript
{
  topK: 3-5,
  includeMetadata: true,
  scoreThreshold: 0.7,
  categories: ["skills", "experience", "projects", "education"]
}
```

#### 2.2.4 **Response Generation Layer (Groq)**
- **Context Assembly**: Combine search results with question
- **Prompt Engineering**: STAR format for behavioral questions
- **LLM Generation**: Groq's llama-3.1-8b-instant model
- **Post-Processing**: Interview-optimized response formatting

**Response Quality Parameters:**
- Temperature: 0.7 (balanced creativity)
- Max Tokens: 500 (concise but detailed)
- Stream: false (complete responses)
- System Prompt: First-person professional persona

### 2.3 Integration Points with Week 1-4 Infrastructure

#### **Week 1: MCP Server Foundation**
- **Integration:** JSON-RPC 2.0 API endpoints
- **Methods:** `ping`, `query`, `health`, `stats`, `capabilities`
- **Bridge:** stdio-to-HTTP for Claude Desktop

#### **Week 3: Cloud Infrastructure**
- **Upstash Vector:** Professional profile storage and search
- **Groq API:** Fast LLM inference for responses
- **Redis (optional):** Caching for performance optimization

#### **Week 4: Web Deployment**
- **Vercel Hosting:** 24/7 availability with global CDN
- **Portfolio App:** Public-facing interview interface
- **Environment Variables:** Secure credential management
- **GitHub Actions:** Automated deployments

### 2.4 Professional Profile Data Structure

```json
{
  "personal": {
    "name": "string",
    "title": "string",
    "elevator_pitch": "string",
    "contact": { }
  },
  "education": {
    "institution": "string",
    "degree": "string",
    "achievements": ["array"]
  },
  "skills": {
    "technical": { "proficiency": "levels" },
    "soft_skills": ["array"]
  },
  "experience": [
    {
      "achievements_star": [
        {
          "situation": "context",
          "task": "responsibility",
          "action": "steps_taken",
          "result": "measurable_outcome"
        }
      ]
    }
  ],
  "projects_portfolio": [
    {
      "name": "string",
      "technologies": ["array"],
      "impact": "measurable_results"
    }
  ],
  "content_chunks": [
    {
      "id": "unique_id",
      "title": "chunk_title",
      "type": "category",
      "content": "searchable_text",
      "metadata": {
        "category": "classification",
        "tags": ["keywords"]
      }
    }
  ]
}
```

### 2.5 Vector Database Schema

**Upstash Vector Collection: "digital-twin-profile"**

| Field | Type | Purpose |
|-------|------|---------|
| `id` | string | Unique content chunk identifier |
| `vector` | float[] | 1024-dim embedding from mxbai-embed-large-v1 |
| `metadata.title` | string | Content chunk title |
| `metadata.type` | string | Category (skills/experience/projects) |
| `metadata.content` | string | Full text content |
| `metadata.category` | string | High-level classification |
| `metadata.tags` | string[] | Keywords for filtering |

**Current Database Status:**
- **Total Vectors:** 14 content chunks
- **Embedding Model:** mxbai-embed-large-v1 (1024 dimensions)
- **Index Type:** Automatic (Upstash-managed)
- **Query Latency:** ~200-500ms

### 2.6 Query Processing Workflow

```
1. User Question Input
   ↓
2. Question Classification
   - Technical (skills/tools)
   - Behavioral (STAR)
   - Experience (projects)
   - Cultural (values/interests)
   ↓
3. Query Enhancement (Optional)
   - Add context keywords
   - Expand synonyms
   - Focus area detection
   ↓
4. Vector Search (Upstash)
   - Semantic similarity search
   - Top-K retrieval (3-5 results)
   - Metadata filtering by category
   ↓
5. Context Assembly
   - Combine search results
   - Structure for LLM prompt
   - Add question context
   ↓
6. LLM Response Generation (Groq)
   - First-person narrative
   - STAR format (if behavioral)
   - Professional tone
   ↓
7. Response Delivery
   - Format for interview context
   - Include relevant examples
   - Add specific metrics
```

### 2.7 Multi-Platform Deployment Strategy

#### **Platform 1: Local Development (localhost:3000)**
- **Purpose:** Testing and development
- **Access:** VS Code integrated terminal
- **Use Case:** Profile updates and debugging

#### **Platform 2: VS Code GitHub Copilot**
- **Purpose:** Development-time assistance
- **Configuration:** `.vscode/mcp.json`
- **Use Case:** Technical interview prep, code reviews

#### **Platform 3: Claude Desktop**
- **Purpose:** Natural conversation practice
- **Configuration:** `claude_desktop_config.json`
- **Bridge:** `mcp-bridge.js` (stdio-to-HTTP)
- **Use Case:** Behavioral interview simulation

#### **Platform 4: Production Web (Vercel)**
- **Purpose:** 24/7 public access
- **URL:** Portfolio website with chat interface
- **Use Case:** Recruiter interactions, portfolio showcase

#### **Platform 5: Portfolio Application**
- **Purpose:** Public-facing professional showcase
- **Integration:** NEXT_PUBLIC_MCP_SERVER_URL environment variable
- **Use Case:** Live digital twin demonstration

---

## 3. TECHNICAL SPECIFICATIONS 🔧

### 3.1 Performance Requirements

| Metric | Target | Current |
|--------|--------|---------|
| Query Latency | < 3 seconds | ~2-3 seconds |
| Vector Search | < 500ms | ~200-500ms |
| LLM Generation | < 2 seconds | ~1-2 seconds |
| Uptime | 99.5% | 99.9% (Vercel) |
| Concurrent Users | 10+ | Scalable |

### 3.2 Data Quality Standards

- **STAR Achievements:** Minimum 15 formatted stories
- **Content Chunks:** 50+ searchable pieces (target)
- **Embedding Quality:** Semantic relevance score > 0.7
- **Response Accuracy:** Manual validation required

### 3.3 Security & Privacy

- **API Keys:** Stored in environment variables (not in code)
- **Data Access:** No PII exposed in public endpoints
- **HTTPS:** All production traffic encrypted
- **CORS:** Configured for authorized origins only

### 3.4 Scalability Considerations

- **Horizontal Scaling:** Vercel serverless functions auto-scale
- **Database:** Upstash Vector handles 10K+ queries/month (free tier)
- **Caching:** Future implementation with Upstash Redis
- **CDN:** Global distribution via Vercel edge network

---

## 4. INTEGRATION ARCHITECTURE

### 4.1 Component Interaction Diagram

```
┌──────────────────────────────────────────────────────────────┐
│                    CLIENT APPLICATIONS                        │
│  ┌────────────┐  ┌────────────┐  ┌──────────────┐           │
│  │ VS Code    │  │ Claude     │  │ Portfolio    │           │
│  │ Copilot    │  │ Desktop    │  │ Website      │           │
│  └─────┬──────┘  └─────┬──────┘  └──────┬───────┘           │
└────────┼───────────────┼────────────────┼───────────────────┘
         │               │                │
         │ HTTP/MCP      │ stdio/HTTP     │ HTTPS/REST
         │               │                │
┌────────▼───────────────▼────────────────▼───────────────────┐
│              MCP SERVER (Next.js on Vercel)                  │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  API Route: /api/mcp (JSON-RPC 2.0)                  │   │
│  │  Methods: ping, query, health, stats, capabilities   │   │
│  └─────┬────────────────────────────────────────────────┘   │
│        │                                                      │
│  ┌─────▼──────────────────────────────────────────────┐     │
│  │  Server Actions (TypeScript)                       │     │
│  │  - Query processing                                │     │
│  │  - Context assembly                                │     │
│  │  - Response formatting                             │     │
│  └─────┬──────────────────────────────────────────────┘     │
└────────┼──────────────────────────────────────────────────── ┘
         │
┌────────▼──────────────────────────────────────────────────┐
│              EXTERNAL SERVICES                             │
│  ┌──────────────────┐         ┌──────────────────────┐    │
│  │ Upstash Vector   │         │ Groq API             │    │
│  │ - Vector search  │         │ - LLM generation     │    │
│  │ - Embeddings     │         │ - llama-3.1-8b       │    │
│  │ - Metadata       │         │ - Fast inference     │    │
│  └──────────────────┘         └──────────────────────┘    │
└───────────────────────────────────────────────────────────┘
```

### 4.2 Data Flow for Recruiter Query

**Example: "Tell me about your web development experience"**

```
1. Recruiter asks question via Portfolio Website
   ↓
2. HTTPS POST to MCP server /api/mcp endpoint
   {
     "jsonrpc": "2.0",
     "method": "query",
     "params": { "question": "Tell me about your web development experience" },
     "id": 1
   }
   ↓
3. MCP server receives and processes
   - Validates JSON-RPC format
   - Extracts question parameter
   ↓
4. Vector Search (Upstash)
   - Semantic search for "web development experience"
   - Returns top 3-5 relevant chunks:
     * Web Development Skills chunk
     * Online Credential Request System project
     * Academic Project Experience
   ↓
5. Context Assembly
   - Combine retrieved chunks
   - Add STAR methodology prompt
   - Structure for first-person response
   ↓
6. LLM Generation (Groq)
   - Process context + question
   - Generate interview-optimized response
   - Format with specific examples
   ↓
7. Response Return
   {
     "jsonrpc": "2.0",
     "result": {
       "answer": "I have 2 years of web development experience...",
       "sources": [/* metadata */],
       "confidence": 0.92
     },
     "id": 1
   }
   ↓
8. Display to Recruiter
   - Portfolio website renders response
   - Professional formatting applied
```

---

## 5. SYSTEM CAPABILITIES & LIMITATIONS

### 5.1 Current Capabilities ✅

1. **Multi-Platform Access**
   - VS Code Copilot integration
   - Claude Desktop conversation interface
   - Public portfolio website
   - Production MCP API

2. **Intelligent Query Processing**
   - Semantic search across professional profile
   - Context-aware response generation
   - Interview-optimized formatting
   - STAR methodology application

3. **24/7 Availability**
   - Vercel serverless deployment
   - Global CDN distribution
   - Automatic scaling
   - Zero downtime updates

4. **Professional Profile Management**
   - Structured JSON data format
   - Vector embeddings for search
   - Metadata tagging and filtering
   - Easy content updates

### 5.2 Known Limitations ⚠️

1. **Content Coverage**
   - Currently 14 content chunks (target: 50+)
   - Limited STAR achievements (need 15+)
   - Some gaps in work experience details

2. **Query Sophistication**
   - Basic query processing (no advanced enhancement)
   - Limited context memory (no conversation history)
   - Single-turn interactions only

3. **Response Quality**
   - Dependent on profile data quality
   - May hallucinate if information missing
   - Limited personalization for specific companies

4. **Platform Constraints**
   - Claude Desktop requires paid plan for MCP
   - VS Code MCP still in preview
   - Portfolio app requires manual deployment

### 5.3 Future Enhancements 🚀

1. **Advanced Features (Week 6-8)**
   - Conversational memory and context
   - Company-specific response tailoring
   - Interview feedback and scoring
   - Multi-language support

2. **Performance Optimization**
   - Response caching with Upstash Redis
   - Query preprocessing with LLM
   - Response post-processing enhancement
   - A/B testing for response quality

3. **Analytics & Monitoring**
   - Query logging and analysis
   - Response quality metrics
   - User interaction tracking
   - Performance dashboards

---

## 6. QUALITY ASSURANCE & TESTING

### 6.1 Testing Strategy

**Unit Tests:**
- Vector search functionality
- Response generation accuracy
- API endpoint validation
- Error handling robustness

**Integration Tests:**
- End-to-end query workflows
- Multi-platform compatibility
- External service connectivity
- Performance benchmarks

**User Acceptance Tests:**
- Recruiter scenario simulations
- Interview question coverage
- Response quality evaluation
- Platform usability assessment

### 6.2 Success Metrics

| Metric | Target | Measurement |
|--------|--------|-------------|
| Response Relevance | > 85% | Manual evaluation |
| Query Coverage | 95%+ questions | Test question bank |
| Latency | < 3 seconds | Automated monitoring |
| Uptime | 99.5%+ | Vercel analytics |
| User Satisfaction | 4.5/5 | Feedback surveys |

---

## 7. DEPLOYMENT & OPERATIONS

### 7.1 Deployment Pipeline

```
Local Development → GitHub Push → Vercel Build → Production Deploy
         ↓              ↓              ↓              ↓
    localhost:3000   Git commit   Automated CI   Global CDN
    Testing          Version      Build & Test   Live system
```

### 7.2 Monitoring & Maintenance

**Automated Monitoring:**
- Vercel deployment status
- API response times
- Error rates and logs
- Upstash usage metrics

**Manual Monitoring:**
- Response quality reviews
- Profile content updates
- User feedback collection
- Interview simulation testing

### 7.3 Update Procedures

**Profile Updates:**
1. Edit `digitaltwin.json` locally
2. Run embedding script: `python embed_digitaltwin.py`
3. Verify vector database updates
4. Test queries locally
5. Commit and push to GitHub
6. Automatic Vercel redeployment

**Code Updates:**
1. Make changes in Next.js codebase
2. Test locally with `pnpm dev`
3. Run linting: `pnpm lint`
4. Commit and push to GitHub
5. Automatic CI/CD pipeline
6. Production deployment

---

## 8. CONCLUSION

This digital twin system architecture provides a robust foundation for AI-powered interview preparation and recruiter interactions. The system successfully integrates:

✅ **Modern RAG Technology**: Upstash Vector + Groq LLM  
✅ **Multi-Platform Access**: VS Code, Claude Desktop, Web  
✅ **Production Deployment**: 24/7 Vercel hosting  
✅ **Scalable Infrastructure**: Serverless and cloud-native

**Current Status:** System operational and ready for Week 6-8 enhancements  
**Next Steps:** Expand professional profile with 15+ STAR achievements

---

**Document Version:** 1.0  
**Last Updated:** November 18, 2025  
**Author:** Micaela Duran  
**Course:** Digital Twin Workshop - Week 5 Deliverable
