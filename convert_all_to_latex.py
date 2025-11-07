#!/usr/bin/env python3
"""
Convert all markdown files to LaTeX using Pandoc with post-processing.
"""

import subprocess
import re
from pathlib import Path

# Base directory
BASE_DIR = Path("/Users/jacobmathias/Library/CloudStorage/GoogleDrive-1jakemt1@gmail.com/My Drive/Cologne Uni/ML AI/Regression Challenge")
MD_DIR = BASE_DIR / "ThesisOutlineDocs"
OUTPUT_DIR = BASE_DIR / "Thesis_LaTeX" / "Sections"

# Create output directory
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# File mapping: markdown_file -> output_tex_path
# Includes Dataset, Methods, Results, Executive Summary (abstract)
FILE_MAPPING = {
    "3.dataset.md": OUTPUT_DIR / "2_Dataset.tex",
    "4.methods.md": OUTPUT_DIR / "4_Method.tex",
    "5.results.md": OUTPUT_DIR / "5_Results.tex",
    "2.executive-summary.md": BASE_DIR / "Thesis_LaTeX" / "abstract_content.tex",
}


def post_process_latex(content):
    """Post-process LaTeX content to fix references and formatting."""
    # Fix escaped underscores in figure references BEFORE converting @fig: references
    # Pattern: \ref{fig:label}\_more\_text becomes \ref{fig:label_more_text}
    # This handles Pandoc's escaping of underscores in the reference text
    def fix_escaped_ref(match):
        ref_type = match.group(1)  # fig, tbl, eq
        label_start = match.group(2)  # first part of label
        rest = match.group(3)  # rest with escaped underscores
        # Replace escaped underscores with regular underscores
        rest = rest.replace('\\_', '_')
        return f'\\ref{{{ref_type}:{label_start}{rest}}}'
    
    # Fix already-converted references with escaped underscores
    content = re.sub(r'\\ref\{fig:([a-zA-Z0-9]+)\}\\\\_([a-zA-Z0-9_\\]+)', fix_escaped_ref, content)
    
    # Now convert Pandoc cross-references @fig:label to LaTeX \ref{fig:label}
    content = re.sub(r'@fig:([a-zA-Z0-9_]+)', r'\\ref{fig:\1}', content)
    
    # Convert @tbl:label to \ref{table:label} (for tables)
    content = re.sub(r'@tbl:([a-zA-Z0-9_]+)', r'\\ref{table:\1}', content)
    
    # Convert @eq:label to \ref{eq:label} (for equations)
    content = re.sub(r'@eq:([a-zA-Z0-9_]+)', r'\\ref{eq:\1}', content)
    
    # Remove hardcoded subsection numbers from titles
    # Pattern: \subsection{3.1 Title} -> \subsection{Title}
    # This allows LaTeX to auto-number subsections correctly
    content = re.sub(
        r'\\subsection\{(\d+\.\d+)\s+(.+?)\}',
        r'\\subsection{\2}',
        content
    )
    
    # Also handle subsubsections (remove numbers like 2.2.1)
    content = re.sub(
        r'\\subsubsection\{(\d+\.\d+\.\d+)\s+(.+?)\}',
        r'\\subsubsection{\2}',
        content
    )
    
    # Fix figure environments - add [htbp] placement if missing
    content = re.sub(r'\\begin\{figure\}(?!\[)', r'\\begin{figure}[htbp]', content)
    
    # Convert image paths to the Figures/ directory used in LaTeX build output
    content = re.sub(r'\{images/([^}]+)\}', r'{Figures/\1}', content)
    content = re.sub(r'\{\.\./Thesis_LaTeX/Figures/([^}]+)\}', r'{Figures/\1}', content)
    
    # Remove Pandoc-specific tightlist commands that LaTeX does not know about
    content = content.replace('\\tightlist\n', '')
    content = content.replace('\\tightlist', '')

    # Final pass: fix any remaining escaped underscores in refs
    # Pandoc escapes underscores after refs: \ref{fig:label}\_more becomes \ref{fig:label_more}
    # Simple approach: find all \ref{fig:...}\_text patterns and fix them
    # Use a while loop to handle multiple underscores
    changed = True
    iterations = 0
    while changed and iterations < 20:
        changed = False
        # Match: \ref{fig:label}\_text and combine into \ref{fig:label_text}
        # Pattern matches: } followed by literal \_ followed by alphanumeric/underscore
        new_content = re.sub(
            r'(\\ref\{fig:[a-zA-Z0-9_]+)\}\\\_([a-zA-Z0-9_]+)',  # Match }\_ (backslash-underscore)
            r'\1_\2}',  # Replace with _text}
            content
        )
        if new_content != content:
            changed = True
            content = new_content
        iterations += 1
    
    return content

def convert_markdown_to_latex(md_file, output_file):
    """Convert a markdown file to LaTeX using Pandoc."""
    print(f"\nConverting: {md_file.name}")
    print(f"  → {output_file.name}")
    
    # Pandoc command
    cmd = [
        "pandoc",
        str(md_file),
        "-f", "markdown+raw_tex+tex_math_dollars+pipe_tables",
        "-t", "latex",
        "--wrap=none",
        "--standalone=false",
        "-o", str(output_file)
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        
        # Post-process the output
        with open(output_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        content = post_process_latex(content)
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"  ✓ Success!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"  ✗ Error: {e}")
        if e.stderr:
            print(f"  stderr: {e.stderr}")
        return False

def main():
    """Convert all markdown files."""
    print("=" * 80)
    print("Converting Markdown files to LaTeX using Pandoc")
    print("=" * 80)
    
    success_count = 0
    total_count = len(FILE_MAPPING)
    
    for md_filename, output_file in FILE_MAPPING.items():
        md_file = MD_DIR / md_filename
        output_file.parent.mkdir(parents=True, exist_ok=True)
        
        if not md_file.exists():
            print(f"\n⚠ Warning: {md_filename} not found, skipping...")
            continue
        
        if md_file.stat().st_size == 0:
            print(f"\n⚠ Warning: {md_filename} is empty, skipping...")
            continue
        
        if convert_markdown_to_latex(md_file, output_file):
            success_count += 1
    
    print("\n" + "=" * 80)
    print(f"Conversion complete: {success_count}/{total_count} files converted successfully")
    print(f"Output directory: {OUTPUT_DIR}")
    print("=" * 80)
    
    if success_count > 0:
        print("\nNext steps:")
        print("1. Review the converted .tex files")
        print("2. Update Thesis_Main.tex to include these sections")
        print("3. Compile the LaTeX document")

if __name__ == "__main__":
    main()

