# Digital Twin MCP Server - Implementation Guide

## ✅ What's Been Built

Your MCP server is now ready with the following components:

### 1. Server Actions (`app/actions.ts`)
- **`queryDigitalTwin(question)`** - Main RAG query function
  - Queries Upstash Vector database
  - Generates AI responses using Groq
  - Returns answer with relevant context chunks
  
- **`getDatabaseStats()`** - Get vector database statistics
  - Returns vector count, dimensions, pending vectors
  
- **`healthCheck()`** - Server health monitoring
  - Checks all environment variables
  - Verifies database connectivity

### 2. UI Page (`app/page.tsx`)
Create this file with the provided React component that includes:
- Interactive question input
- Real-time query processing
- Health check interface
- Database statistics display
- Example questions
- Relevant context display

### 3. Styling (`app/globals-custom.css`)
- Dark mode theme
- Card components
- Button styles
- Input fields
- Response displays

## 🚀 Getting Started

### 1. Complete the UI Setup

Copy this code to `app/page.tsx`:

```typescript
"use client"

import { useState } from "react"
import { queryDigitalTwin, healthCheck, getDatabaseStats } from "./actions"

export default function Home() {
  const [question, setQuestion] = useState("")
  const [answer, setAnswer] = useState("")
  const [relevantChunks, setRelevantChunks] = useState<any[]>([])
  const [loading, setLoading] = useState(false)
  const [health, setHealth] = useState<any>(null)
  const [stats, setStats] = useState<any>(null)

  const handleQuery = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!question.trim()) return

    setLoading(true)
    setAnswer("")
    setRelevantChunks([])

    try {
      const result = await queryDigitalTwin(question)
      setAnswer(result.answer)
      setRelevantChunks(result.relevantChunks)
    } catch (error) {
      setAnswer("An error occurred while processing your question.")
      console.error(error)
    } finally {
      setLoading(false)
    }
  }

  const checkHealth = async () => {
    const result = await healthCheck()
    setHealth(result)
  }

  const checkStats = async () => {
    const result = await getDatabaseStats()
    setStats(result)
  }

  return (
    <div className="min-h-screen bg-background p-8">
      <div className="max-w-4xl mx-auto space-y-8">
        {/* Header */}
        <div className="text-center space-y-2">
          <h1 className="text-4xl font-bold">Digital Twin MCP Server</h1>
          <p className="text-muted-foreground">
            Ask questions about Micaela's professional background
          </p>
        </div>

        {/* Health Check Section */}
        <div className="card">
          <div className="card-header">
            <h2 className="card-title">Server Status</h2>
          </div>
          <div className="card-content">
            <div className="flex gap-4">
              <button 
                onClick={checkHealth}
                className="btn btn-secondary"
              >
                Check Health
              </button>
              <button 
                onClick={checkStats}
                className="btn btn-secondary"
              >
                Get Database Stats
              </button>
            </div>
            
            {health && (
              <div className="mt-4 p-4 bg-muted rounded-lg">
                <p className="font-semibold">Status: {health.status}</p>
                <p>Vector Count: {health.vectorCount}</p>
                {health.checks && (
                  <div className="mt-2 text-sm">
                    <p>✓ Upstash URL: {health.checks.upstashUrl ? "✓" : "✗"}</p>
                    <p>✓ Upstash Token: {health.checks.upstashToken ? "✓" : "✗"}</p>
                    <p>✓ Groq API Key: {health.checks.groqKey ? "✓" : "✗"}</p>
                    <p>✓ Vector DB: {health.checks.vectorDatabase ? "✓" : "✗"}</p>
                  </div>
                )}
              </div>
            )}

            {stats && (
              <div className="mt-4 p-4 bg-muted rounded-lg">
                <p>Vector Count: {stats.vectorCount}</p>
                <p>Dimension: {stats.dimension}</p>
                <p>Pending Vectors: {stats.pendingVectorCount}</p>
              </div>
            )}
          </div>
        </div>

        {/* Query Section */}
        <div className="card">
          <div className="card-header">
            <h2 className="card-title">Ask a Question</h2>
          </div>
          <div className="card-content">
            <form onSubmit={handleQuery} className="space-y-4">
              <div>
                <label htmlFor="question" className="label">
                  Your Question
                </label>
                <input
                  id="question"
                  type="text"
                  value={question}
                  onChange={(e) => setQuestion(e.target.value)}
                  placeholder="e.g., What are your technical skills?"
                  className="input"
                  disabled={loading}
                />
              </div>
              <button 
                type="submit" 
                disabled={loading || !question.trim()}
                className="btn btn-primary"
              >
                {loading ? "Processing..." : "Ask Question"}
              </button>
            </form>

            {/* Answer Display */}
            {answer && (
              <div className="mt-6 space-y-4">
                <div className="response-card">
                  <h3 className="text-lg font-semibold mb-2">Answer:</h3>
                  <p className="text-foreground whitespace-pre-wrap">{answer}</p>
                </div>

                {/* Relevant Chunks */}
                {relevantChunks.length > 0 && (
                  <div className="space-y-2">
                    <h3 className="text-lg font-semibold">Relevant Context:</h3>
                    {relevantChunks.map((chunk, index) => (
                      <div key={index} className="chunk-card">
                        <p className="font-medium">{chunk.title}</p>
                        <p className="text-sm text-muted-foreground mt-1">
                          Relevance: {(chunk.score * 100).toFixed(1)}%
                        </p>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            )}
          </div>
        </div>

        {/* Example Questions */}
        <div className="card">
          <div className="card-header">
            <h2 className="card-title">Try These Questions:</h2>
          </div>
          <div className="card-content">
            <div className="grid gap-2">
              {[
                "What are your technical skills?",
                "Tell me about your projects",
                "What is your educational background?",
                "What are your career goals?",
                "Tell me about yourself",
              ].map((q) => (
                <button
                  key={q}
                  onClick={() => setQuestion(q)}
                  className="text-left p-3 rounded-lg bg-muted hover:bg-muted/80 transition-colors"
                >
                  {q}
                </button>
              ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}
```

### 2. Update globals.css

Add the custom styles by importing the custom CSS file, or merge the styles from `globals-custom.css` into your existing `globals.css`.

### 3. Start the Development Server

```powershell
cd C:\Users\User\Documents\mydigitaltwin
pnpm dev
```

### 4. Test the Server

Visit: http://localhost:3000

1. Click "Check Health" to verify all services are connected
2. Click "Get Database Stats" to see your 14 embedded vectors
3. Try the example questions or ask your own

## 🧪 Testing Checklist

- [ ] Health check shows "healthy" status
- [ ] All environment variables are detected (✓)
- [ ] Database stats show 14 vectors
- [ ] Can query with example questions
- [ ] Responses are in first-person
- [ ] Relevant chunks are displayed with scores
- [ ] Error handling works (try empty question)

## 🐛 Common Issues & Solutions

### TypeScript Errors

**Issue**: `Property 'metadata' does not exist on type 'QueryResult'`
**Solution**: The type is already defined in `actions.ts` with proper metadata interface

**Issue**: `Type 'undefined' is not assignable to type 'string'`
**Solution**: All environment variables use the `!` assertion operator

### Environment Variable Issues

**Issue**: Environment variables are undefined
**Solution**: 
1. Verify `.env.local` exists in project root
2. Restart the dev server after adding variables
3. Check variable names match exactly (case-sensitive)

### Runtime Errors

**Issue**: `fetch failed` or connection errors
**Solution**:
1. Verify Upstash URL is correct and accessible
2. Check Upstash token is valid
3. Ensure Groq API key is active

**Issue**: No results from vector search
**Solution**:
1. Verify vectors are embedded (check database stats)
2. Try more specific questions
3. Check if embeddings match query format

## 🚀 Next Steps

### 1. Run Linting
```powershell
pnpm lint
```

### 2. Enhance with GitHub Copilot

Use these prompts in VS Code:

**For Error Handling:**
```
@workspace Review the code in actions.ts and add comprehensive error handling with specific error messages for different failure scenarios
```

**For Performance:**
```
@workspace Optimize the queryDigitalTwin function to cache frequent queries and reduce API calls
```

**For Logging:**
```
@workspace Add detailed logging to track query performance and debug issues
```

**For Testing:**
```
@workspace Create test cases for the server actions to validate RAG functionality
```

### 3. Add Features

- Response streaming for real-time answers
- Query history storage
- Response rating system
- Multi-turn conversation support
- Export conversation transcripts

## 📊 Architecture

```
User Question
     ↓
queryDigitalTwin (Server Action)
     ↓
Upstash Vector Search (Semantic)
     ↓
Extract Top 3 Chunks
     ↓
Build Context Prompt
     ↓
Groq LLM Generation
     ↓
First-Person Response
     ↓
Return to UI
```

## 🎯 Success Metrics

Your MCP server is working correctly when:
- ✅ Health check returns "healthy"
- ✅ Database shows 14 vectors
- ✅ Queries return relevant answers in first-person
- ✅ Relevance scores are displayed (0-100%)
- ✅ Responses match your professional profile
- ✅ No TypeScript or linting errors

## 🔐 Security Notes

- Environment variables are server-side only
- API keys never exposed to client
- Server actions provide secure API layer
- Rate limiting recommended for production

## 📝 Maintenance

**Update Profile Data:**
1. Modify `digitaltwin.json` in Python project
2. Re-run `digitaltwin_rag.py` to re-embed
3. MCP server automatically uses updated data

**Monitor Performance:**
- Check database stats regularly
- Monitor Groq API usage
- Review query response times

Your MCP server is now ready for development! 🎉
