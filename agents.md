# Digital Twin MCP Server Project Instructions

## Project Overview
Build an MCP server using the roll dice pattern to create a digital twin assistant that can answer questions about a person's professional profile using RAG (Retrieval-Augmented Generation).

## Reference Repositories
- **Pattern Reference**: https://github.com/gocallum/rolldice-mcpserver.git
  - Roll dice MCP server - use same technology and pattern for our MCP server
- **Logic Reference**: https://github.com/gocallum/binal_digital-twin_py.git
  - Python code using Upstash Vector for RAG search with Groq and LLaMA for generations

## Core Functionality
- MCP server accepts user questions about the person's professional background
- Create server actions that search Upstash Vector database and return RAG results
- Search logic must match the Python version exactly

## Existing RAG Implementation
Your Python RAG system is located at: `C:\Users\User\Documents\digital-twin-workshop\`

**Key Components:**
1. **digitaltwin.json** - Contains 14 content chunks with:
   - Personal summary and education
   - Technical skills (HTML, CSS, JavaScript, Adobe tools)
   - Projects (Online Credential Request System, Digital Art Gallery)
   - Career goals and strengths
   - Each chunk has: id, title, type, content, metadata

2. **digitaltwin_rag.py** - Python implementation that:
   - Uses Upstash Vector with built-in embeddings
   - Queries with `index.query(data=question, top_k=3, include_metadata=True)`
   - Generates responses using Groq (llama-3.1-8b-instant model)
   - Returns first-person interview-style answers

3. **Database Status**: 14 content chunks already embedded in Upstash Vector

## RAG Query Flow (Match this exactly)
1. User asks question
2. Semantic search: `index.query({ data: question, topK: 3, includeMetadata: true })`
3. Extract metadata from results (title, content, score)
4. Build context from top documents
5. Send to Groq with system prompt: "You are an AI digital twin. Answer as if you are the person, speaking in first person"
6. Return natural, conversational response

## Environment Variables (.env.local)
```
UPSTASH_VECTOR_REST_URL=your_upstash_vector_url
UPSTASH_VECTOR_REST_TOKEN=your_upstash_vector_token
GROQ_API_KEY=your_groq_api_key
```
**Note**: These are already configured in your .env.local file. Never commit actual API keys to Git!

## Technical Requirements
- **Framework**: Next.js 15.5.3+ (use latest available)
- **Package Manager**: Always use pnpm (never npm or yarn)
- **Commands**: Always use Windows PowerShell commands
- **Type Safety**: Enforce strong TypeScript type safety throughout
- **Architecture**: Always use server actions where possible
- **Styling**: Use globals.css instead of inline styling
- **UI Framework**: ShadCN with dark mode theme
- **Focus**: Prioritize MCP functionality over UI - UI is primarily for MCP server configuration

## Setup Commands
```bash
pnpm dlx shadcn@latest init
```
Reference: https://ui.shadcn.com/docs/installation/next

## Upstash Vector Integration

### Key Documentation
- Getting Started: https://upstash.com/docs/vector/overall/getstarted
- Embedding Models: https://upstash.com/docs/vector/features/embeddingmodels
- TypeScript SDK: https://upstash.com/docs/vector/sdks/ts/getting-started

### Example Implementation
```typescript
import { Index } from "@upstash/vector"

const index = new Index({
  url: process.env.UPSTASH_VECTOR_REST_URL!,
  token: process.env.UPSTASH_VECTOR_REST_TOKEN!,
})

// RAG search example
await index.query({
  data: "What is Upstash?",
  topK: 3,
  includeMetadata: true,
})
```

## Groq Integration

### Key Documentation
- Groq SDK: https://www.npmjs.com/package/groq-sdk
- API Reference: https://console.groq.com/docs/quickstart

### Example Implementation
```typescript
import Groq from "groq-sdk"

const groq = new Groq({
  apiKey: process.env.GROQ_API_KEY!,
})

const completion = await groq.chat.completions.create({
  messages: [
    {
      role: "system",
      content: "You are an AI digital twin. Answer questions as if you are the person, speaking in first person about your background, skills, and experience."
    },
    {
      role: "user",
      content: prompt
    }
  ],
  model: "llama-3.1-8b-instant",
  temperature: 0.7,
  max_tokens: 500
})

const response = completion.choices[0].message.content
```

## Additional Useful Resources
- Add any other relevant documentation links as needed
- Include specific API references for integrations
- Reference MCP protocol specifications
- Add deployment and testing guidelines

---

**Note**: This file provides context for GitHub Copilot to generate accurate, project-specific code suggestions. Keep it updated as requirements evolve.
