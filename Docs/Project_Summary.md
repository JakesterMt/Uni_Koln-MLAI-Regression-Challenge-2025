# Regression Challenge - Project Summary

> **Purpose:** Complete technical reference for the Airbnb price prediction project  
> **Last Updated:** Based on team meetings before model development completion  
> **Status:** Preprocessing & feature engineering complete; modeling in progress

---

## Quick Reference Guide

### Key Numbers
- **Data:** 5,000 training rows, 5,000 test rows
- **Outliers removed:** 53 listings (>2 SD above mean)
- **Missing values:** 460 in last_review, 400 in reviews_per_month
- **Features created:** 7 new variables
- **Train/Val split:** 80/20
- **Models planned:** OLS, Polynomial, Lasso, Ridge
- **Report length:** 15 pages ±10%

### Critical Technical Decisions
1. **Response variable:** `log_price` (not raw price)
2. **Benchmark date:** October 1, 2020
3. **Date format:** YMD (DMY failed)
4. **Outlier method:** >2 standard deviations
5. **Missing values:** Replace reviews_per_month NA with 0
6. **Most important feature:** `distance_to_downtown_km`
7. **Framework:** tidymodels (R)

### Code Sections
1. Libraries & setup (`set.seed(1234)`)
2. Load data (train_raw, test_raw)
3. Quick glimpse
4. Initial checks (duplicates, missing)
5. Summary statistics
6. Visualizations
7. Outlier removal
8. Feature engineering
9. **Baseline model** ← Handoff point (needs package install)

---

## Project Overview
**Objective:** Build a machine learning model to predict Airbnb prices in Chicago (2017-2019)  
**Evaluation Metric:** Root Mean Square Error (RMSE)  
**Deliverables:**
- Predictions file for test dataset (upload to Kaggle)
- Written report (15 pages ±10%, excluding cover & TOC)
- Well-documented R code

## Team Members & Roles
- **Muhammad Aashir:** Data preprocessing, feature engineering, model development
- **Murtaza Abbas:** Exploratory data analysis, model development, LaTeX formatting
- **Jacob Mathias:** Report writing, documentation, review
- **Doris:** (Likely dropped the course - no response)

## Dataset Details
- **Source:** Airbnb listings in Chicago
- **Training Data:** ~5,000 listings with price variable
- **Test Data:** Same size but WITHOUT price variable (to prevent cheating)
- **Variables:** 10-11 original variables
- **Date Range:** 2017-2019 listings; latest review: September 21, 2020
- **Price range:** Most ≤$3,000; 7 outliers >$9,000
- **Review dates:** 2013 (earliest) to September 21, 2020 (latest)

---

## Data Preprocessing Decisions

### 1. **Reproducibility Setup**
```r
set.seed(1234)  # For reproducible results
```

### 2. **Initial Data Exploration**
- **Functions used:**
  - `glimpse()` - Quick look at data structure
  - Summary statistics: quartiles, mean, median, mode
  - Check for duplicate IDs (none found)
  - Missing value analysis
  
### 3. **Outlier Removal**
- **Issue:** 53 extreme outliers identified
  - 7 listings priced at $9,000+
  - 46 other outliers between $3,000-$9,000
  - Majority of listings: ≤$3,000
- **Method:** Remove values >2 standard deviations above mean
- **Code approach:** Calculated after loading data, removed before visualization
- **Justification:** "Greater than two standard deviations above the mean"

### 4. **Missing Values - Detailed Analysis**

#### Last Review Date
- **Count:** 460 missing values
- **Cause:** Listings with zero reviews (never been reviewed)
- **Decision:** Keep as-is (empty/NA in date field)
- **Reasoning:** Indicates no reviews; captured separately with `has_no_reviews` indicator

#### Reviews Per Month
- **Count:** 400 missing values
- **Cause:** Division by zero when `number_of_reviews = 0`
- **Formula:** `reviews_per_month = number_of_reviews / 12`
- **Decision:** Replace NA with 0
- **Reasoning:** "It's only NA because it's dividing by zero"

#### Imputation Methods Considered (but not used):
- **Nearest Neighbor Imputation:**
  - Explained: "R predicts values for listings with zero reviews based on similar listings"
  - Example: Two 90% similar listings, one with 10 reviews, one with 0 → imputation would give 0 listing 10 reviews
  - **Rejected because:** Reviews are genuinely zero, not missing data

#### Other Variables
- **X and X1 columns:** 
  - Appeared in Murtaza's dataset
  - Cause: Empty column headers in CSV
  - Solution: Manual removal

### 5. **Date Handling - Technical Details**

#### Attempted Approach
```r
# Tried converting to DMY format using lubridate
dmy(last_review)  # FAILED - caused widespread NAs
```

#### Issues Encountered
- DMY conversion created NAs in `last_review` column
- Propagated errors to `train_raw` dataframe
- Spent 30+ minutes debugging
- Line 172 code issue identified

#### Final Solution
```r
# Keep YMD format (works reliably)
ymd(last_review)  # Working format
```

#### Benchmark Date Decision
- **Selected:** October 1, 2020
- **Reasoning:**
  - Latest review in train data: September 21, 2020
  - Latest review in test data: September 21, 2020 (verified)
  - Avoids future dates in test set
  - 10-day buffer from latest review
- **Alternative considered:** Use `Sys.Date()` - rejected because "it will change every day"
- **Review date range:**
  - Earliest: 2013-2014
  - Many listings with 2013, 2014, 2019 reviews described as "kind of garbage, no one's really using them"

#### Date Calculation
```r
days_since_last_review = as.numeric(as.Date("2020-10-01") - last_review)
```

---

## Feature Engineering - Detailed Specifications

### Data Frames
- **`train_raw`:** Original loaded training data
- **`train_fe`:** Feature engineered training data (15 original + 7 new = 22 variables)
- **`test_raw`:** Original test data (loaded but not yet processed in meeting)

### Created Variables (7-8 new features)

#### 1. `log_price` (Numeric - CRITICAL)
```r
log_price = log(price)
```
- **Purpose:** Response variable transformation
- **Reasoning:**
  - Raw price is heavily right-skewed
  - Even after removing 53 outliers, distribution still skewed
  - Log transformation creates more normal distribution
  - "Get the distribution a bit more uniform"
  - Better satisfies regression assumptions (normality of residuals)
- **Usage:** Train model on `log_price`, then exponentiate predictions

#### 2. `days_since_last_review` (Numeric)
```r
days_since_last_review = as.numeric(as.Date("2020-10-01") - last_review)
```
- **Purpose:** Recency metric for listing activity
- **Reasoning:**
  - "The less days since the last review just means that the Airbnb was used and had a favorable experience"
  - Recent reviews = actively used = better maintained
  - Customers more willing to pay for recently used listings
  - More predictive than raw date
  - **Numerical preferred over categorical:** "Whenever you have more numerical data, it tends to give better results in prediction"
- **Issue encountered:** Created many NAs initially due to date format problems (resolved)

#### 3. `has_no_reviews` (Binary Indicator)
```r
has_no_reviews = ifelse(number_of_reviews == 0, 1, 0)
```
- **Purpose:** Flag listings that have never been reviewed
- **Reasoning:**
  - ChatGPT created: "Last review indicator for no reviews ever"
  - Allows model to distinguish "no data" from "low recency"
  - Complements `days_since_last_review` (which would be NA for these)
  - "Allow the model to use the fact that a listing had no review"

#### 4. `distance_to_downtown_km` (Numeric - MOST IMPORTANT)
```r
# Chicago city center coordinates obtained
# Haversine formula (implied) for lat/long distance calculation
distance_to_downtown_meters = ...  # Created but not used
distance_to_downtown_km = distance_to_downtown_meters / 1000
```
- **Purpose:** Location premium pricing
- **Reasoning:**
  - "Airbnb listing closer to the city center would probably have a higher rent because that's where everything is. It's a premium location"
  - Chicago downtown = high demand area
  - **Team consensus:** "Most important feature engineering variable"
- **Note:** Two versions created (meters & km); likely using km version

#### 5. `host_listing_count_category` (Factor - 4 levels)
```r
# Buckets created based on host_listings_count
# Levels: "Single", "Multiple", "Many", "Super-Multi"
```
- **Aashir's approach:** 4 categories
  - Single listing (1)
  - Multiple (2-3-4)
  - Many
  - Super-Multi
- **Murtaza's approach:** Also 4 categories
  - <1
  - <10
  - <20
  - >20
- **Reasoning:**
  - "Host listings count, how many other listings that the host have"
  - "Customers have more confidence that their listings are better because they're managing a lot"
  - Professional hosts may command higher prices
  - Experience/reputation effect

#### 6. `availability_category` (Binary)
```r
availability_category = ifelse(availability_365 > 180, "High", "Low")
```
- **Threshold:** 180 days (half the year)
- **Categories:**
  - High: >180 days available
  - Low: ≤180 days available
- **Reasoning:**
  - Availability patterns correlate with pricing strategy
  - High availability might indicate lower demand OR flexible pricing
  - Combined with numeric `availability_365` for redundancy
- **Note:** Original numeric variable retained alongside binary

#### 7. ~~`name_length`~~ (Numeric - REMOVED)
```r
name_length = nchar(name)  # Character count
```
- **Purpose:** Test if listing name length correlates with price
- **Analysis:** Examined names like "Static luxury in Chicago, 2br2ba parking/barbecue"
- **Finding:** "Those are just descriptions and not the bigger name"
- **Decision:** "The longer names didn't mean any higher pricing"
- **Status:** **REMOVED** - "This is kind of useless"

#### 8. ~~`minimum_nights_squared`~~ (Numeric - REJECTED)
```r
minimum_nights_squared = minimum_nights^2
```
- **Purpose:** Test non-linear relationship
- **Decision:** "Squaring this is kind of stupid because this is just going to lead to nonsensical values"
- **Status:** **NOT IMPLEMENTED**

### Modified/Converted Variables

#### `room_type` → Factor (4 levels)
```r
room_type = as.factor(room_type)
```
- **Original:** Character variable
- **Levels (in price order):**
  1. Shared room (lowest)
  2. Private room
  3. Hotel room
  4. Entire home/apt (highest)
- **Initial consideration:** Make binary (0/1) for "easier analysis"
- **Rejected because:** "There were shared rooms as well... and hotel"
- **Final:** Keep as 4-level factor
- **Reasoning:** "Only a few shared rooms, but guess we can just make it a factor"

#### `host_id` → Character
```r
host_id = as.character(host_id)
```
- **Purpose:** Ensure it's treated as identifier, not numeric variable
- **Reasoning:** IDs should not be used numerically in regression

#### `reviews_per_month` → Replace NA with 0
```r
reviews_per_month = ifelse(is.na(reviews_per_month) & number_of_reviews == 0, 0, reviews_per_month)
```
- **Already present in data:** Not created, but cleaned
- **Reasoning:** Show "recency of reviews"
- **Debate:** 
  - Murtaza: "What's the edge that reviews would be giving over number of reviews?"
  - Aashir: Both `last_review` and `reviews_per_month` show recency
  - Decision: Keep for now, filter later if not statistically significant

### Variable Selection Philosophy

#### Numeric vs Categorical Preference
- **Observation:** "Often in regressions, whenever you have more numerical data, it tends to give better results in prediction"
- **Application:** 
  - Chose numeric `days_since_last_review` over categorical "recent/old/ancient"
  - Kept numeric `availability_365` alongside binary category
  - Considered categorical for `last_review` but rejected

#### Statistical Significance Testing
- **Approach:** "Run regression and see whether it is statistically significant or not"
- **Plan:** 
  1. Train model with ALL variables initially
  2. Check p-values/significance
  3. "Filter out the ones that are not statistically significant"
  4. Keep only relevant predictors

---

## Exploratory Data Analysis (EDA) - Detailed

### Completed Visualizations

#### 1. Price Distribution (Critical)
```r
# Raw price histogram
hist(price)  # or ggplot equivalent

# Log-transformed price
hist(log(price))
```
- **Raw distribution:**
  - Heavily right-skewed
  - Long tail with outliers
  - "Normal distribution of price ends up to $3"
  - Most listings concentrated in lower price range
- **Log-scale distribution:**
  - More uniform/"even distribution"
  - Still "pretty pretty" with some skewness
  - Better for modeling
- **Visualization note:** "Distribution on log scale. Price by room time."

#### 2. Box Plots - Price by Room Type
```r
boxplot(price ~ room_type)
```
- **Purpose:** Show price differences across categories
- **Findings:**
  - Shared rooms: Lowest prices
  - Private rooms: Higher than shared
  - Hotel rooms: Higher than private
  - Entire home: Highest prices
- **Quote:** "They just only show that shared rooms have price, private room higher, hotel rooms higher and then entire home have a higher"
- **Issues:** "Box plot has differences. The top seven ones [outliers]"
- **After outlier removal:** "They both look a lot better now. Thank God."

#### 3. Geographic Visualization
```r
# Scatter plot with lat/long colored by price
plot(longitude, latitude, col=price_category)
```
- **Quote:** "Geographic listings color price"
- **Observation:** "Few outliers but most of the listings are concentrated over in this area"
- **Considered enhancement:** "If I have time I did it for a different project overlay these points over a map Chicago"
- **Decision:** "That's not really necessary... that just takes time away"
- **Rationale:** Focus on modeling, not fancy visualization

#### 4. Summary Statistics
```r
summary(train_raw)
# Quartiles, mean, median, mode for all numeric variables
```
- **Functions used:**
  - `glimpse()` - data structure
  - `summary()` - statistical summaries
  - Price percentiles analysis
- **Quote:** "Simple summary of numerical variables like quartiles, mean median mode"
- **For report:** "Can just put [this] with a little bit of explanation or visualization for exploratory visualizations"

#### 5. Price Percentiles
```r
quantile(price, probs = seq(0, 1, 0.1))  # or similar
```
- **Purpose:** Understand price distribution
- **Mentioned:** "Examine percentile for price"
- **Output:** "This is our percentiles now... for price after removing outliers"

### Additional EDA Needed (Kaggle-Inspired)

#### Kaggle Reference Link
- **Murtaza:** "I just sent a link in the chat... they had made like good expiratory analysis graphs"
- **Language note:** "Assignment was for Python and ours is for R. But like, some steps can be common"
- **Usage:** "Take inspiration, but careful to make it not look like we plagiarized"

#### Specific Visualizations to Add

##### 1. Distribution of Number of Reviews
```r
hist(number_of_reviews)
```
- **Quote:** "We didn't make a distribution of the reviews, so they had made a distribution. So that is something that we can make as well"
- **Status:** Murtaza to create during solo work session

##### 2. Distribution Split by Room Type
```r
# Distributions of each room type separately
facet_wrap(~ room_type)
```
- **Quote:** "Distribute it in terms of like private room, shared room, hotel rooms"
- **Purpose:** Show how each category behaves

##### 3. Neighborhood Distribution (Lat/Long)
```r
# Spatial distribution by neighborhood groups
```
- **Quote:** "They also made a graph or distribution of neighborhood. Neighborhood groups based on the longitude and latitude"
- **Complexity:** Requires grouping by geographic clusters
- **Alternative:** Use distance_to_downtown instead

##### 4. Correlation Matrix/Heatmap
```r
cor(train_fe %>% select(where(is.numeric)))
corrplot(...)  # or ggplot heatmap
```
- **Murtaza's suggestion:** "Have we included a correlation map as of yet or correlation"
- **Aashir's response:** "That's a good idea. I didn't do that"
- **BUT - Important caveat:**
  - "I did that in my last project for the Airbnb data set"
  - "There were no good coral, like, meaningful correlations"
  - "So what we can see. Maybe it's different here"
- **Decision:** Try it, but expectations low
- **Status:** Murtaza to attempt during solo session

### Common Visualizations (Already Done)
- **From Kaggle:** "Our graphs common with them were the box plot and the [price distribution]"
- **Good coverage:** Box plot and distribution sufficient overlap

### EDA Philosophy
- **Quote:** "Do you think that we should be elaborating more on the expiratory analysis or you think it's sufficient?"
- **Response:** "I guess we could elaborate on it a little bit. That might be better."
- **Balance:** Need enough for report, but time-limited
- **Priority:** Models > visualizations

---

## Modeling Approach - Technical Specifications

### Data Split Strategy

#### Train/Validation Split
```r
# 80/20 split of training.csv
train_data <- ... # 80% for training
valid_data <- ... # 20% for validation
```

- **Terminology Clarification:**
  - This 20% is technically a **validation set**, not test set
  - True test set is `test.csv` (no price variable)
  - Validation set evaluates model performance during development
  
#### Split Rationale
- **Professor Weinman guidance:** "70 to 80% for training and 20 to 30 for testing"
- **Discussion board confirmation:** "Train and test remotely. To do that just split the data set into training and testing"
- **80/20 chosen** as middle ground

#### Validation vs Testing Debate
- **Murtaza's initial idea:** 80% train / 10% validate / 10% test
- **Resolution:** 80/20 sufficient because:
  - True test set exists (test.csv for final predictions)
  - 20% validation set = sufficient for model comparison
  - Standard practice in competition settings

### Preprocessing Pipeline (tidymodels recipe)

#### Recipe Steps (in order):
```r
recipe_spec <- recipe(log_price ~ ., data = train_data) %>%
  step_impute_median(all_numeric_predictors()) %>%
  step_dummy(all_nominal_predictors()) %>%
  step_normalize(all_numeric_predictors()) %>%
  # Additional steps mentioned...
```

#### 1. `step_impute_median(all_numeric_predictors())`
- **Purpose:** Handle any remaining missing values in numeric variables
- **Method:** Replace NA with median of that variable
- **Quote:** "Impute all numeric values with median. That's fine."
- **Note:** Most missing values already handled in preprocessing
- **Reasoning:** Median robust to outliers

#### 2. `step_dummy(all_nominal_predictors())`
- **Purpose:** Convert categorical variables to dummy/indicator variables
- **Applies to:**
  - `room_type` (4 levels → 3 dummies)
  - `neighbourhood` (if included)
  - `host_listing_count_category` (4 levels → 3 dummies)
  - `availability_category` (2 levels → 1 dummy)
- **Quote:** "Sector dummies. Okay."

#### 3. `step_normalize(all_numeric_predictors())`
- **Purpose:** Standardize numeric features (mean=0, sd=1)
- **Reasoning:** 
  - Different scales (e.g., distance in km vs. number of reviews)
  - Important for regularization methods (lasso/ridge)
  - "Compute numerical mean with the means are robust outliers"

#### 4. Missing Value Indicator
- **Quote:** "We have an indicator for missing days and class review to allow the model to use the fact that our listing had no review"
- **Implementation:** `has_no_reviews` binary variable (created in feature engineering)

#### 5. Additional Processing
- **Quote:** "Hard reporting is used for three base three based models. This is harmless."
- **Note:** Unclear what "hard reporting" refers to - possibly related to model fitting approach

### Models to Test

#### Course Context
- **Based on:** "All of the concepts that we've learned in regression so far in the course which is week one to three"
- **ChatGPT prompt:** "I basically gave it all of the concepts... I told her I wanted to make models based off all of these and then evaluate which one is better"

#### 1. Baseline Model: OLS Linear Regression
```r
linear_spec <- linear_reg() %>%
  set_engine("???") %>%  # Package missing - needs install
  set_mode("regression")
```

- **Status:** Code section created (Section 9: "Quick baseline model")
- **Issue:** `set_engine()` requires package that isn't installed
- **Quote:** "There's just an error over here because set engine needs a package that I haven't install over here"
- **ChatGPT strategy:** "From my initial prompt, it only gave me a baseline OLS regression. It said that it wanted me to see what the results were for this and then it would give me more"

#### 2-4. Advanced Models (Planned)
Based on course weeks 1-3 content:
- **Polynomial Regression**
- **Lasso Regression** (L1 regularization)
- **Ridge Regression** (L2 regularization)

#### Model Selection Criteria
- **Primary metric:** Root Mean Square Error (RMSE)
- **Process:**
  1. Train each model on 80% training data
  2. Evaluate on 20% validation data
  3. Compare RMSE across models
  4. "See which one has a better root mean square error and choose that"
  5. Use best model for final predictions on test.csv

### Workflow Structure

#### Section Organization
```r
# Sections identified in code:
# 1. Libraries
# 2. Load data (train_raw, test_raw)
# 3. Quick glimpse
# 4. Initial data checks (duplicates, missing)
# 5. Summary statistics
# 6. Visualizations (distributions, boxplots)
# 7. Outlier removal
# 8. Feature engineering
# 9. Quick baseline model <- Murtaza continues from here
```

#### Code Handoff
- **Aashir:** "You just need to run it tomorrow from the section number nine. Quick baseline model"
- **Issue to resolve:** Install missing package for `set_engine()`
- **Next steps:** "If you can do that then this should work and then go onwards from here I think"

### Model Evaluation Plan

#### Training Process
1. Fit model on `train_data` (80%)
2. Predict on `valid_data` (20%)
3. Calculate RMSE
4. Compare across models

#### Final Prediction
1. Select best model based on validation RMSE
2. Retrain on full `training.csv` (optional - not discussed)
3. Predict on `test.csv`
4. **Remember:** Predictions are for `log_price`
5. **Critical:** Exponentiate predictions to get actual price: `price = exp(log_price)`
6. Submit predictions to Kaggle

### Current Status (End of Meeting)

#### Completed
- ✅ Data loading and exploration
- ✅ Outlier removal (53 outliers)
- ✅ Missing value handling
- ✅ Feature engineering (7 new variables)
- ✅ Data cleaning and transformation
- ✅ Recipe/pipeline structure drafted
- ✅ Baseline model code framework

#### In Progress
- ⚠️ Baseline model has error (missing package)
- ⏸️ ChatGPT message limit reached
- 📋 Waiting for baseline results to proceed

#### Pending
- ❌ Install package for `set_engine()`
- ❌ Run baseline OLS model
- ❌ Develop polynomial/lasso/ridge models
- ❌ Compare RMSEs
- ❌ Select best model
- ❌ Generate predictions for test.csv
- ❌ Submit to Kaggle

---

## Report Requirements

### Format
- **Tool:** LaTeX (template provided on Alias)
- **Page Limit:** 15 pages ±10% (excluding cover page and TOC)
- **Code Snippets:** NOT required if code is well-documented

### Structure (based on previous course experience)
1. ~~**Literature Review** (OPTIONAL)~~
   - TA confirmed not necessary for this assignment
   - Focus on checklist items instead
2. **Exploratory Data Analysis**
   - Descriptive statistics
   - Visualizations with explanations
3. **Preprocessing**
   - Variables removed/modified and why
   - Outlier handling justification
   - Missing value treatment
4. **Feature Engineering**
   - New variables created
   - Rationale for each
5. **Predictive Modeling**
   - Models tested
   - Evaluation metrics (RMSE)
6. **Model Selection**
   - Final model choice
   - Performance comparison
7. **Results & Discussion**

### Writing Strategy
- Draft in Google Docs initially (collaborative editing)
- Transfer to LaTeX template at end
- Murtaza has LaTeX experience
- Jacob focuses on writing; Aashir/Murtaza provide technical details

---

## Technical Tools & Resources - Comprehensive

### R Environment & Packages

#### Core Packages
```r
library(tidyverse)      # Data manipulation, ggplot2
library(tidymodels)     # ML workflow framework
library(lubridate)      # Date handling (dmy, ymd)
# Additional packages likely used but not explicitly mentioned:
# - recipes (part of tidymodels)
# - parsnip (part of tidymodels) 
# - rsample (for data splitting)
```

#### Specific Functions Used
- **Data Exploration:**
  - `glimpse()` - Quick data structure view
  - `summary()` - Statistical summaries
  - `str()` - Object structure
  - `head()` / `tail()` (implied)
  - `nrow()`, `ncol()` - Dimensions
  
- **Data Cleaning:**
  - `duplicated()` - Check for duplicates
  - `is.na()` - Missing value detection
  - `complete.cases()` (implied)
  - `ifelse()` - Conditional replacements
  
- **Data Transformation:**
  - `as.factor()` - Convert to categorical
  - `as.character()` - Convert to string
  - `as.numeric()` - Convert to numeric
  - `as.Date()` - Date conversion
  - `log()` - Logarithmic transformation
  
- **Date Functions (lubridate):**
  - `dmy()` - Day-Month-Year parsing (FAILED)
  - `ymd()` - Year-Month-Day parsing (SUCCESS)
  - `Sys.Date()` - System date (considered, rejected)
  
- **tidymodels Functions:**
  - `recipe()` - Define preprocessing
  - `step_impute_median()` - Impute with median
  - `step_dummy()` - Create dummy variables
  - `step_normalize()` - Standardize features
  - `linear_reg()` - Linear regression specification
  - `set_engine()` - Choose implementation engine
  - `set_mode()` - Regression vs classification
  
- **Data Splitting:**
  - Likely `initial_split()` from rsample
  - `training()`, `testing()` to extract splits

#### Package Installation Issue
- **Problem:** `set_engine()` requires missing package
- **Quote:** "Set engine needs a package that I haven't install over here"
- **Possible packages needed:** 
  - `lm` engine: No extra package (base R)
  - `glmnet` engine: Requires `glmnet` package (for lasso/ridge)
  - `keras` engine: Requires `keras` package
- **Solution:** "If you can do that then this should work"

### Software & IDEs

#### Primary: RStudio
- **Quote:** "We're supposed to use RStudio because I think that's got more features than just a normal id"
- **Why RStudio:** More features for statistical work
- **Note:** Not just basic R console

### AI Tools & API Access

#### ChatGPT
- **Primary tool used:** "I use a lot of charge equity for this"
- **Started:** "Like in the afternoon"
- **Issue:** "My worst nightmare. Messages limit read."
- **Timing:** Hit limit around 7-8pm during meeting
- **Reset:** "When does your limit reset? Like post 12am it doesn't say anything"
- **Response:** "It's just messages limit reach. That's all it says"
- **Impact:** Blocked before completing all model code

#### Claude (Planned)
- **Recommended by team:**
  - Murtaza: "Did you try using claude? CLAUDE is, I think, more organized with the coding"
  - Jacob: "Definitely Claude 4.5 or like even opus. Amazing, but just kind of expensive"
- **Access limits:**
  - Free version: "Four to five queries per day"
  - Not sufficient for project
- **Solution: API Keys**
  - Jacob: "I got like 50 bucks credit inside my CLAUDE console"
  - API key sent to group
  - Usage: "Use it as much as you need"
  - Cost: $50 credit available
  
#### API Key Setup Instructions
- **Jacob's guidance:**
  - "Download a chat interface"
  - "Plug it into the settings"
  - "Like Claude API key, OpenAI API key, all that good stuff"
- **Suggested interfaces:**
  - Open Web UI (open source)
  - App Store downloads (for Windows)
- **Note:** Windows users (Aashir, Murtaza)

#### Cursor AI / Windsurf
- **Jacob:** "My idea of choice is literally cursor"
- **Alternative:** "Or windserf Windsor is pretty good too"
- **Usage:** Code generation and assistance
- **Team philosophy:** "We're gonna have to rely pretty heavily on AI"
- **Professor's policy:** "Allowed to use AI, but we have to make sure that it's actually right and that we actually understand what the AI created"

#### AI Code Documentation
- **Jacob's system:** "I have my system instructions set so that it always explains what it did after it did it"
- **For report:** "Use DBT to help comment some of the code for us so that we don't have to add the snippets"
- **Requirement:** "Well documented code" (no code snippets needed in report if code is documented)

### Collaboration Tools

#### WhatsApp (Primary)
- **File sharing:**
  - R code files (.R)
  - CSV files (train.csv, test.csv)
  - ChatGPT chat history exports
- **Size limits:** "They're not too big. There's only 5,000 [rows]. Like, they're not really big"
- **Within limits:** All files fit WhatsApp file size restrictions
- **Group chat:** Primary communication channel

#### Google Meet
- **Initial call:** Zoom-like service (30-minute limit issue)
- **Solution:** "I actually pay my... Well, my startup that I'm running, I actually pay for premium Google Meets"
- **Benefits:**
  - "Three hours without having to reset every single time"
  - Host can leave without ending meeting (vs Zoom)
- **Recording:** Motion note taker for automatic transcription

#### Meeting Recording
- **Tool:** Motion note taker
- **Purpose:** 
  - Automatic transcription
  - Help with report writing
  - "Majority of the report will be done automatically"
  - "Take the notes, we take the transcript, we stick into an AI"
- **Strategy:** "Get an outline of what we have to, like, what has to be in the report, like, quickly"

### External Resources

#### Kaggle Competition
- **Challenge:** "MLAI 2025 Regression Challenge"
- **Access:** Accept challenge to get data
- **Team issues:** 
  - Murtaza: "I can't see the rest of the team"
  - Account confusion: Gmail vs student email
  - "We can change. I guess there's options to send invites"

#### Kaggle Code Examples
- **Purpose:** "Find similar data sets... some steps can be common, like we can get inside"
- **Language difference:** Examples in Python, project in R
- **Caution:** "Have to be careful to make it not look like we plagiarized"
- **Shared:** Murtaza sent link in group chat
- **Value:** Good EDA visualization examples

#### Course Resources
- **Alias:** LaTeX template location
  - "Thesis and seminar official template file"
  - Need for final report formatting
- **Discussion Board:** 
  - Page limit clarification found here
  - Professor Weinman's guidance on splits
  - TA confirmation about literature review

### File Organization

#### Data Files
- **Training data:** `train.csv` (~5,000 rows)
- **Test data:** `test.csv` (~5,000 rows, no price column)
- **Processed data:** `train_fe.csv` (with feature engineering)
- **Note:** CSV has no major size issues

#### Code Files
- **Main R script:** "AI assignment one.R" (mentioned as filename)
- **Sections:** Numbered 1-9+ for organization
- **Handoff point:** Section 9 ("Quick baseline model")

#### Chat History
- **Exported from ChatGPT:** Shared with team
- **Purpose:** "If there's anything you don't understand so that you have context maybe"
- **Murtaza:** "The chat is visible" (confirmed able to open)

### Previous Course Experience

#### Programming for Data Analytics (DA2)
- **Previous project:** Ryanair dataset
- **LaTeX template:** "We were given a latex template to write the report"
- **But:** "Just a suggestion, not a requirement"
- **Aashir's group:** "Just made the report on Google Docs, not on latex because we couldn't figure out how to get that thing to work"
- **Murtaza:** "I do have some idea" about LaTeX

#### Professor Marcus Preferences
- **From previous work:**
  - Likes literature review and problem statement development
  - "How this analysis would help you like build building a problem statement by yourself"
  - Example: "How service quality is very important for customer retention"
  - Then move to preprocessing explanation
  - "Why did we remove some variables or what variables were of certain interest"
- **But for this project:**
  - TA confirmed: "It's not really necessary to do a literature review"
  - Focus on checklist: "Exploratory data analysis, predictive modeling and model selection"

---

## Timeline & Work Distribution

### Meeting 1 (Initial Discussion)
- **When:** ~30 min call + extended working session
- **Accomplished:**
  - Aligned on data preprocessing
  - Created feature engineering plan
  - Completed ~80% of preprocessing
  - Started baseline model

### Meeting 2 (Technical Work)
- **When:** Late evening (Aashir had 2am-6am night shift)
- **Accomplished:**
  - Finalized preprocessing pipeline (90% agreement)
  - Debugged date formatting issues
  - Prepared code handoff to Murtaza

### Remaining Work (at meeting end)
**Murtaza:**
- Work overnight/early morning (6am-12pm his time)
- Complete EDA visualizations
- Continue model development
- Run baseline model + additional models

**Jacob:**
- Draft report in Google Docs
- Review LaTeX template
- Start writing based on group discussion

**Aashir:**
- Sleep during shift
- Return ~12pm noon Pakistan time
- Review progress, continue model refinement

### Deadline
- **Submission:** Friday mid-afternoon
- **Buffer:** Targeting Thursday completion for review/formatting

---

## Key Decisions & Rationale

### Variables Kept
- `number_of_reviews`: Indicator of popularity
- `reviews_per_month`: Shows consistency of bookings
- `minimum_nights`: Booking restriction affects demand
- `availability_365`: Availability patterns
- `room_type`: Major price differentiator
- `neighbourhood` / lat-long: Location premium

### Variables Removed/Modified
- `last_review`: Converted to `days_since_last_review` (numeric recency measure)
- `name`: Length removed (no correlation); original kept for context
- `host_listings_count`: Converted to categorical (easier interpretation)

### Statistical Considerations
- **Log Transformation:** Price is right-skewed; log makes distribution more normal, improving regression assumptions
- **Categorical vs Numeric:** More numeric features often improve regression performance, but factors needed for room_type
- **Statistical Significance:** Plan to run regression and filter out non-significant predictors

---

## Challenges Encountered

1. **Date Formatting Issues**
   - DMY conversion caused widespread NAs
   - Reverted to YMD format after 30+ min debugging
   - Used October 1, 2020 as benchmark date

2. **ChatGPT Message Limits**
   - Hit limit during model development
   - Solution: Jacob providing Claude API key

3. **Team Member Absence**
   - Doris non-responsive (likely dropped course)
   - Redistributed work among 3 remaining members

4. **Time Pressure**
   - Assignment due Friday
   - Night shift (Aashir) complicates scheduling
   - Async work handoffs necessary

---

## Questions to Resolve

1. Should we include correlation matrix in EDA? (Previous attempts showed weak correlations)
2. Which model will perform best? (Need to complete model comparison)
3. How to best document code for LaTeX report requirement?
4. Should we create additional interaction terms? (e.g., room_type × distance)

---

## Next Steps Checklist

### Code
- [ ] Install missing package for `set_engine()`
- [ ] Run baseline OLS model
- [ ] Complete polynomial, lasso, ridge models
- [ ] Compare RMSE across all models
- [ ] Select best model
- [ ] Generate predictions on test.csv
- [ ] Add comprehensive code comments

### EDA
- [ ] Distribution of reviews visualization
- [ ] Room type breakdown charts
- [ ] Neighborhood analysis
- [ ] Consider correlation matrix

### Report
- [ ] Draft Google Doc with initial sections
- [ ] Review LaTeX template structure
- [ ] Write preprocessing section
- [ ] Write feature engineering section
- [ ] Document model comparison
- [ ] Transfer to LaTeX
- [ ] Final formatting & proofreading

### Submission
- [ ] Upload predictions to Kaggle
- [ ] Submit PDF report
- [ ] Submit documented R code

---

## Important Notes

- **No literature review required** (confirmed by TA)
- **Code snippets optional** if code is well-documented
- **Professor Marcus** prefers problem statement development and thorough preprocessing explanation
- **File size limits:** Training/test CSVs fit within WhatsApp limits (~5,000 rows each)
- **Reproducibility:** Set seed (`set.seed(1234)`) for consistent results
- **API Key:** Jacob's $50 Claude credit available for team use

---

## Contact & Resources

- **Course Discussion Board:** Check for updates (page limit clarification found there)
- **Alias:** LaTeX template location (Thesis and Seminar official template file)
- **Kaggle Competition:** MLAI 2025 Regression Challenge
- **Group Chat:** WhatsApp (primary communication)

---

## Critical Reminders & Common Pitfalls

### When Making Predictions
⚠️ **CRITICAL:** Model predicts `log_price`, NOT price!
```r
# After prediction:
predictions$price <- exp(predictions$log_price)
# Submit price column, not log_price
```

### Date Handling
⚠️ **DO NOT** try to convert to DMY format
- Spent 30+ minutes debugging
- Use `ymd()` only
- Benchmark: October 1, 2020

### Missing Values
⚠️ **reviews_per_month** NAs are NOT missing data
- They're zero reviews (division by zero)
- Always replace with 0, never impute

### Variable Names
- `train_raw` = original data
- `train_fe` = feature engineered (15 → 22 variables)
- Keep both for reference

### Model Evaluation
- Use RMSE on validation set (20%)
- NOT on training set (will be too optimistic)
- Test set (test.csv) for final submission only

---

## Important Quotes & Context

### On Time Pressure
- "We have literally no time, bro" - Aashir
- "Given how little time we have for this, I think we're gonna have to rely pretty heavily on AI"
- Deadline: Friday mid-afternoon
- Night shift complication: Aashir 2am-6am

### On Feature Engineering
- **Most important:** "Distance to downtown kilometers is the most important feature engineering variable" - Murtaza
- **Log price:** "The log price is the most important" - Murtaza
- **Name length:** "I thought it might look nice, multiple variables, but I think this is like probably the most useful one that we'll have" - then removed

### On Course Difficulty
- "This is a bit tougher, this course" - Aashir
- "I guess people just got school" [scared] - about dropouts
- Previous course (DA2) was simpler

### On AI Usage
- "I use a lot of charge equity for this because there really just wasn't enough time"
- "We're allowed to use AI, but we have to make sure that it's actually right and that we actually understand what the AI created"
- System instructions: "Always explains what it did after it did it"

### On Collaboration
- "We don't really have time to divide. We can just do we just need to finish this for now"
- "Technically no division, but everything working on every[thing]"
- Strategy: Async handoffs due to time zones & schedules

---

## Troubleshooting Guide

### If Date Conversion Fails
1. Check you're using `ymd()`, not `dmy()`
2. Verify date format in CSV is YYYY-MM-DD
3. Don't use `Sys.Date()` (changes daily)
4. Benchmark must be October 1, 2020

### If set_engine() Fails
1. Install missing package (likely `glmnet` for lasso/ridge)
2. Or use default `lm` engine for baseline
3. Check tidymodels documentation

### If NAs Appear in days_since_last_review
1. This is expected for listings with no reviews
2. `has_no_reviews` indicator captures this
3. Don't impute - let model handle with indicator

### If RMSE Seems Too High
1. Verify you're using `log_price` as response
2. Check you didn't include test data in training
3. Ensure outliers were removed
4. Check feature engineering was applied to both train/val

### If Predictions Are Negative or >$10,000
1. You forgot to exponentiate: `exp(log_price)`
2. Or you're submitting log_price instead of price
3. Price range should be roughly $50-$3,000 for most

---

*Last Updated: Based on transcript from team meetings*  
*Status: Preprocessing complete; Model development in progress*  
*Document Purpose: Complete technical reference to avoid re-reading transcript*

---

## Related Documents

### For Academic Thesis Writing

**📘 Academic_Methodology.md** - Complete theoretical framework
- Research objectives & problem formulation
- Theoretical justifications (hedonic pricing, spatial economics, signaling theory)
- Statistical reasoning for all decisions (outlier removal, log transformation, etc.)
- Model selection theory (bias-variance tradeoff)
- Mathematical formulations and proofs
- Literature references

**📋 Report_Outline_Final.md** - Structured thesis template
- Maps directly to grading rubric (35 points)
- Section-by-section content guide
- Tables and figures templates
- Code documentation structure
- Writing checklist

### For Implementation

**📊 Project_Summary.md** (this document) - Technical reference
- All implementation details from meetings
- Specific code decisions and rationale
- Troubleshooting guide
- Team collaboration notes

**✍️ Report_Draft.md** - Initial report draft
- Executive summary in progress
- Dataset section outline
- Methods placeholder
- Results structure

### Usage Guide

**When writing the thesis:**
1. Use `Report_Outline_Final.md` as your structure
2. Pull theory from `Academic_Methodology.md`
3. Get implementation details from `Project_Summary.md`
4. Fill in results after model training

**When coding:**
1. Reference `Project_Summary.md` for decisions made
2. Check `Academic_Methodology.md` for why those decisions
3. Ensure code comments align with theoretical justifications

