# Report Outline - Academic Thesis Structure

> **For:** Machine Learning & AI Course - Regression Challenge  
> **Total Points:** 35 points  
> **Page Limit:** 15 pages ±10%  
> **Format:** LaTeX template provided

---

## Grading Breakdown & Content Mapping

### 1. Executive Summary (10 Points) - ~1 Page

**Requirements:**
- Brief summary about the task (regression)
- Summarize choice of models
- Summarize results

**Content Structure:**

#### Opening (2-3 sentences)
```
This project develops predictive models for Airbnb nightly rental prices in Chicago 
(2017-2019) using machine learning regression techniques. The objective is to minimize 
root mean square error (RMSE) on unseen test data through systematic model comparison 
and feature engineering.
```

#### Data Summary (3-4 sentences)
- Dataset: 5,118 listings → 5,065 after cleaning
- 53 extreme outliers removed (>$9,000)
- 10-11 original features + 7 engineered features
- Train/validation split: 80/20

#### Methods Summary (4-5 sentences)
- Models tested: OLS, Polynomial, Ridge, Lasso
- Preprocessing: Log transformation, median imputation, normalization
- Feature engineering: Distance to downtown, review recency, host professionalism
- Evaluation: Validation RMSE on held-out 20%

#### Results Summary (3-4 sentences)
- Best model: [TBD after training]
- Validation RMSE: [TBD]
- Key predictors: distance_to_downtown_km, room_type, [others TBD]
- Improvement over baseline: [TBD]%

#### Conclusion (2 sentences)
```
The selected model demonstrates strong predictive performance while maintaining 
interpretability through theory-driven feature engineering. Results validate the 
importance of spatial economics and information signaling in short-term rental pricing.
```

**Deliverable:** Draft using Report_Draft.md Executive Summary as starting point

---

### 2. Dataset (5 Points) - ~2-3 Pages

**Requirements:**
- Exploratory data analysis (visual and/or tabular)
- Comment on data wrangling process
- Comment on variables of interest

#### Section 2.1: Data Overview

**Table 1: Dataset Statistics**

| Attribute | Value |
|-----------|-------|
| Total observations (original) | 5,118 |
| Observations after cleaning | 5,065 |
| Features (original) | 10-11 |
| Features (engineered) | 7 |
| Training set (80%) | 4,052 |
| Validation set (20%) | 1,013 |
| Price range (cleaned) | $10 - $3,000 |
| Target metric | RMSE |

**Data source:** Kaggle MLAI 2025 Regression Challenge

#### Section 2.2: Exploratory Data Analysis

**Figure 1: Price Distribution**
- Before/after outlier removal
- Raw vs. log-transformed
- **Key insight:** Heavy right skew justifies log transformation

**Figure 2: Price by Room Type (Boxplot)**
- Four categories: Shared, Private, Hotel, Entire home
- **Key insight:** Clear price hierarchy

**Figure 3: Geographic Distribution**
- Scatterplot (lat/long) colored by price
- **Key insight:** Concentration near downtown

**Table 2: Summary Statistics**

| Variable | Mean | Median | SD | Min | Max | Missing |
|----------|------|--------|----|----|-----|---------|
| price | [TBD] | [TBD] | [TBD] | $10 | $3,000 | 0 |
| number_of_reviews | [TBD] | [TBD] | [TBD] | 0 | [TBD] | 0 |
| reviews_per_month | [TBD] | [TBD] | [TBD] | 0 | [TBD] | 400 → 0 |
| last_review | - | - | - | 2013 | Sept 2020 | 460 |
| availability_365 | [TBD] | [TBD] | [TBD] | 0 | 365 | 0 |

#### Section 2.3: Data Wrangling Process

**Subsection: Outlier Removal**

```
METHOD: Remove observations where price > μ + 2σ

RATIONALE:
1. Empirical rule: 95% of normal distribution within 2σ
2. Conservative approach retains main market signal
3. Prevents extreme values from dominating loss function

RESULT:
- 53 outliers removed (1.0% of data)
- Maximum price: $10,000 → $3,000
- Preserves 98.97% of observations
```

**Subsection: Missing Value Treatment**

**Case 1: reviews_per_month (400 NAs)**
```
MECHANISM: Structural zeros (number_of_reviews = 0)
DECISION: Replace with 0
JUSTIFICATION: Not actually missing; zero reviews means zero reviews per month
```

**Case 2: last_review (460 NAs)**
```
MECHANISM: Never reviewed (new/unpopular listings)
DECISION: Create binary indicator has_no_reviews
JUSTIFICATION: Missingness itself is informative signal
```

**Subsection: Target Variable Transformation**

```r
log_price = log(price)
```

**Reasons:**
1. **Variance stabilization:** Heteroscedasticity addressed
2. **Normality:** Approximately normal for OLS assumptions
3. **Interpretability:** Coefficients = percentage effects
4. **Multiplicative relationships:** More realistic for pricing

#### Section 2.4: Variables of Interest

**Table 3: Original Predictors**

| Variable | Type | Description | Expected Effect |
|----------|------|-------------|-----------------|
| room_type | Categorical (4) | Entire/Private/Shared/Hotel | Entire > Others |
| latitude | Numeric | Geographic location | Non-linear |
| longitude | Numeric | Geographic location | Non-linear |
| minimum_nights | Numeric | Booking restriction | Ambiguous |
| number_of_reviews | Numeric | Popularity signal | Positive |
| reviews_per_month | Numeric | Activity level | Positive |
| availability_365 | Numeric | Supply flexibility | Ambiguous |
| host_listings_count | Numeric | Host experience | Positive |
| neighbourhood | Categorical (~70) | Local area | Mixed |

**Table 4: Engineered Features**

| Feature | Construction | Rationale | Expected Effect |
|---------|--------------|-----------|-----------------|
| log_price | log(price) | Target transformation | - |
| days_since_last_review | Oct 1, 2020 - last_review | Recency signal | Negative |
| has_no_reviews | is.na(last_review) | Selection indicator | Negative |
| distance_to_downtown_km | Haversine formula | Spatial economics | Negative |
| host_listing_count_cat | Buckets: 1, 2-3, 4-10, >10 | Professionalism | Positive |
| availability_category | High (>180) / Low | Supply signal | Ambiguous |

**Rejected features:** name_length (no correlation), minimum_nights² (nonsensical)

---

### 3. Methods (10 Points) - ~4-5 Pages

**Requirements:**
- Comment on models
- Show R/Python model code

#### Section 3.1: Modeling Strategy

**Objective:** Minimize RMSE through systematic comparison of regression methods

**Framework:** Bias-variance tradeoff

```
Expected Prediction Error = Bias² + Variance + Irreducible Error

Simple models: High bias, low variance (underfit risk)
Complex models: Low bias, high variance (overfit risk)
```

**Approach:**
1. Start with baseline OLS (interpretable, BLUE under assumptions)
2. Add complexity: Polynomial terms (non-linearity)
3. Apply regularization: Ridge & Lasso (variance reduction)
4. Select based on validation RMSE

#### Section 3.2: Data Partitioning

**Strategy:** 80/20 train-validation split

```r
set.seed(1234)  # Reproducibility
split <- initial_split(train_clean, prop = 0.80, strata = price)
train_data <- training(split)  # 4,052 observations
valid_data <- testing(split)   # 1,013 observations
```

**Stratification:** Ensures similar price distribution in both sets

**Rationale:**
- Professor Weinman: "70-80% for training, 20-30% for testing"
- Balances training data volume vs. validation reliability
- Competition test set (test.csv) separate for final predictions

#### Section 3.3: Preprocessing Pipeline

**Implementation: tidymodels recipe**

```r
recipe_spec <- recipe(log_price ~ ., data = train_data) %>%
  
  # Step 1: Handle remaining missing values
  step_impute_median(all_numeric_predictors()) %>%
  
  # Step 2: Create dummy variables for categorical predictors
  step_dummy(all_nominal_predictors()) %>%
  
  # Step 3: Normalize numeric features (mean=0, sd=1)
  step_normalize(all_numeric_predictors())
```

**Justifications:**

**Step 1 - Median Imputation:**
- **Why median?** Robust to outliers and skew
- **Alternative:** Mean (sensitive to extremes)
- **Note:** Most missing values already handled in preprocessing

**Step 2 - One-Hot Encoding:**
- **Purpose:** Convert categorical → numeric for algorithms
- **Example:** room_type (4 levels) → 3 dummy variables
- **Baseline:** "Shared room" (omitted category)

**Step 3 - Normalization (Z-score):**
- **Formula:** x_scaled = (x - μ) / σ
- **Why necessary:**
  - Regularization penalty must be fair across features
  - Gradient descent converges faster
  - Features on different scales (km vs. count)
- **Not applied to target:** Need interpretable predictions

**Application:**
```r
recipe_prepped <- prep(recipe_spec, training = train_data)
train_processed <- bake(recipe_prepped, new_data = train_data)
valid_processed <- bake(recipe_prepped, new_data = valid_data)
```

#### Section 3.4: Model Specifications

**Model 1: Ordinary Least Squares (Baseline)**

**Formulation:**
```
min_β ∑(yᵢ - xᵢᵀβ)²
```

**R Implementation:**
```r
lm_spec <- linear_reg() %>%
  set_engine("lm") %>%
  set_mode("regression")

lm_workflow <- workflow() %>%
  add_recipe(recipe_spec) %>%
  add_model(lm_spec)

lm_fit <- fit(lm_workflow, data = train_data)
```

**Theoretical properties:**
- Gauss-Markov: BLUE under assumptions
- Closed-form solution: β̂ = (XᵀX)⁻¹Xᵀy
- Direct coefficient interpretation

**Advantages:**
- Fast computation
- Interpretable coefficients
- Statistical inference (p-values)

**Limitations:**
- Assumes linearity
- No feature selection
- Sensitive to multicollinearity

---

**Model 2: Polynomial Regression**

**Formulation:**
```
y = β₀ + β₁x + β₂x² + ε
```

**Applied to:** distance_to_downtown_km (non-linear decay expected)

**R Implementation:**
```r
poly_recipe <- recipe_spec %>%
  step_poly(distance_to_downtown_km, degree = 2)

poly_workflow <- workflow() %>%
  add_recipe(poly_recipe) %>%
  add_model(lm_spec)

poly_fit <- fit(poly_workflow, data = train_data)
```

**Rationale:**
- Urban economics: Exponential distance decay
- Captures diminishing distance penalty
- Degree 2 balances flexibility vs. overfitting

---

**Model 3: Ridge Regression (L2 Regularization)**

**Formulation:**
```
min_β ∑(yᵢ - xᵢᵀβ)² + λ∑βⱼ²
```

**Penalty:** L2 norm (sum of squared coefficients)

**R Implementation:**
```r
ridge_spec <- linear_reg(penalty = tune(), mixture = 0) %>%
  set_engine("glmnet") %>%
  set_mode("regression")

ridge_workflow <- workflow() %>%
  add_recipe(recipe_spec) %>%
  add_model(ridge_spec)

# Hyperparameter tuning
ridge_tune <- tune_grid(
  ridge_workflow,
  resamples = vfold_cv(train_data, v = 5),
  grid = expand.grid(penalty = 10^seq(-3, 3, length.out = 20))
)

# Select best λ
best_ridge <- select_best(ridge_tune, metric = "rmse")
ridge_final <- finalize_workflow(ridge_workflow, best_ridge)
```

**Theoretical justification:**
- Addresses multicollinearity (correlated features)
- Shrinks coefficients toward zero
- Reduces variance at cost of small bias

**When Ridge excels:**
- Many correlated predictors (dummy variables, polynomial terms)
- Prediction accuracy > interpretation
- All features potentially relevant

---

**Model 4: Lasso Regression (L1 Regularization)**

**Formulation:**
```
min_β ∑(yᵢ - xᵢᵀβ)² + λ∑|βⱼ|
```

**Penalty:** L1 norm (sum of absolute coefficients)

**R Implementation:**
```r
lasso_spec <- linear_reg(penalty = tune(), mixture = 1) %>%
  set_engine("glmnet") %>%
  set_mode("regression")

lasso_workflow <- workflow() %>%
  add_recipe(recipe_spec) %>%
  add_model(lasso_spec)

# Tuning (same as Ridge)
lasso_tune <- tune_grid(
  lasso_workflow,
  resamples = vfold_cv(train_data, v = 5),
  grid = expand.grid(penalty = 10^seq(-3, 3, length.out = 20))
)
```

**Key difference from Ridge:**
- Sets coefficients EXACTLY to zero
- Performs automatic feature selection
- Sparse solution (fewer features)

**When Lasso excels:**
- True model is sparse (only subset of features matter)
- Interpretability important
- High-dimensional data (p >> n)

**Trade-off:**

| Criterion | Ridge | Lasso |
|-----------|-------|-------|
| Sparsity | All β ≠ 0 | Some β = 0 |
| Feature selection | No | Yes |
| Interpretability | Lower | Higher |
| Correlated features | Distributes | Picks one |

---

#### Section 3.5: Model Evaluation

**Metric:** Root Mean Square Error (RMSE)

```
RMSE = √(1/n ∑(yᵢ - ŷᵢ)²)
```

**Two scales:**
1. RMSE(log_price) - On transformed scale
2. RMSE(price) - After back-transformation: exp(log_price)

**Prediction process:**
```r
# Predict on validation set
predictions <- predict(fitted_model, new_data = valid_data)

# Calculate RMSE (log scale)
rmse_log <- valid_data %>%
  mutate(pred = predictions$.pred) %>%
  rmse(truth = log_price, estimate = pred)

# Calculate RMSE (dollar scale)
rmse_dollars <- valid_data %>%
  mutate(pred_price = exp(predictions$.pred)) %>%
  rmse(truth = price, estimate = pred_price)
```

**Selection criterion:** Lowest validation RMSE

---

### 4. Results (10 Points) - ~3-4 Pages

**Requirements:**
- Present model results
- Compare models using RMSE
- Comment on model selection

#### Section 4.1: Model Performance Comparison

**Table 5: Validation RMSE Comparison**

| Model | λ (if applicable) | RMSE (log_price) | RMSE ($) | R² | Features Used |
|-------|-------------------|------------------|----------|-----|---------------|
| OLS Baseline | - | *TBD* | *TBD* | *TBD* | All (22) |
| Polynomial (d=2) | - | *TBD* | *TBD* | *TBD* | 23 |
| Ridge | λ = *TBD* | *TBD* | *TBD* | *TBD* | All (22) |
| Lasso | λ = *TBD* | *TBD* | *TBD* | *TBD* | *TBD* (sparse) |

**Best model:** [Determine from results]

**Performance gain:** [Calculate] % improvement over baseline

#### Section 4.2: Hyperparameter Tuning

**Figure 4: Ridge Tuning Curve**
- X-axis: log₁₀(λ)
- Y-axis: Cross-validated RMSE
- Shows optimal λ selection

**Figure 5: Lasso Tuning Curve**
- Shows sparsity (number of non-zero coefficients)
- Optimal λ balances accuracy vs. simplicity

#### Section 4.3: Feature Importance

**Table 6: Most Important Predictors (from best model)**

| Feature | Coefficient | Interpretation |
|---------|-------------|----------------|
| distance_to_downtown_km | β = *TBD* | [%] price decrease per km |
| room_type=Entire home | β = *TBD* | [%] premium vs. shared |
| days_since_last_review | β = *TBD* | Effect of review recency |
| host_listing_count_cat | β = *TBD* | Professional host premium |
| ... | ... | ... |

*Note: If Lasso selected, show only non-zero coefficients*

**Interpretation:**
- Validate theoretical expectations
- Spatial economics confirmed: Distance matters
- Signaling theory: Reviews and host experience matter

#### Section 4.4: Model Selection Justification

**Final model choice:** [Based on results]

**Rationale:**
1. **Performance:** Lowest validation RMSE
2. **Stability:** [Comment on cross-validation variance]
3. **Interpretability:** [Trade-off with complexity]
4. **Parsimony:** [If Lasso, discuss feature selection]

**Example justification:**
```
Lasso regression achieved the lowest validation RMSE (TBD) with λ = TBD, 
representing a X% improvement over the baseline OLS model. The model 
selected Y of 22 features as non-zero, providing both strong predictive 
accuracy and interpretability. Key retained features align with theoretical 
expectations: distance_to_downtown_km (spatial economics), room_type 
(hedonic pricing), and days_since_last_review (information signaling).
```

#### Section 4.5: Prediction Workflow

**Final training:**
```r
# Refit best model on full training data (4,052 + 1,013)
final_model <- fit(best_workflow, data = train_clean)

# Generate predictions for competition test set
test_predictions <- predict(final_model, new_data = test) %>%
  mutate(price = exp(.pred))  # Back-transform

# Create submission file
submission <- test_predictions %>%
  select(id, price) %>%
  write_csv("submission.csv")
```

**Submission:**
- File uploaded to Kaggle
- Competition RMSE: [Await leaderboard result]

---

### 5. Findings (Summary) - ~1 Page

**Recapitulate key results:**

#### Main Findings

1. **Model Performance:**
   - Best model: [Name]
   - Validation RMSE: [Value]
   - Improvement over baseline: [%]

2. **Important Predictors:**
   - **Distance to downtown:** Most important (spatial economics validated)
   - **Room type:** Strong effect (entire home premium ~[%])
   - **Review recency:** Significant (recent reviews → [%] higher price)
   - **Host professionalism:** Moderate effect ([%] premium for multi-listing hosts)

3. **Theoretical Validation:**
   - Hedonic pricing theory confirmed: Property characteristics matter
   - Spatial economics confirmed: Location premium exists
   - Information signaling confirmed: Reviews and host experience matter

#### Methodological Insights

1. **Log transformation critical:** Addresses skewness, improves accuracy
2. **Regularization helps:** Ridge/Lasso outperform OLS (multicollinearity)
3. **Feature engineering matters:** Domain knowledge improves predictions

#### Limitations & Future Work

1. **Temporal dynamics:** Data from 2017-2019; may not reflect current market
2. **Seasonal effects:** Not captured (availability is proxy)
3. **External data:** Could include crime rates, transit access, attractions
4. **Non-linear methods:** Random forest, XGBoost for comparison
5. **Ensemble methods:** Combine multiple models for robustness

---

## Additional Sections

### Appendix A: Code Documentation

**Complete R script** with:
- Section-by-section comments
- Function definitions
- Reproducibility instructions

**Structure:**
```r
# ========================================
# 1. SETUP
# ========================================
library(tidyverse)
library(tidymodels)
set.seed(1234)

# ========================================
# 2. DATA LOADING
# ========================================
train <- read_csv("train.csv")
test <- read_csv("test.csv")

# ... (continue for all sections)
```

### Appendix B: Exploratory Data Analysis Plots

**Additional visualizations:**
- Correlation matrix
- Distribution of number_of_reviews
- Availability patterns
- Neighborhood distributions

### Appendix C: Residual Diagnostics

**For best model:**
- Residuals vs. fitted values
- Q-Q plot (normality check)
- Scale-location plot (homoscedasticity)
- Residuals vs. leverage (influential points)

---

## Writing Checklist

### Before Submission

- [ ] Executive summary concise and complete
- [ ] All tables numbered and referenced in text
- [ ] All figures numbered with captions
- [ ] Code blocks properly formatted
- [ ] References cited where appropriate
- [ ] Page limit: 15 ±10% (13.5-16.5 pages)
- [ ] Team members listed on front page
- [ ] LaTeX compilation successful
- [ ] PDF generated and reviewed
- [ ] Code submitted to ILIAS
- [ ] Report submitted to ILIAS

### Quality Checks

- [ ] No undefined variables or notation
- [ ] Consistent terminology throughout
- [ ] Results tables filled with actual values
- [ ] Interpretations match coefficients
- [ ] Theoretical justifications present
- [ ] Code comments sufficient
- [ ] Professional formatting
- [ ] Proofread for typos/grammar

---

## Quick Reference: Point Distribution

| Section | Points | Pages | Priority |
|---------|--------|-------|----------|
| Executive Summary | 10 | 1 | High |
| Dataset (EDA + Wrangling) | 5 | 2-3 | Medium |
| Methods (Models + Code) | 10 | 4-5 | High |
| Results (RMSE + Selection) | 10 | 3-4 | High |
| **Total** | **35** | **~15** | - |

**Strategy:**
1. **High priority:** Executive Summary (10P), Methods (10P), Results (10P)
2. **Medium priority:** Dataset (5P) - already mostly done
3. **Ensure:** Code well-documented, RMSE comparison clear, model selection justified

---

*Use this outline to write report sections systematically*  
*Reference Academic_Methodology.md for detailed theoretical justifications*  
*Reference Project_Summary.md for implementation details*

