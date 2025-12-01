"""
Test script to verify v0 website connection to Upstash Vector Database
This simulates what your v0 app should be doing
"""

import os
import json
from dotenv import load_dotenv
from upstash_vector import Index
from groq import Groq

# Load environment variables
load_dotenv()

def test_connection():
    """Test the full RAG pipeline that your v0 app should use"""
    
    print("="*70)
    print("Testing v0 App Connection to Your Digital Twin Data")
    print("="*70)
    
    # Step 1: Test Upstash Vector Connection
    print("\n1. Testing Upstash Vector Database Connection...")
    try:
        index = Index(
            url=os.getenv('UPSTASH_VECTOR_REST_URL'),
            token=os.getenv('UPSTASH_VECTOR_REST_TOKEN')
        )
        
        info = index.info()
        print(f"   ✓ Connected successfully!")
        print(f"   ✓ Vector count: {info.vector_count}")
        print(f"   ✓ Dimension: {info.dimension}")
    except Exception as e:
        print(f"   ✗ Connection failed: {e}")
        return
    
    # Step 2: Test Vector Search
    print("\n2. Testing Vector Search (Semantic Query)...")
    try:
        test_query = "What are Micaela's technical skills?"
        results = index.query(
            data=test_query,
            top_k=3,
            include_metadata=True
        )
        
        print(f"   ✓ Query successful!")
        print(f"   ✓ Found {len(results)} relevant chunks")
        print(f"\n   Top result:")
        if results:
            print(f"   - Title: {results[0].metadata.get('title', 'N/A')}")
            print(f"   - Type: {results[0].metadata.get('type', 'N/A')}")
            print(f"   - Content: {results[0].metadata.get('content', '')[:100]}...")
    except Exception as e:
        print(f"   ✗ Query failed: {e}")
        return
    
    # Step 3: Test Groq API
    print("\n3. Testing Groq AI API Connection...")
    try:
        groq_client = Groq(api_key=os.getenv('GROQ_API_KEY'))
        
        # Build context from results
        context = "\n\n".join([
            result.metadata.get('content', '') 
            for result in results
        ])
        
        # Test AI generation
        completion = groq_client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "You are Micaela Duran's AI assistant. Answer questions about her background."
                },
                {
                    "role": "user",
                    "content": f"Based on this context:\n{context}\n\nQuestion: {test_query}"
                }
            ],
            model="llama-3.1-8b-instant",
            temperature=0.7,
            max_tokens=200
        )
        
        response = completion.choices[0].message.content
        print(f"   ✓ Groq API working!")
        print(f"\n   AI Response:")
        print(f"   {response}")
        
    except Exception as e:
        print(f"   ✗ Groq API failed: {e}")
        return
    
    # Step 4: Show connection details for v0 app
    print("\n" + "="*70)
    print("CONNECTION VERIFICATION COMPLETE!")
    print("="*70)
    print("\n✓ Your data is properly embedded in Upstash Vector Database")
    print("✓ Vector search is working correctly")
    print("✓ Groq AI is generating responses")
    print("\nFor your v0 app to work, it needs:")
    print("1. UPSTASH_VECTOR_REST_URL (Environment Variable)")
    print("2. UPSTASH_VECTOR_REST_TOKEN (Environment Variable)")
    print("3. GROQ_API_KEY (Environment Variable)")
    print("\nThese should be configured in your v0/Vercel environment settings.")
    print("\nYour Upstash credentials:")
    print(f"URL: {os.getenv('UPSTASH_VECTOR_REST_URL')}")
    print(f"Token: {os.getenv('UPSTASH_VECTOR_REST_TOKEN')[:20]}...") 
    print(f"Groq Key: {os.getenv('GROQ_API_KEY')[:20]}...")
    
    # Step 5: Test a few more queries
    print("\n" + "="*70)
    print("Testing Additional Queries (Simulating v0 App Usage)")
    print("="*70)
    
    test_questions = [
        "Tell me about Micaela's education",
        "What projects has she worked on?",
        "What are her career goals?"
    ]
    
    for i, question in enumerate(test_questions, 1):
        print(f"\n{i}. Query: '{question}'")
        results = index.query(data=question, top_k=2, include_metadata=True)
        print(f"   ✓ Found {len(results)} chunks")
        if results:
            print(f"   - {results[0].metadata.get('title', 'N/A')}")

if __name__ == "__main__":
    test_connection()
