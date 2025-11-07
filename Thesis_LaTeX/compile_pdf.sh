#!/bin/bash
# Compile LaTeX thesis to PDF

cd "$(dirname "$0")"

echo "Compiling LaTeX thesis to PDF..."
echo ""

# Check if pdflatex is available
if ! command -v pdflatex &> /dev/null; then
    echo "Error: pdflatex not found."
    echo "Please install LaTeX first:"
    echo "  brew install --cask basictex"
    echo "  # Then restart your terminal or run: eval \"\$(/usr/libexec/path_helper)\""
    exit 1
fi

# First pass - generate aux files
echo "First pass..."
pdflatex -interaction=nonstopmode Thesis_Main.tex > /dev/null 2>&1

# Run bibtex if bibliography exists
if [ -f Bibliography.bib ] && [ -s Bibliography.bib ]; then
    echo "Running BibTeX..."
    bibtex Thesis_Main > /dev/null 2>&1
fi

# Second pass - resolve references
echo "Second pass..."
pdflatex -interaction=nonstopmode Thesis_Main.tex > /dev/null 2>&1

# Third pass - finalize
echo "Third pass..."
pdflatex -interaction=nonstopmode Thesis_Main.tex > /dev/null 2>&1

# Check if PDF was created
if [ -f Thesis_Main.pdf ]; then
    echo ""
    echo "✓ PDF successfully created: Thesis_Main.pdf"
    echo ""
    echo "To view the PDF, run:"
    echo "  open Thesis_Main.pdf"
else
    echo ""
    echo "✗ PDF compilation failed. Check Thesis_Main.log for errors."
    exit 1
fi

