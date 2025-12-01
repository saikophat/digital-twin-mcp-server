"""
Demo: What Your v0 Website SHOULD Return
This shows the correct response your website should give when properly connected
"""

import os
from dotenv import load_dotenv
from upstash_vector import Index
from groq import Groq

load_dotenv()

def demo_correct_response():
    """Show what your website SHOULD respond when asked about education"""
    
    print("\n" + "="*70)
    print("DEMO: What Your Website SHOULD Return")
    print("="*70)
    
    # Initialize clients
    index = Index(
        url=os.getenv('UPSTASH_VECTOR_REST_URL'),
        token=os.getenv('UPSTASH_VECTOR_REST_TOKEN')
    )
    groq_client = Groq(api_key=os.getenv('GROQ_API_KEY'))
    
    # Test question (the one failing on your website)
    question = "What is Micaela's educational background?"
    
    print(f"\n📝 User Question: \"{question}\"")
    print("\n" + "-"*70)
    
    # Step 1: Query Upstash
    print("\n1️⃣  QUERYING UPSTASH VECTOR DATABASE...")
    results = index.query(
        data=question,
        top_k=3,
        include_metadata=True
    )
    
    print(f"   ✓ Found {len(results)} relevant chunks")
    print("\n   📚 Retrieved Sources:")
    
    for i, result in enumerate(results, 1):
        title = result.metadata.get('title', 'Unknown')
        content = result.metadata.get('content', '')[:150]
        print(f"\n   Source {i}: {title}")
        print(f"   Content: {content}...")
    
    # Step 2: Build context
    context = "\n\n".join([
        result.metadata.get('content', '')
        for result in results
    ])
    
    # Step 3: Generate AI response
    print("\n" + "-"*70)
    print("\n2️⃣  GENERATING AI RESPONSE WITH GROQ...")
    
    completion = groq_client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": "You are Micaela Duran. Answer questions about yourself in first person based on the provided context."
            },
            {
                "role": "user",
                "content": f"Context:\n{context}\n\nQuestion: {question}\n\nAnswer in first person as Micaela."
            }
        ],
        model="llama-3.1-8b-instant",
        temperature=0.7,
        max_tokens=300
    )
    
    response = completion.choices[0].message.content
    
    print("\n" + "="*70)
    print("✅ CORRECT RESPONSE (What your website SHOULD show):")
    print("="*70)
    print(f"\n{response}")
    print("\n" + "="*70)
    
    # Compare with wrong response
    print("\n❌ WRONG RESPONSE (What your website currently shows):")
    print("="*70)
    print("""
"Micaela Duran's educational background is not explicitly mentioned in my 
knowledge. However, I can suggest that she has a strong foundation in 
computer science and AI/ML, given her expertise in full-stack development 
and AI/ML specialization..."
""")
    print("="*70)
    
    print("\n🔍 THE DIFFERENCE:")
    print("   ❌ Current: Uses generic/fake data, says 'not explicitly mentioned'")
    print("   ✅ Correct: Uses your real embedded data from Upstash")
    print("\n   👉 Your website needs environment variables to access Upstash!")
    
    print("\n" + "="*70)
    print("Next Step: Follow FIX_V0_CONNECTION.md guide")
    print("="*70 + "\n")

if __name__ == "__main__":
    demo_correct_response()
