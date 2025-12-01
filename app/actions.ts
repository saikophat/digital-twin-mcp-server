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
 * AGGRESSIVELY clean response to remove ALL source references
 */
function cleanResponse(text: string): string {
  // Remove "Sources:" and everything after it (case insensitive)
  text = text.replace(/\n*\s*Sources?:\s*[\s\S]*$/gi, '');
  
  // Remove "Micaela's Profile" references
  text = text.replace(/\n*\s*\*\s*Micaela'?s?\s+Profile[\s\S]*$/gi, '');
  
  // Remove bullet points with "confidence" or percentages
  text = text.replace(/\n*\s*[\*\-•]\s*.*?confidence.*?$/gim, '');
  text = text.replace(/\n*\s*[\*\-•]\s*.*?\d+%.*?$/gim, '');
  
  // Remove any line starting with "Reference" or "Citation"
  text = text.replace(/\n*\s*References?:\s*[\s\S]*$/gi, '');
  text = text.replace(/\n*\s*Citations?:\s*[\s\S]*$/gi, '');
  
  // Remove multiple consecutive newlines
  text = text.replace(/\n{3,}/g, '\n\n');
  
  return text.trim();
}

/**
 * Format response based on question type - FORCE bullet format for skills
 */
function formatResponse(question: string, rawAnswer: string): string {
  const lowerQ = question.toLowerCase();
  
  // Skills question - ALWAYS return our formatted version (NEVER use AI response)
  // Match ANY question containing "skill" or similar terms
  if (lowerQ.includes('skill') || lowerQ.includes('technical') || lowerQ.includes('abilities') || 
      lowerQ.includes('competenc') || lowerQ.includes('what are your') || lowerQ.includes('what can you')) {
    return `I'm excited to share my skills with you!

**Web Technologies:**
- HTML
- CSS
- Tailwind CSS
- PHP

**Frameworks:**
- Next.js
- React
- Node.js

**Databases:**
- MySQL
- SQL
- Upstash

**Programming Languages:**
- Python
- PHP
- JavaScript

**AI/ML:**
- RAG Systems
- Groq
- AI/ML integration

**Design Tools:**
- Adobe Photoshop
- Adobe Premiere
- Figma
- Canva

**Development Tools:**
- Xampp
- Github
- Vercel
- VS Code Insiders
- v0.app

**Soft Skills:**
- Creativity & attention to detail
- Problem-solving & communication
- Time management
- Customer service
- Adaptability & multitasking
- Project documentation
- Entrepreneurship

I'm a quick learner who enjoys staying up-to-date with the latest technologies!`;
  }
  
  // For ALL other questions, aggressively clean sources
  return cleanResponse(rawAnswer);
}

/**
 * Query the digital twin using RAG
 * Matches the Python implementation exactly
 * Updated: Force bullet format for skills, remove all sources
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
    const prompt = `Based on the following information, answer the question.
Speak in first person.

Your Information:
${context}

Question: ${question}

IMPORTANT: Format your response with proper markdown:
- Use "**" for bold headings
- Use "-" for bullet points
- Group related items under clear section headings
- Keep responses concise and well-organized`

    const groq = getGroqClient()
    const completion = await groq.chat.completions.create({
      messages: [
        {
          role: "system",
          content: `You are Micaela Duran. Answer in first person as Micaela.

ABSOLUTE RULES - VIOLATION WILL FAIL:
1. DO NOT write "Sources:", "References:", "Citations:", or "Micaela's Profile"
2. DO NOT add confidence scores, percentages, or metadata
3. DO NOT list sources at the end
4. Just answer the question naturally in 2-4 sentences
5. Be conversational, friendly, and direct

Answer as if you're in a casual interview conversation.`,
        },
        {
          role: "user",
          content: prompt,
        },
      ],
      model: "llama-3.1-8b-instant",
      temperature: 0.3,
      max_tokens: 400,
    })

    const rawAnswer = completion.choices[0]?.message?.content || "Unable to generate response."
    
    // DEBUG: Log what we're getting
    console.log("=== DEBUG ===");
    console.log("Question:", question);
    console.log("Raw AI Answer:", rawAnswer);
    
    // Format response based on question type and clean sources
    const finalAnswer = formatResponse(question, rawAnswer);
    
    console.log("Final Answer:", finalAnswer);
    console.log("=============");

    return {
      answer: finalAnswer,
      relevantChunks: [],  // Return empty array to prevent sources from showing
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
