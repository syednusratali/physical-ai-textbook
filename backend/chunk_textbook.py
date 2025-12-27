import os
import re
from process_textbook import find_textbook_files, read_file_content

def split_into_chunks(text, max_chunk_size=500):
    """Split text into chunks of approximately max_chunk_size characters"""
    chunks = []
    
    # Split by markdown headings first
    sections = re.split(r'\n#+\s+', text)
    
    for section in sections:
        if not section.strip():
            continue
            
        # Get the heading (first line after split)
        lines = section.strip().split('\n')
        if lines:
            heading = lines[0].strip()
            content = '\n'.join(lines[1:])
        else:
            heading = ""
            content = section
            
        # If section is small, add as one chunk
        if len(content) <= max_chunk_size:
            if content.strip():
                chunks.append({
                    "heading": heading,
                    "content": content.strip()
                })
        else:
            # Split by paragraphs
            paragraphs = re.split(r'\n\n+', content)
            current_chunk = ""
            
            for para in paragraphs:
                if len(current_chunk) + len(para) + 2 <= max_chunk_size:
                    current_chunk += para + "\n\n"
                else:
                    if current_chunk.strip():
                        chunks.append({
                            "heading": heading,
                            "content": current_chunk.strip()
                        })
                    current_chunk = para + "\n\n"
            
            # Add the last chunk
            if current_chunk.strip():
                chunks.append({
                    "heading": heading,
                    "content": current_chunk.strip()
                })
    
    return chunks

def process_textbook():
    """Main function to process the textbook"""
    files = find_textbook_files()
    
    # Filter to only your module files
    module_files = [f for f in files if "module-" in f]
    
    print(f"Found {len(module_files)} module files")
    
    all_chunks = []
    for filepath in module_files:
        print(f"\nProcessing: {os.path.basename(filepath)}")
        content = read_file_content(filepath)
        
        # Extract chapter name from path
        chapter = os.path.basename(os.path.dirname(filepath))
        if chapter == "docs":
            chapter = os.path.basename(filepath).replace('.md', '')
        
        chunks = split_into_chunks(content)
        print(f"  Split into {len(chunks)} chunks")
        
        for i, chunk in enumerate(chunks):
            all_chunks.append({
                "chapter": chapter,
                "section": chunk["heading"] or f"Section {i+1}",
                "content": chunk["content"]
            })
    
    print(f"\nTotal chunks created: {len(all_chunks)}")
    
    # Show first chunk as example
    if all_chunks:
        print("\nExample chunk:")
        print(f"Chapter: {all_chunks[0]['chapter']}")
        print(f"Section: {all_chunks[0]['section']}")
        print(f"Content preview: {all_chunks[0]['content'][:100]}...")
    
    return all_chunks

if __name__ == "__main__":
    process_textbook()