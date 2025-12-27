import os
import glob

def find_textbook_files():
    """Find all markdown files in the textbook"""
    # Get the absolute path to the docs folder
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    docs_path = os.path.join(base_dir, "my-website", "docs", "**", "*.md")
    
    files = glob.glob(docs_path, recursive=True)
    
    print(f"Found {len(files)} markdown files:")
    for f in files:
        print(f"  - {os.path.relpath(f, base_dir)}")
    
    return files

def read_file_content(filepath):
    """Read and return content of a markdown file"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        print(f"Error reading {filepath}: {e}")
        return ""

if __name__ == "__main__":
    files = find_textbook_files()
    if files:
        content = read_file_content(files[0])
        print(f"\nFirst 200 chars of first file:\n{content[:200]}...")