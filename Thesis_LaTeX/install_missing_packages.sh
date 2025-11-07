#!/bin/bash
# Install missing LaTeX packages

echo "Installing missing LaTeX packages..."
echo "This requires administrator privileges."
echo ""

# Update path helper
eval "$(/usr/libexec/path_helper)" 2>/dev/null

# Path to tlmgr
TLMGR="/usr/local/texlive/2025basic/bin/universal-darwin/tlmgr"

if [ ! -f "$TLMGR" ]; then
    echo "Error: tlmgr not found at $TLMGR"
    echo "Please check your LaTeX installation."
    exit 1
fi

# Update tlmgr first
echo "Updating tlmgr..."
sudo "$TLMGR" update --self

# Install missing packages
echo ""
echo "Installing packages: cleveref, apacite, geometry, setspace, fancyhdr, tocbibind..."
sudo "$TLMGR" install cleveref apacite geometry setspace fancyhdr tocbibind

echo ""
echo "Package installation complete!"
echo "You can now compile the PDF with: ./compile_pdf.sh"

