# MLAI 2025 Regression Challenge - Repository Guide

![Airbnb price prediction banner](Thesis_LaTeX/Figures/Price Distribution by Room Type.jpeg)

> This repository powers the end-to-end workflow for the University of Cologne ML & AI regression challenge. The emphasis is on how to author Markdown content, convert it to LaTeX/PDF, and iterate on the R modeling pipeline.

---

## Quick Links

- `ThesisOutlineDocs/` - source Markdown content for thesis sections
- `convert_all_to_latex.py` - Pandoc-based converter (Markdown -> LaTeX)
- `Thesis_LaTeX/` - LaTeX project, figures, and compile script
- `compile_pdf.sh` - wrapper that builds the final PDF
- `Group_17_code.rmd` - primary R notebook for EDA, feature engineering, and modeling
- `Docs/` - supplementary guides (methodology, project summary, report outline)

---

## How the Workflow Fits Together

1. Draft or update Markdown chapters inside `ThesisOutlineDocs/` using strict formatting guidelines (see below).
2. Run `convert_all_to_latex.py` to regenerate the LaTeX sections inside `Thesis_LaTeX/Sections/` and supporting files.
3. Refine LaTeX content as needed, drop in figures, and compile the full PDF with `compile_pdf.sh`.
4. Iterate freely. The converter overwrites target files in place, so you never need to delete LaTeX outputs; just rerun the script after each Markdown revision.
5. Use the R notebooks (`Group_17_code.rmd`, historical drafts) to preprocess data, engineer features, and train models whose results feed the report.

---

## Authoring Markdown in `ThesisOutlineDocs/`

The conversion pipeline assumes Pandoc-friendly Markdown. Follow these conventions:

- Use ATX headings (`#`, `##`, `###`) with a consistent hierarchy. Avoid skipping levels.
- Prefer fenced code blocks with explicit language tags (` ```r`, ` ```bash`).
- Insert figures with standard Markdown image syntax pointing to files under `ThesisOutlineDocs/images/`.
  - Example: `![Distribution of listing prices](images/Distribution_of_Listing_Prices.jpeg)`
- Reference figures, tables, and equations with Pandoc identifiers (`@fig:price_dist`) so the converter can rewrite them as LaTeX `\ref{}` calls.
- Use standard Markdown tables; pipe tables are supported (`| col | col |`).
- Avoid smart quotes or other non-ASCII punctuation. The converter normalizes underscores in references, but clean input reduces post-processing fixes.
- If you need custom LaTeX, wrap it in raw blocks (`::: {.latex}`) so Pandoc passes it through.

### Recommended authoring loop

1. Edit Markdown in your preferred editor (Cursor, VS Code, etc.).
2. Save drafts under semantic names, for example `4.methods.md` or `5.results.md`.
3. Commit frequently or back up duplicates if you want to preserve earlier iterations; the converter never deletes source Markdown.

---

## Converting Markdown to LaTeX

The Python tool orchestrates Pandoc and applies project-specific fixes (reference rewriting, figure path normalization, etc.).

### Prerequisites

- Python 3.10+ (virtualenv provided under `venv/`)
- Pandoc available on the PATH

### Steps

```bash
# Optional: activate the bundled virtual environment
source venv/bin/activate

# Run the converter from the repository root
python convert_all_to_latex.py
```

What happens:

- Each entry in `FILE_MAPPING` inside `convert_all_to_latex.py` is processed. The script overwrites existing `.tex` files (for example `Thesis_LaTeX/Sections/5_Results.tex`).
- If a Markdown file is empty or missing, the script warns and skips it rather than failing the entire run.
- Post-processing adjusts `@fig:`/`@tbl:` references, fixes escaped underscores, and ensures figure environments have placement hints.

You can iterate indefinitely: rerun the script every time Markdown changes. To validate conversion logic without touching production files, use `python test_pandoc_conversion.py`.

---

## Managing the LaTeX Project (`Thesis_LaTeX/`)

Directory highlights:

- `Thesis_Main.tex` - main document that includes all sections.
- `Sections/` - generated `.tex` files sourced from Markdown.
- `Figures/` - repository for static assets referenced in the document.
- `compile_pdf.sh` - convenience wrapper around `pdflatex`/`bibtex` passes.
- `abstract_content.tex`, `Title.tex`, `Contribution.tex` - auxiliary front matter.

### Compile the PDF

```bash
cd Thesis_LaTeX
./compile_pdf.sh
```

Tips:

- Install BasicTeX or MacTeX on macOS. The helper script expects `pdflatex` and `bibtex` to be available.
- The script runs multiple LaTeX passes, so there is no need to delete intermediate files; simply rerun after every content update.
- If you want to preserve historical outputs, copy `Thesis_Main.pdf` elsewhere before re-running the build.

---

## R Modeling Workflow

`Group_17_code.rmd` is the authoritative notebook for data preparation and modeling. Usage pattern:

1. Install dependencies (tidyverse, tidymodels components, geosphere, glmnet, ranger, xgboost, vip, etc.). Load core packages manually if the `tidymodels` meta-package fails.
2. Execute the notebook sequentially:
   - Load raw data from `mlai-2025-regression-challenge/train.csv` and `test.csv`.
   - Perform cleaning (duplicate removal, missing value handling, outlier filtering).
   - Engineer features (`log_price`, `distance_to_downtown_km`, availability indicators, host categorical variables, review recency).
   - Prepare the tidymodels recipe (median imputation, dummy encoding, normalization, missingness indicators).
   - Train and evaluate models (OLS, polynomial, ridge, lasso, random forest, XGBoost).
   - Write predictions and validation metrics to `Results/`.
3. The notebook persists processed datasets (`train_processed.rds`, `valid_processed.rds`) and the prepped recipe (`recipe_prepped.rds`) for reuse.
4. After selecting a final model, export the Kaggle submission CSV (remember to exponentiate log predictions).

`MLAI_assignment_v1.1.Rmd` captures earlier exploratory work and can serve as a reference for alternative plots or preprocessing variants.

---

## Directory Reference

```text
├── Docs/                    # Reference material (project summary, methodology, outlines)
├── Results/                 # Validation metrics and Kaggle submissions
├── ThesisOutlineDocs/       # Markdown source chapters and images
├── Thesis_LaTeX/            # Generated LaTeX sections, assets, and build script
├── convert_all_to_latex.py  # Markdown -> LaTeX automation
├── Group_17_code.rmd        # Primary R notebook for modeling
├── venv/                    # Python virtual environment (conversion tooling)
└── mlai-2025-regression-challenge/  # Kaggle data bundle
```

Additional helpers:

- `Docs/Project_Summary.md` - consolidated implementation decisions, troubleshooting hints.
- `Docs/Academic_Methodology.md` - theoretical background and citations for report authors.
- `Docs/Report_Outline_Final.md` - writing checklist aligned with the grading rubric.

---

## Best Practices and Tips

- Keep Markdown structure clean; the converter assumes predictable headings and reference syntax.
- Run the conversion script frequently after edits—overwriting the LaTeX sections is safe and expected.
- Use Git or manual copies to archive intermediate `.tex` or `.pdf` versions when you want to preserve history.
- Treat `Thesis_LaTeX/` as the compilation target. Avoid manual edits to generated sections unless you intend to own those changes (they will be replaced on the next conversion run).
- For LaTeX errors, inspect the console output from `compile_pdf.sh` and the generated `.log` file for missing packages or unresolved references.
- Coordinate with the WhatsApp group before large refactors so Markdown, LaTeX, and R outputs remain in sync.

---
*Last updated: 2025-11-08 (see `changelog.md` for details).*
