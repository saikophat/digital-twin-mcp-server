import { NextRequest, NextResponse } from "next/server"
import { queryDigitalTwin, getDatabaseStats, healthCheck } from "@/app/actions"

/**
 * MCP Server API Endpoint
 * Implements JSON-RPC 2.0 protocol for Model Context Protocol
 */

interface JSONRPCRequest {
  jsonrpc: "2.0"
  method: string
  params?: any
  id: string | number
}

interface JSONRPCResponse {
  jsonrpc: "2.0"
  result?: any
  error?: {
    code: number
    message: string
    data?: any
  }
  id: string | number
}

export async function POST(request: NextRequest) {
  try {
    const body: JSONRPCRequest = await request.json()

    // Validate JSON-RPC 2.0 format
    if (body.jsonrpc !== "2.0") {
      return NextResponse.json({
        jsonrpc: "2.0",
        error: {
          code: -32600,
          message: "Invalid Request: jsonrpc must be '2.0'",
        },
        id: body.id || null,
      })
    }

    // Handle different MCP methods
    let result: any

    switch (body.method) {
      case "ping":
        // Simple ping for testing connectivity
        result = { status: "pong", timestamp: new Date().toISOString() }
        break

      case "query":
        // Query digital twin with RAG
        if (!body.params?.question) {
          return NextResponse.json({
            jsonrpc: "2.0",
            error: {
              code: -32602,
              message: "Invalid params: 'question' is required",
            },
            id: body.id,
          })
        }
        result = await queryDigitalTwin(body.params.question)
        break

      case "health":
        // Get server health status
        result = await healthCheck()
        break

      case "stats":
        // Get database statistics
        result = await getDatabaseStats()
        break

      case "capabilities":
        // Return MCP server capabilities
        result = {
          name: "Digital Twin MCP Server",
          version: "1.0.0",
          description: "RAG-powered digital twin for interview preparation",
          methods: [
            {
              name: "ping",
              description: "Test server connectivity",
              params: [],
            },
            {
              name: "query",
              description: "Query digital twin using RAG",
              params: [
                {
                  name: "question",
                  type: "string",
                  required: true,
                  description: "Question to ask the digital twin",
                },
              ],
            },
            {
              name: "health",
              description: "Get server health status",
              params: [],
            },
            {
              name: "stats",
              description: "Get vector database statistics",
              params: [],
            },
            {
              name: "capabilities",
              description: "Get server capabilities",
              params: [],
            },
          ],
          profile: {
            name: "Micaela Duran",
            title: "BSIT Web Development Student",
            location: "Solana, Philippines",
            vectorCount: 14,
          },
        }
        break

      default:
        return NextResponse.json({
          jsonrpc: "2.0",
          error: {
            code: -32601,
            message: `Method not found: ${body.method}`,
            data: {
              availableMethods: ["ping", "query", "health", "stats", "capabilities"],
            },
          },
          id: body.id,
        })
    }

    // Return successful response
    const response: JSONRPCResponse = {
      jsonrpc: "2.0",
      result,
      id: body.id,
    }

    return NextResponse.json(response)
  } catch (error) {
    console.error("MCP API Error:", error)

    return NextResponse.json({
      jsonrpc: "2.0",
      error: {
        code: -32603,
        message: "Internal error",
        data: {
          error: error instanceof Error ? error.message : "Unknown error",
        },
      },
      id: null,
    })
  }
}

// Handle GET requests for testing
export async function GET() {
  return NextResponse.json({
    name: "Digital Twin MCP Server",
    version: "1.0.0",
    status: "running",
    description: "RAG-powered digital twin for interview preparation",
    endpoints: {
      POST: "/api/mcp",
    },
    methods: ["ping", "query", "health", "stats", "capabilities"],
    documentation: "Send POST requests with JSON-RPC 2.0 format",
  })
}
