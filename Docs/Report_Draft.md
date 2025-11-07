# Report Draft

## Executive Summary [PENDING]

This project targets RMSE-minimised price prediction for Chicago Airbnb listings collected between 2017 and 2019, the opening challenge in the Machine Learning & AI course . The team has completed comprehensive exploratory analysis, data cleaning, and feature engineering in R (tidyverse + tidymodels), resulting in a reproducible workflow that eliminates extreme price outliers, imputes review metrics, and enriches the dataset with domain-informed predictors such as review recency and distance to downtown . The cleaned training set currently contains roughly 5,065 listings after removing 53 high-price outliers from the original 5,118 records .

Modelling is structured around a shared preprocessing recipe (median imputation, one-hot encoding, normalisation) and an 80/20 stratified split to manage the withheld competition test set . Candidate learners include baseline and polynomial linear regressions plus lasso, ridge, random forest, and XGBoost pipelines, all slated for cross-validated tuning once outstanding package dependencies are resolved .

Results will be consolidated in the prepared comparison table, after which the team will finalise model selection, refit on the full cleaned dataset, and submit predictions. Pending those RMSE outcomes, remaining tasks include documenting insights on feature influence, updating the LaTeX report template, and producing the final PDF deliverable .

## Dataset

### Data Overview

- The original training CSV contains 5,118 Airbnb listings located in Chicago with observed nightly prices between 2017 and 2019; after removing 53 extreme price outliers the working dataset retains ~5,065 rows .
- The downstream evaluation metric is root mean squared error (RMSE), so profiling focuses on variance drivers that could affect prediction error .

### Exploratory Data Analysis Highlights

- Price distribution is heavily right-skewed, motivating both log-price visual inspection and eventual transformation .
- Room-type boxplots show systematic price differences (Entire home/apt > Hotel room > Private room > Shared room), grounding later modelling of categorical effects .
- Spatial scatterplots against latitude/longitude reveal dense clusters near downtown Chicago, supporting distance-based features .

### Data Cleaning and Wrangling

- Duplicate listing IDs were checked and none remained after initial screening .
- Extreme price outliers (listings above mean + 2 standard deviations, e.g., >9,000 USD) were removed, eliminating 53 rows while keeping the main market signal .
- Missingness review determined that `reviews_per_month` NAs come from listings with zero reviews; these cases were imputed with zero while preserving other variables for later handling .
- `last_review` missing values were retained for downstream feature engineering rather than dropped, enabling explicit “never reviewed” signals .

### Feature Engineering Decisions

- Target variable `log_price = log1p(price)` reduces skew and stabilises variance for linear models .
- `days_since_last_review` converts review timestamps into a recency metric; NA values indicate listings with no reviews for separate treatment .
- `dist_to_downtown_km` measures haversine distance from the Chicago city centre (lat 41.8781, lon -87.6298), capturing the premium of central locations .
- `host_listing_count_cat` buckets host professionalism (single, small, multi, super) to reflect resource leverage across hosts .
- `high_availability` flags listings open more than half the year, signalling supply-side flexibility .
- Feature experiments like `name_length` and polynomial minimum-night transforms were discarded after the team confirmed little predictive value .

## Methods

### Modelling Strategy Overview

- The team committed to comparing multiple regression approaches—baseline ordinary least squares, polynomial extensions, and regularised variants (lasso, ridge)—to minimise RMSE on held-out data .
- Additional model families (random forest and XGBoost) were queued for evaluation after baseline tuning, leveraging the same preprocessing workflow for fairness .

### Data Partitioning

- Because the competition test CSV omits the `price` target, the group split the labelled training data internally into training and validation sets to enable out-of-sample RMSE assessment .
- An 80/20 stratified split on price quartiles preserves the target distribution between partitions, yielding 80% of records for fitting and 20% for validation .

### Preprocessing Pipeline (Tidymodels Recipe)

- Numeric predictors are median-imputed to guard against residual missingness; `days_since_last_review` receives an explicit NA indicator before imputation so models can exploit “never reviewed” cases .
- Categorical predictors (e.g., `room_type`, `host_listing_count_cat`) are one-hot encoded, supporting both linear and tree-based estimators .
- All numeric predictors are normalised (centered and scaled) to stabilise optimisation for regularised linear models .
- The recipe is prepped once and then baked for both training and validation frames, ensuring consistent transformations downstream .

### Baseline Workflow Implementation

- The initial workflow pairs the recipe with a parsnip linear regression engine (`lm`) and evaluates predictions on the validation fold .
- Outputs include RMSE on the log-transformed target and on the back-transformed price scale, establishing a benchmark before introducing regularisation or non-linear learners .

## Results [PENDING]

### Planned Evaluation Structure

- All candidate models will report RMSE on the validation split alongside runtime notes. The intended comparison table is prepared below for future population.

| Model | Key Hyperparameters | Validation RMSE (log price) | Validation RMSE (price) | Notes |
| --- | --- | --- | --- | --- |
| Linear Regression (baseline) | – | *TBD* | *TBD* | Workflow created; awaiting dependency install to complete fit . |
| Polynomial Regression | Degree TBD | *TBD* | *TBD* | *Placeholder* |
| Lasso Regression | λ tuned via CV | *TBD* | *TBD* | *Placeholder* |
| Ridge Regression | λ tuned via CV | *TBD* | *TBD* | *Placeholder* |
| Random Forest | mtry, trees | *TBD* | *TBD* | *Placeholder* |
| XGBoost | depth, eta, nrounds | *TBD* | *TBD* | *Placeholder* |

### Next Steps Before Reporting Results

- Resolve the outstanding `set_engine` package dependency and re-run the baseline workflow to capture first RMSE figures .
- Execute cross-validated tuning for each regularised and tree-based model using the shared recipe; populate the comparison table with observed RMSE scores .
- After selecting the best-performing model, refit on the full training dataset (post-cleaning) and generate predictions for the competition test set .

## Findings [PENDING]

### Key Insights to Capture

- Summarise performance deltas once RMSE values are available, highlighting the winning model and its margin over the baseline.
- Document which engineered predictors (e.g., `dist_to_downtown_km`, `days_since_last_review`) materially influenced the final model, informed by coefficient magnitudes or feature importance rankings.
- Note any trade-offs or residual errors (e.g., underestimation of premium listings) observed during validation once diagnostics are computed.

### Model Selection Narrative

- Justify the final model choice using RMSE evidence and qualitative considerations (stability, interpretability) after tuning is complete.
- Describe how hyperparameter tuning shaped the selection (e.g., optimal λ for lasso vs. ridge) to show methodological rigour.

### Recommendations and Next Steps

- Outline immediate actions: final training on full dataset, generation of submission CSV, and documentation updates .
- Capture longer-term enhancements (additional features, alternative validations) if time permits before submission deadline.
