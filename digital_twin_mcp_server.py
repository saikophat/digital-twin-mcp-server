"""
Digital Twin MCP Server - RAG System
Provides semantic search and AI-powered responses about your professional background
"""

import os
import json
from dotenv import load_dotenv
from upstash_vector import Index
from groq import Groq

# Load environment variables
load_dotenv()

class DigitalTwinRAG:
    """RAG System for querying professional digital twin data"""
    
    def __init__(self):
        """Initialize the RAG system with Upstash Vector and Groq"""
        # Initialize Upstash Vector Index
        self.index = Index(
            url=os.getenv('UPSTASH_VECTOR_REST_URL'),
            token=os.getenv('UPSTASH_VECTOR_REST_TOKEN')
        )
        
        # Initialize Groq client
        self.groq_client = Groq(
            api_key=os.getenv('GROQ_API_KEY')
        )
        
        # Load original data for additional context
        self.load_digital_twin_data()
        
    def load_digital_twin_data(self):
        """Load the original digital twin JSON for reference"""
        try:
            with open('digitaltwin.json', 'r', encoding='utf-8') as f:
                self.data = json.load(f)
                self.name = self.data.get('personal', {}).get('name', 'Unknown')
        except Exception as e:
            print(f"Warning: Could not load digitaltwin.json: {e}")
            self.data = {}
            self.name = "Unknown"
    
    def semantic_search(self, query, top_k=5):
        """
        Perform semantic search on the vector database
        Returns most relevant chunks based on the query
        """
        try:
            results = self.index.query(
                data=query,
                top_k=top_k,
                include_metadata=True
            )
            return results
        except Exception as e:
            print(f"Error during semantic search: {e}")
            return []
    
    def generate_response(self, query, context_chunks):
        """
        Generate AI response using Groq with retrieved context
        """
        # Build context from retrieved chunks
        context = "\n\n".join([
            f"Context {i+1}: {chunk.metadata.get('text', chunk.data) if hasattr(chunk, 'data') else chunk}"
            for i, chunk in enumerate(context_chunks)
        ])
        
        # Create prompt for Groq
        system_prompt = f"""You are an AI assistant representing {self.name}'s professional digital twin.
You have access to comprehensive information about their background, skills, experience, and career goals.

Respond to questions naturally and conversationally, as if you are {self.name} in an interview.
Use the provided context to give accurate, specific answers with examples and metrics when available.
If using STAR format for behavioral questions, structure your response clearly.
Be confident but honest about limitations and areas for growth."""

        user_prompt = f"""Based on the following context about {self.name}, please answer this question:

CONTEXT:
{context}

QUESTION: {query}

Please provide a natural, conversational response as if {self.name} is answering in an interview."""

        try:
            # Call Groq API
            chat_completion = self.groq_client.chat.completions.create(
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                model="mixtral-8x7b-32768",  # Fast and capable model
                temperature=0.7,
                max_tokens=1024
            )
            
            return chat_completion.choices[0].message.content
        except Exception as e:
            return f"Error generating response: {e}"
    
    def query(self, question, top_k=5):
        """
        Main query method: search + generate response
        """
        print(f"\n🔍 Question: {question}")
        print("━" * 60)
        
        # Semantic search
        print("Searching knowledge base...")
        results = self.semantic_search(question, top_k=top_k)
        
        if not results:
            return "I couldn't find relevant information to answer that question."
        
        print(f"✓ Found {len(results)} relevant chunks\n")
        
        # Generate response
        print("Generating response...")
        response = self.generate_response(question, results)
        
        print("━" * 60)
        print(f"💬 Response:\n{response}")
        print("━" * 60)
        
        return response
    
    def interactive_mode(self):
        """Run interactive Q&A session"""
        print("\n" + "="*60)
        print(f"🤖 Digital Twin RAG System - {self.name}")
        print("="*60)
        print("\nAsk me anything about my background, skills, or experience!")
        print("Type 'exit' or 'quit' to end the session.\n")
        
        while True:
            try:
                question = input("❓ Your question: ").strip()
                
                if question.lower() in ['exit', 'quit', 'q']:
                    print("\n👋 Thanks for chatting! Good luck with your interviews!")
                    break
                
                if not question:
                    continue
                
                self.query(question)
                print()
                
            except KeyboardInterrupt:
                print("\n\n👋 Session ended. Good luck!")
                break
            except Exception as e:
                print(f"❌ Error: {e}")

def test_rag_system():
    """Test the RAG system with sample questions"""
    print("\n" + "="*60)
    print("🧪 Testing Digital Twin RAG System")
    print("="*60)
    
    rag = DigitalTwinRAG()
    
    # Sample interview questions
    test_questions = [
        "What are your main technical skills?",
        "Tell me about your portfolio website project",
        "What are your career goals?",
        "What are your strengths?",
    ]
    
    for question in test_questions:
        rag.query(question, top_k=3)
        print("\n" + "-"*60 + "\n")
        input("Press Enter for next question...")

def main():
    """Main entry point"""
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == '--test':
        test_rag_system()
    else:
        rag = DigitalTwinRAG()
        rag.interactive_mode()

if __name__ == "__main__":
    main()
