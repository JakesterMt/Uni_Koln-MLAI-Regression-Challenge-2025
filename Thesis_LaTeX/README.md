# LaTeX Thesis Compilation Guide

## Files Created

All necessary LaTeX files have been created in the `Thesis_LaTeX` directory:

### Main Files
- `Thesis_Main.tex` - Main document file
- `Title.tex` - Title page template
- `SOOA.tex` - Statement of Original Authorship (commented out by default)
- `Contribution.tex` - Contribution statement
- `abstract_content.tex` - Abstract content
- `Bibliography.bib` - Bibliography file (empty, add references as needed)

### Sections
- `Sections/1_Introduction.tex` - Introduction section
- `Sections/2_Dataset.tex` - Dataset section (converted from markdown)
- `Sections/2_Related_work.tex` - Related work section
- `Sections/3_Theory_and_hypotheses.tex` - Theory section
- `Sections/4_Method.tex` - Methods section (converted from markdown)
- `Sections/5_Results.tex` - Results section (converted from markdown)
- `Sections/6_Discussion.tex` - Discussion section (converted from markdown)

### Appendices
- `Appendices/Appendix_1.tex` - Appendix template

## Installation

### Install LaTeX (macOS)

1. Install BasicTeX via Homebrew:
   ```bash
   brew install --cask basictex
   ```

2. Restart your terminal or run:
   ```bash
   eval "$(/usr/libexec/path_helper)"
   ```

3. Verify installation:
   ```bash
   pdflatex --version
   ```

### Alternative: Install Full MacTeX

For a complete LaTeX installation with all packages:
```bash
brew install --cask mactex
```

## Compilation

### Option 1: Use the Compilation Script

```bash
cd Thesis_LaTeX
./compile_pdf.sh
```

### Option 2: Manual Compilation

```bash
cd Thesis_LaTeX

# First pass
pdflatex Thesis_Main.tex

# Run BibTeX (if you have references)
bibtex Thesis_Main

# Second and third passes (to resolve all references)
pdflatex Thesis_Main.tex
pdflatex Thesis_Main.tex
```

The PDF will be generated as `Thesis_Main.pdf`.

## Customization

### Update Thesis Parameters

Edit `Thesis_Main.tex` and update these parameters:
- `\thesisauthor` - Your name
- `\thesistype` - Bachelor Thesis / Master Thesis / Seminar Paper
- `\supervisor` - Supervisor name
- `\secondexaminer` - Second examiner name
- `\degree` - Your degree program
- `\title` - Thesis title

### Add References

Edit `Bibliography.bib` and add your references in BibTeX format:
```bibtex
@article{key,
  author = {Author Name},
  title = {Article Title},
  journal = {Journal Name},
  year = {2024}
}
```

Then cite in your text:
```latex
\cite{key}  % for citations in brackets
\citeA{key} % for author names in text
```

### Image Paths

Make sure image paths in your sections point to the correct location. Images should be in a folder relative to `Thesis_Main.tex`. The current setup expects images in `Figures/` directory.

## Troubleshooting

### Missing Packages

If you get errors about missing packages, install them:
```bash
sudo tlmgr update --self
sudo tlmgr install <package-name>
```

### Path Issues

If images don't appear, check that the paths in your `.tex` files are correct relative to `Thesis_Main.tex`.

### Bibliography Issues

If citations don't appear:
1. Make sure `Bibliography.bib` contains your references
2. Run `bibtex Thesis_Main` between pdflatex passes
3. Run pdflatex multiple times until all references resolve

## Next Steps

1. Install LaTeX (see Installation section above)
2. Update thesis parameters in `Thesis_Main.tex`
3. Add your references to `Bibliography.bib`
4. Review and edit section content as needed
5. Compile the PDF using `./compile_pdf.sh`
6. Review the generated PDF and fix any issues

