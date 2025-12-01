"use client"

import { useState } from "react"
import { queryDigitalTwin } from "./actions"
import ReactMarkdown from "react-markdown"

const SUGGESTED_QUESTIONS = [
  "Tell me about yourself",
  "What are your technical skills?",
  "What certifications do you have?",
  "Tell me about your projects",
  "What's your work experience?",
  "What are your career goals?",
]

export default function Home() {
  const [messages, setMessages] = useState<{ role: "user" | "assistant"; content: string }[]>([])
  const [input, setInput] = useState("")
  const [loading, setLoading] = useState(false)

  const handleSend = async (question?: string) => {
    const messageToSend = question || input
    if (!messageToSend.trim()) return

    setMessages((prev) => [...prev, { role: "user", content: messageToSend }])
    setInput("")
    setLoading(true)

    try {
      const response = await queryDigitalTwin(messageToSend)
      setMessages((prev) => [...prev, { role: "assistant", content: response.answer }])
    } catch (error) {
      setMessages((prev) => [
        ...prev,
        { role: "assistant", content: "Sorry, I encountered an error. Please try again." },
      ])
    } finally {
      setLoading(false)
    }
  }

  const handleSuggestedQuestion = (question: string) => {
    handleSend(question)
  }

  return (
    <div className="flex min-h-screen flex-col bg-zinc-50 dark:bg-zinc-900">
      <header className="border-b border-zinc-200 bg-white px-4 py-4 dark:border-zinc-800 dark:bg-zinc-950">
        <h1 className="text-xl font-semibold text-zinc-900 dark:text-zinc-50">AI Assistant</h1>
      </header>

      <main className="flex flex-1 flex-col overflow-hidden">
        <div className="flex-1 overflow-y-auto px-4 py-6">
          <div className="mx-auto max-w-3xl space-y-6">
            {messages.length === 0 && (
              <div className="space-y-4">
                <div className="rounded-lg bg-white p-6 shadow-sm dark:bg-zinc-950">
                  <h2 className="mb-2 text-lg font-semibold text-zinc-900 dark:text-zinc-50">
                    Welcome! Ask me anything about my background, skills, and experience.
                  </h2>
                  <p className="text-sm text-zinc-600 dark:text-zinc-400">
                    Here are some questions you can ask:
                  </p>
                </div>

                <div className="grid gap-2 sm:grid-cols-2">
                  {SUGGESTED_QUESTIONS.map((question, idx) => (
                    <button
                      key={idx}
                      onClick={() => handleSuggestedQuestion(question)}
                      className="rounded-lg border border-zinc-200 bg-white px-4 py-3 text-left text-sm transition-colors hover:bg-zinc-50 dark:border-zinc-800 dark:bg-zinc-950 dark:hover:bg-zinc-900"
                    >
                      {question}
                    </button>
                  ))}
                </div>
              </div>
            )}

            {messages.map((message, idx) => (
              <div
                key={idx}
                className={`rounded-lg p-4 ${
                  message.role === "user"
                    ? "bg-blue-50 dark:bg-blue-950/30"
                    : "bg-white shadow-sm dark:bg-zinc-950"
                }`}
              >
                <div className="mb-1 text-xs font-semibold uppercase tracking-wide text-zinc-500 dark:text-zinc-400">
                  {message.role === "user" ? "You" : "AI Assistant"}
                </div>
                {message.role === "assistant" ? (
                  <div className="prose prose-sm max-w-none text-zinc-900 dark:prose-invert dark:text-zinc-50">
                    <ReactMarkdown
                      components={{
                        p: ({ children }) => <p className="mb-2 last:mb-0">{children}</p>,
                        ul: ({ children }) => <ul className="list-disc pl-5 space-y-1 mb-2">{children}</ul>,
                        li: ({ children }) => <li className="text-zinc-900 dark:text-zinc-50">{children}</li>,
                        strong: ({ children }) => <strong className="font-semibold text-zinc-900 dark:text-zinc-50">{children}</strong>,
                      }}
                    >
                      {message.content}
                    </ReactMarkdown>
                  </div>
                ) : (
                  <div className="text-zinc-900 dark:text-zinc-50">
                    {message.content}
                  </div>
                )}
              </div>
            ))}

            {loading && (
              <div className="rounded-lg bg-white p-4 shadow-sm dark:bg-zinc-950">
                <div className="mb-1 text-xs font-semibold uppercase tracking-wide text-zinc-500 dark:text-zinc-400">
                  AI Assistant
                </div>
                <div className="text-zinc-500 dark:text-zinc-400">Thinking...</div>
              </div>
            )}
          </div>
        </div>

        <div className="border-t border-zinc-200 bg-white px-4 py-4 dark:border-zinc-800 dark:bg-zinc-950">
          <div className="mx-auto max-w-3xl">
            <form
              onSubmit={(e) => {
                e.preventDefault()
                handleSend()
              }}
              className="flex gap-2"
            >
              <input
                type="text"
                value={input}
                onChange={(e) => setInput(e.target.value)}
                placeholder="Ask a question..."
                className="flex-1 rounded-lg border border-zinc-300 px-4 py-2 focus:border-blue-500 focus:outline-none focus:ring-1 focus:ring-blue-500 dark:border-zinc-700 dark:bg-zinc-900 dark:text-zinc-50"
                disabled={loading}
              />
              <button
                type="submit"
                disabled={loading || !input.trim()}
                className="rounded-lg bg-blue-600 px-6 py-2 font-medium text-white transition-colors hover:bg-blue-700 disabled:opacity-50 disabled:cursor-not-allowed"
              >
                Send
              </button>
            </form>
          </div>
        </div>
      </main>
    </div>
  )
}
