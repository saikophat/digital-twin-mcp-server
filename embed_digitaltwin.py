"""
Embedding Script for Digital Twin RAG System
This script loads your digitaltwin.json data and embeds it into Upstash Vector Database
"""

import os
import json
from dotenv import load_dotenv
from upstash_vector import Index

# Load environment variables
load_dotenv()

def load_digital_twin_data():
    """Load and parse the digital twin JSON file"""
    with open('digitaltwin.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data

def create_searchable_chunks(data):
    """
    Convert JSON data into searchable text chunks
    Use pre-built content_chunks if available, otherwise create from data structure
    """
    chunks = []
    
    # Check if content_chunks exist in the JSON (new format)
    if data.get('content_chunks'):
        print("✓ Using pre-built content chunks from JSON")
        for chunk in data['content_chunks']:
            chunks.append({
                'id': chunk['id'],
                'text': f"{chunk['title']}: {chunk['content']}",
                'metadata': {
                    'title': chunk['title'],
                    'type': chunk['type'],
                    'category': chunk.get('metadata', {}).get('category', ''),
                    'tags': ', '.join(chunk.get('metadata', {}).get('tags', []))
                }
            })
        return chunks
    
    # Fallback: Generate chunks from data structure (old format)
    print("⚠ No content_chunks found, generating from data structure...")
    
    # Personal information
    personal = data.get('personal', {})
    chunks.append({
        'id': 'personal-summary',
        'text': f"Name: {personal.get('name')}. {personal.get('summary', '')} {personal.get('elevator_pitch', '')}",
        'metadata': {'category': 'personal', 'type': 'summary'}
    })
    
    # Education - handle both list and dict formats
    education = data.get('education', {})
    if isinstance(education, list):
        for idx, edu in enumerate(education):
            edu_text = f"Education: {edu.get('degree', edu.get('level', ''))} at {edu.get('institution')}. "
            edu_text += f"Years: {edu.get('years', '')}. Status: {edu.get('status', '')}."
            if edu.get('achievements'):
                edu_text += f" Achievements: {', '.join(edu['achievements'])}."
            chunks.append({
                'id': f'education-{idx}',
                'text': edu_text,
                'metadata': {'category': 'education'}
            })
    else:
        edu_text = f"Education: {education.get('degree')} at {education.get('institution')}. Status: {education.get('status')}."
        if education.get('relevant_coursework'):
            edu_text += f" Coursework: {', '.join(education.get('relevant_coursework', []))}."
        chunks.append({
            'id': 'education',
            'text': edu_text,
            'metadata': {'category': 'education'}
        })
    
    # Skills - Technical (handle new structure)
    skills = data.get('skills', {})
    technical = skills.get('technical', {})
    
    for skill_category, skill_list in technical.items():
        if isinstance(skill_list, list):
            if skill_list and isinstance(skill_list[0], str):
                # Simple list of strings
                chunks.append({
                    'id': f'skills-{skill_category}',
                    'text': f"{skill_category.replace('_', ' ').title()}: {', '.join(skill_list)}",
                    'metadata': {'category': 'skills', 'type': skill_category}
                })
            elif skill_list and isinstance(skill_list[0], dict):
                # List of dicts with skill/tool and proficiency
                skills_text = []
                for item in skill_list:
                    skill_name = item.get('skill') or item.get('tool')
                    proficiency = item.get('proficiency', '')
                    skills_text.append(f"{skill_name} ({proficiency})" if proficiency else skill_name)
                chunks.append({
                    'id': f'skills-{skill_category}',
                    'text': f"{skill_category.replace('_', ' ').title()}: {', '.join(skills_text)}",
                    'metadata': {'category': 'skills', 'type': skill_category}
                })
    
    # Soft skills
    if skills.get('soft_skills'):
        chunks.append({
            'id': 'skills-soft',
            'text': f"Soft skills: {', '.join(skills['soft_skills'])}",
            'metadata': {'category': 'skills', 'type': 'soft'}
        })
    
    # Projects
    for idx, project in enumerate(data.get('projects_portfolio', [])):
        project_text = f"Project: {project['name']}. {project['description']}. "
        project_text += f"Technologies: {', '.join(project['technologies'])}. "
        if project.get('achievements'):
            project_text += f"Achievement: {project['achievements']}"
        chunks.append({
            'id': f'project-{idx}',
            'text': project_text,
            'metadata': {'category': 'projects', 'project_name': project['name']}
        })
    
    # Experience
    for idx, exp in enumerate(data.get('experience', [])):
        exp_text = f"Experience: {exp.get('role', exp.get('type', ''))} at {exp.get('organization', '')}. "
        exp_text += f"Duration: {exp.get('duration', 'N/A')}. "
        if exp.get('description'):
            exp_text += exp['description'] + " "
        if exp.get('skills_gained'):
            exp_text += f"Skills gained: {', '.join(exp['skills_gained'])}."
        
        # Add STAR achievements if present
        for star_idx, star in enumerate(exp.get('achievements_star', [])):
            star_text = f"Achievement: Situation - {star['situation']}. Task - {star['task']}. "
            star_text += f"Action - {star['action']}. Result - {star['result']}."
            chunks.append({
                'id': f'experience-{idx}-star-{star_idx}',
                'text': star_text,
                'metadata': {'category': 'experience', 'format': 'STAR'}
            })
        
        if exp_text.strip():
            chunks.append({
                'id': f'experience-{idx}',
                'text': exp_text,
                'metadata': {'category': 'experience'}
            })
    
    # Certifications
    for idx, cert in enumerate(data.get('certifications', [])):
        cert_text = f"Certification: {cert['name']}"
        if cert.get('description'):
            cert_text += f". {cert['description']}"
        if cert.get('date'):
            cert_text += f". Date: {cert['date']}"
        chunks.append({
            'id': f'certification-{idx}',
            'text': cert_text,
            'metadata': {'category': 'certifications'}
        })
    
    # Awards
    for idx, award in enumerate(data.get('awards', [])):
        award_text = f"Award: {award['name']}"
        if award.get('event'):
            award_text += f" at {award['event']}"
        if award.get('institution'):
            award_text += f" from {award['institution']}"
        if award.get('date'):
            award_text += f". Date: {award['date']}"
        chunks.append({
            'id': f'award-{idx}',
            'text': award_text,
            'metadata': {'category': 'awards'}
        })
    
    # Career goals
    goals = data.get('career_goals', {})
    if goals:
        goals_text = f"Career goals: Short-term - {goals.get('short_term')}. Long-term - {goals.get('long_term')}. "
        if goals.get('learning_focus'):
            goals_text += f"Learning focus: {', '.join(goals['learning_focus'])}."
        if goals.get('industries_interested'):
            goals_text += f" Industries: {', '.join(goals['industries_interested'])}."
        chunks.append({
            'id': 'career-goals',
            'text': goals_text,
            'metadata': {'category': 'career'}
        })
    
    return chunks

def embed_data_to_upstash(chunks):
    """Embed chunks into Upstash Vector Database"""
    # Initialize Upstash Vector Index
    index = Index(
        url=os.getenv('UPSTASH_VECTOR_REST_URL'),
        token=os.getenv('UPSTASH_VECTOR_REST_TOKEN')
    )
    
    print(f"Preparing to embed {len(chunks)} chunks...")
    
    # Upsert vectors (Upstash automatically generates embeddings)
    for chunk in chunks:
        try:
            index.upsert(
                vectors=[{
                    'id': chunk['id'],
                    'data': chunk['text'],
                    'metadata': chunk['metadata']
                }]
            )
            print(f"✓ Embedded: {chunk['id']}")
        except Exception as e:
            print(f"✗ Error embedding {chunk['id']}: {e}")
    
    print(f"\n✓ Successfully embedded {len(chunks)} chunks to Upstash Vector Database!")
    
    # Get index info
    info = index.info()
    print(f"Index stats: {info}")

def main():
    """Main execution function"""
    print("=== Digital Twin Embedding System ===\n")
    
    # Load data
    print("Loading digitaltwin.json...")
    data = load_digital_twin_data()
    print(f"✓ Loaded data for: {data.get('personal', {}).get('name', 'Unknown')}\n")
    
    # Create chunks
    print("Creating searchable chunks...")
    chunks = create_searchable_chunks(data)
    print(f"✓ Created {len(chunks)} chunks\n")
    
    # Embed to Upstash
    print("Embedding to Upstash Vector Database...")
    embed_data_to_upstash(chunks)
    
    print("\n=== Embedding Complete! ===")

if __name__ == "__main__":
    main()
