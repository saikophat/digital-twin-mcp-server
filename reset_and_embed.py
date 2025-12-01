"""
Reset Upstash Vector Database and Re-embed Fresh Data
This clears all old vectors and embeds only the current digitaltwin.json content
"""

import os
import json
from dotenv import load_dotenv
from upstash_vector import Index

# Load environment variables
load_dotenv()

def reset_database():
    """Clear all vectors from the database"""
    print("🔄 Connecting to Upstash Vector Database...")
    
    index = Index(
        url=os.getenv('UPSTASH_VECTOR_REST_URL'),
        token=os.getenv('UPSTASH_VECTOR_REST_TOKEN')
    )
    
    print("🗑️  Resetting database (deleting all vectors)...")
    
    try:
        # Get all vector IDs and delete them
        info = index.info()
        print(f"📊 Current vector count: {info.vector_count}")
        
        # Reset the entire namespace
        index.reset()
        print("✅ Database reset complete!")
        
    except Exception as e:
        print(f"⚠️  Error during reset: {e}")
        print("Continuing with fresh embedding...")

def embed_fresh_data():
    """Load and embed fresh data from digitaltwin.json"""
    print("\n📝 Loading digitaltwin.json...")
    
    with open('digitaltwin.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    print(f"✓ Loaded data for: {data.get('personal', {}).get('name', 'Unknown')}")
    
    # Get content chunks
    content_chunks = data.get('content_chunks', [])
    
    if not content_chunks:
        print("❌ No content_chunks found in digitaltwin.json!")
        return
    
    print(f"✓ Found {len(content_chunks)} content chunks\n")
    
    # Initialize index
    index = Index(
        url=os.getenv('UPSTASH_VECTOR_REST_URL'),
        token=os.getenv('UPSTASH_VECTOR_REST_TOKEN')
    )
    
    # Prepare vectors
    vectors = []
    for chunk in content_chunks:
        enriched_text = f"{chunk['title']}: {chunk['content']}"
        
        vectors.append((
            chunk['id'],
            enriched_text,
            {
                'title': chunk['title'],
                'type': chunk['type'],
                'content': chunk['content'],
                'category': chunk.get('metadata', {}).get('category', ''),
                'tags': ', '.join(chunk.get('metadata', {}).get('tags', []))
            }
        ))
    
    print(f"📤 Uploading {len(vectors)} vectors...")
    
    # Upload in batch
    index.upsert(vectors=vectors)
    
    print("✅ Fresh embedding complete!")
    
    # Verify
    info = index.info()
    print(f"\n📊 Final vector count: {info.vector_count}")
    
    print("\n✨ Your digital twin is ready with updated information!")

def main():
    print("="*60)
    print("🔄 RESET & RE-EMBED DIGITAL TWIN DATABASE")
    print("="*60)
    print("This will clear all old data and embed fresh information")
    print("="*60 + "\n")
    
    # Step 1: Reset database
    reset_database()
    
    # Step 2: Embed fresh data
    embed_fresh_data()
    
    print("\n" + "="*60)
    print("✅ COMPLETE!")
    print("="*60)

if __name__ == "__main__":
    main()
