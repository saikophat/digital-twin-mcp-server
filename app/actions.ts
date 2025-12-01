"use server"

import { Index } from "@upstash/vector"
import Groq from "groq-sdk"

// Initialize Upstash Vector client
const getVectorIndex = () => {
  return new Index({
    url: process.env.UPSTASH_VECTOR_REST_URL!,
    token: process.env.UPSTASH_VECTOR_REST_TOKEN!,
  })
}

// Initialize Groq client
const getGroqClient = () => {
  return new Groq({
    apiKey: process.env.GROQ_API_KEY!,
  })
}

// Type definitions
interface QueryResult {
  id: string
  score: number
  metadata?: {
    title?: string
    content?: string
    type?: string
    category?: string
  }
}

interface RAGResponse {
  answer: string
  relevantChunks: {
    title: string
    content: string
    score: number
  }[]
  error?: string
}

/**
 * Query the digital twin using RAG
 * Matches the Python implementation exactly
 */
export async function queryDigitalTwin(question: string): Promise<RAGResponse> {
  try {
    if (!question || question.trim().length === 0) {
      return {
        answer: "Please provide a question.",
        relevantChunks: [],
        error: "Empty question"
      }
    }

    // Step 1: Query vector database
    const index = getVectorIndex()
    const results = await index.query({
      data: question,
      topK: 3,
      includeMetadata: true,
    })

    if (!results || results.length === 0) {
      return {
        answer: "I don't have specific information about that topic.",
        relevantChunks: [],
      }
    }

    // Step 2: Extract relevant content
    const topDocs: string[] = []
    const relevantChunks = results.map((result: any) => {
      const metadata = result.metadata || {}
      const title = metadata.title || "Information"
      const content = metadata.content || ""
      const score = result.score

      if (content) {
        topDocs.push(`${title}: ${content}`)
      }

      return {
        title: String(title),
        content: String(content),
        score: Number(score),
      }
    })

    if (topDocs.length === 0) {
      return {
        answer: "I found some information but couldn't extract details.",
        relevantChunks: [],
      }
    }

    // Step 3: Generate response with Groq
    const context = topDocs.join("\n\n")
    const prompt = `Based on the following information about yourself, answer the question.
Speak in first person as if you are describing your own background.

Your Information:
${context}

Question: ${question}

Provide a helpful, professional response:`

    const groq = getGroqClient()
    const completion = await groq.chat.completions.create({
      messages: [
        {
          role: "system",
          content: "You are an AI digital twin. Answer questions as if you are the person, speaking in first person about your background, skills, and experience.",
        },
        {
          role: "user",
          content: prompt,
        },
      ],
      model: "llama-3.1-8b-instant",
      temperature: 0.7,
      max_tokens: 500,
    })

    const answer = completion.choices[0]?.message?.content || "Unable to generate response."

    return {
      answer,
      relevantChunks,
    }
  } catch (error) {
    console.error("Error querying digital twin:", error)
    return {
      answer: "An error occurred while processing your question.",
      relevantChunks: [],
      error: error instanceof Error ? error.message : "Unknown error",
    }
  }
}

/**
 * Get database statistics
 */
export async function getDatabaseStats() {
  try {
    const index = getVectorIndex()
    const info = await index.info()
    
    return {
      vectorCount: info.vectorCount || 0,
      dimension: info.dimension || 0,
      pendingVectorCount: info.pendingVectorCount || 0,
    }
  } catch (error) {
    console.error("Error getting database stats:", error)
    return {
      vectorCount: 0,
      dimension: 0,
      pendingVectorCount: 0,
      error: error instanceof Error ? error.message : "Unknown error",
    }
  }
}

/**
 * Health check for the MCP server
 */
export async function healthCheck() {
  try {
    const hasUpstashUrl = !!process.env.UPSTASH_VECTOR_REST_URL
    const hasUpstashToken = !!process.env.UPSTASH_VECTOR_REST_TOKEN
    const hasGroqKey = !!process.env.GROQ_API_KEY

    const stats = await getDatabaseStats()

    return {
      status: hasUpstashUrl && hasUpstashToken && hasGroqKey ? "healthy" : "unhealthy",
      checks: {
        upstashUrl: hasUpstashUrl,
        upstashToken: hasUpstashToken,
        groqKey: hasGroqKey,
        vectorDatabase: stats.vectorCount > 0,
      },
      vectorCount: stats.vectorCount,
    }
  } catch (error) {
    return {
      status: "unhealthy",
      error: error instanceof Error ? error.message : "Unknown error",
    }
  }
}
