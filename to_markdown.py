"""
Convert Jupyter Notebook to Markdown file
"""

import json
import os

def notebook_to_markdown(notebook_path, md_path):
    """Convert notebook to markdown"""
    print(f"Reading notebook...")
    
    with open(notebook_path, 'r', encoding='utf-8') as f:
        notebook = json.load(f)
    
    cells = notebook.get('cells', [])
    markdown_content = []
    
    for cell in cells:
        if cell['cell_type'] == 'markdown':
            source = ''.join(cell.get('source', []))
            if source.strip():
                markdown_content.append(source)
    
    # Join all markdown content
    full_md = '\n\n'.join(markdown_content)
    
    # Write to markdown file
    with open(md_path, 'w', encoding='utf-8') as f:
        f.write(full_md)
    
    file_size = os.path.getsize(md_path)
    print(f"✓ Markdown file created")
    print(f"  File: {os.path.basename(md_path)}")
    print(f"  Size: {file_size:,} bytes ({file_size/1024:.1f} KB)")
    
    return md_path

def main():
    notebook = r'c:\Users\rajve\Desktop\pp\FINAL_EXAM_QUESTION_BANK.ipynb'
    md = r'c:\Users\rajve\Desktop\pp\FINAL_EXAM_QUESTION_BANK.md'
    
    if not os.path.exists(notebook):
        print("✗ Notebook not found")
        return
    
    print("=" * 60)
    print("NOTEBOOK TO MARKDOWN CONVERTER")
    print("=" * 60)
    
    notebook_to_markdown(notebook, md)
    
    print("=" * 60)
    print("✓ Done!")
    print("=" * 60)

if __name__ == "__main__":
    main()
