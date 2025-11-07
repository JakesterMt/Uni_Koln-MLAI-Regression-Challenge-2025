# Airbnb Price Prediction - Project Documentation

> **Course:** Machine Learning & Artificial Intelligence  
> **Challenge:** Regression (Airbnb Chicago Pricing)  
> **Team:** Muhammad Aashir, Murtaza Abbas, Jacob Mathias  
> **Due:** Friday, mid-afternoon  

---

## 🚀 Quick Start

### For Report Writing (Jacob)
1. Open `Report_Outline_Final.md` - Follow this structure exactly
2. Reference `Academic_Methodology.md` for theoretical justifications
3. Get implementation details from `Project_Summary.md`
4. Copy code blocks from actual R script (when complete)

### For Model Development (Aashir & Murtaza)
1. Check `Project_Summary.md` → Section: "Code Sections"
2. Start from Section 9 (Baseline model)
3. Install missing package for `set_engine()`
4. Run models: OLS → Polynomial → Ridge → Lasso
5. Fill in results table in `Report_Draft.md`

### For Final Submission
- [ ] Report PDF (15 pages ±10%)
- [ ] Documented R code
- [ ] Predictions CSV for Kaggle
- [ ] Submit to ILIAS

---

## 📚 Document Overview

### Core Documents (Use These)

#### 1. **Project_Summary.md** (1,150 lines)
**Purpose:** Complete technical reference from team meetings

**What's in it:**
- ✅ All preprocessing decisions (outliers, missing values, dates)
- ✅ Feature engineering details (7 features with rationale)
- ✅ Model pipeline specifications
- ✅ Code sections 1-9 breakdown
- ✅ Troubleshooting guide
- ✅ Critical reminders (log_price back-transformation!)

**When to use:**
- Checking "what did we decide?" during coding
- Remembering why we made specific choices
- Troubleshooting errors
- Understanding team discussions

---

#### 2. **Academic_Methodology.md** (NEW - 500+ lines)
**Purpose:** Complete theoretical framework for thesis

**What's in it:**
- 📖 Hedonic pricing theory (Rosen 1974)
- 📖 Spatial economics (Von Thünen, Alonso)
- 📖 Signaling theory (Akerlof, Spence)
- 📖 Statistical justifications (log transformation, normalization, etc.)
- 📖 Model selection theory (bias-variance tradeoff)
- 📖 Mathematical formulations
- 📖 Literature references

**Sections:**
1. Research Objective & Problem Formulation
2. Theoretical Framework
3. Data Preprocessing Methodology (with proofs)
4. Feature Engineering Theory
5. Model Selection Rationale
6. Evaluation Strategy
7. Reproducibility & Best Practices

**When to use:**
- Writing Methods section (need theory)
- Justifying decisions academically
- Explaining "why" not just "what"
- Adding references to report

---

#### 3. **Report_Outline_Final.md** (NEW - 400+ lines)
**Purpose:** Structured template matching grading rubric

**What's in it:**
- 📋 35-point grading breakdown
- 📋 Section-by-section content guide
- 📋 Tables & figures templates (ready to fill)
- 📋 Code block examples
- 📋 Writing checklist

**Structure:**
1. **Executive Summary (10P)** - ~1 page template
2. **Dataset (5P)** - EDA, wrangling, variables
3. **Methods (10P)** - Models + code
4. **Results (10P)** - RMSE comparison + selection
5. **Findings** - Summary + limitations

**When to use:**
- Primary guide for writing report
- Ensures all grading criteria met
- Templates for tables/figures
- Checklist before submission

---

#### 4. **Report_Draft.md** (Existing - 102 lines)
**Purpose:** Initial draft in progress

**Status:**
- Executive Summary: Started
- Dataset: Outlined
- Methods: Placeholder
- Results: Table template ready

**Next steps:**
- Fill in RMSE values after model training
- Complete method descriptions
- Add final model selection justification

---

### Supporting Files

- **Transcript.md** - Original team meeting transcript (264 lines)
- **ReportRequirements.txt** - Grading rubric & checklist
- **Template/Thesis_Main.tex** - LaTeX template for final PDF

---

## 🎯 Workflow Guide

### Phase 1: Model Development (In Progress)

**Current status:** Section 8 complete (feature engineering)

**Next steps:**
```
Section 9: Baseline Model
  ↓
Install missing package (likely glmnet)
  ↓
Run OLS baseline → Record RMSE
  ↓
Run Polynomial → Record RMSE
  ↓
Tune Ridge (5-fold CV) → Record RMSE & λ
  ↓
Tune Lasso (5-fold CV) → Record RMSE & λ
  ↓
Compare all RMSEs → Select best model
  ↓
Refit on full training data (80% + 20%)
  ↓
Predict on test.csv
  ↓
exp(log_price_predictions) → price
  ↓
Submit to Kaggle
```

**Critical:** Don't forget to back-transform predictions!

### Phase 2: Report Writing

**Use this order:**

**1. Dataset Section First (Easiest)**
- Already have EDA plots
- Already have preprocessing decisions
- Copy from `Project_Summary.md` + add theory from `Academic_Methodology.md`

**2. Methods Section**
- Follow `Report_Outline_Final.md` structure
- Copy code blocks from R script
- Add theoretical justifications from `Academic_Methodology.md`

**3. Results Section**
- Fill in RMSE table (after model training)
- Add performance comparison
- Justify model selection

**4. Executive Summary (Write Last)**
- Summarize all sections
- ~1 page concise overview

**5. Findings**
- Key insights
- Limitations
- Future work

### Phase 3: Final Assembly

**LaTeX compilation:**
1. Copy content into Template/Thesis_Main.tex
2. Compile to PDF
3. Check page count (15 ±10% = 13.5-16.5 pages)
4. Ensure team names on front page

**Code documentation:**
1. Add section comments to R script
2. Explain each major step
3. Include reproducibility instructions
4. Generate PDF of code (if required)

**Submission:**
1. Report PDF → ILIAS
2. R script → ILIAS
3. Predictions CSV → Kaggle

---

## 📊 Key Numbers (Quick Reference)

### Data
- Original: 5,118 listings
- After cleaning: 5,065 listings (53 outliers removed)
- Training: 4,052 (80%)
- Validation: 1,013 (20%)
- Features: 10-11 original + 7 engineered = ~22 total

### Critical Values
- Outlier threshold: mean + 2σ
- Benchmark date: October 1, 2020
- Random seed: 1234
- Price range: $10 - $3,000 (after cleaning)

### Models to Test
1. OLS Baseline (linear_reg + lm)
2. Polynomial degree 2 (step_poly)
3. Ridge (mixture = 0, tune penalty)
4. Lasso (mixture = 1, tune penalty)

### Evaluation
- Primary metric: RMSE
- Report both: RMSE(log_price) and RMSE(price)
- Selection: Lowest validation RMSE

---

## 🔍 Important Theoretical Connections

### For Report Writing

**When explaining preprocessing:**
→ Reference: `Academic_Methodology.md` Section 3

**When explaining features:**
→ Reference: `Academic_Methodology.md` Section 4

**When explaining models:**
→ Reference: `Academic_Methodology.md` Section 5

**When justifying choices:**
→ Every decision has theoretical backing in Academic_Methodology.md

---

## ⚠️ Critical Reminders

### 1. Log-Price Back-Transformation
```r
# WRONG:
submission$price <- predictions$.pred

# RIGHT:
submission$price <- exp(predictions$.pred)
```

### 2. Date Format
- Use `ymd()` ONLY
- Do NOT try `dmy()` (causes errors)
- Benchmark: October 1, 2020

### 3. Missing Values
- `reviews_per_month` NA → 0 (not really missing)
- `last_review` NA → Keep NA, create `has_no_reviews = 1`

### 4. Reproducibility
- Always `set.seed(1234)` before splitting
- Document all thresholds (2σ, 180 days, etc.)
- Save recipe for consistent preprocessing

### 5. Report Requirements
- **Max 15 pages** ±10% (13.5-16.5 acceptable)
- Code snippets NOT required if code well-documented
- Team names on front page
- Submit both report PDF and R code

---

## 🎓 Grading Breakdown

| Section | Points | Status | Document to Use |
|---------|--------|--------|-----------------|
| Executive Summary | 10 | Pending results | Report_Outline_Final.md §1 |
| Dataset (EDA + Wrangling) | 5 | ~80% done | Report_Outline_Final.md §2 |
| Methods (Models + Code) | 10 | Code ready, write-up needed | Report_Outline_Final.md §3 |
| Results (RMSE + Selection) | 10 | Awaiting model training | Report_Outline_Final.md §4 |
| **TOTAL** | **35** | - | - |

---

## 🛠️ Troubleshooting

**Problem:** `set_engine()` error  
**Solution:** Install missing package (likely `glmnet`)
```r
install.packages("glmnet")
```

**Problem:** Date conversion fails  
**Solution:** Check you're using `ymd()` not `dmy()`

**Problem:** NAs in predictions  
**Solution:** Check preprocessing recipe applied to test data

**Problem:** RMSE too high  
**Solution:** 
1. Verify using log_price as target
2. Check outliers were removed
3. Ensure normalization applied

**Problem:** Predictions negative or >$10,000  
**Solution:** Did you forget to exponentiate? `exp(log_price)`

---

## 📖 Academic References

**Key papers mentioned in Academic_Methodology.md:**

- Rosen (1974) - Hedonic pricing
- Alonso (1964) - Location theory
- Akerlof (1970) - Information asymmetry
- Spence (1973) - Signaling theory
- Tibshirani (1996) - Lasso regression
- Hastie et al. (2009) - Statistical learning

**Use these citations in report!**

---

## ✅ Final Checklist

### Before Submission
- [ ] All models trained and evaluated
- [ ] Best model selected with justification
- [ ] Predictions generated and submitted to Kaggle
- [ ] Report written (all sections complete)
- [ ] Tables filled with actual values (not TBD)
- [ ] Figures included and referenced
- [ ] Code well-documented with comments
- [ ] LaTeX compiles without errors
- [ ] Page count within limits (13.5-16.5)
- [ ] Team members listed on front page
- [ ] PDF looks professional
- [ ] Files uploaded to ILIAS

### Quality Checks
- [ ] No undefined notation or variables
- [ ] Consistent terminology throughout
- [ ] Results interpretations match coefficients
- [ ] Theoretical justifications present
- [ ] All tables/figures numbered
- [ ] References cited where appropriate
- [ ] Proofread for typos
- [ ] Checked against grading rubric

---

## 📞 Team Coordination

**Time zones:**
- Aashir: Night shift 2am-6am (his time)
- Murtaza: Pakistan time
- Jacob: Different timezone

**Communication:**
- Primary: WhatsApp group
- File sharing: WhatsApp (all files fit)
- Async work with clear handoffs

**Division of Labor:**
- Aashir: Preprocessing + initial models (✓ Done)
- Murtaza: Model completion + additional EDA
- Jacob: Report writing + LaTeX formatting

**Status Updates:**
- Check WhatsApp regularly
- Share progress on models (RMSE values)
- Coordinate final integration

---

## 🎯 Success Criteria

**Minimum viable:**
- Baseline OLS working
- At least 2 other models tested
- RMSE comparison complete
- Report covers all grading criteria

**Target:**
- All 4 models compared
- Best model selected with clear justification
- Feature importance analyzed
- Professional, well-written report
- Competitive Kaggle score

**Stretch goals:**
- Additional models (Random Forest, XGBoost)
- Feature interaction analysis
- Residual diagnostics
- Beautiful visualizations

---

**Remember:** "We don't really have time to divide. We can just do we just need to finish this for now."

Focus on getting models trained and report written. Polish later if time permits.

**Good luck! 🚀**

---

*Last updated: After creating comprehensive documentation suite*  
*Status: Ready for model training and report writing phases*

