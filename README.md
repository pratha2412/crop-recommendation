# AI-Based Crop Recommendation System

## Project Overview

This is a **Machine Learning-powered web application** built with **Python and Streamlit** that recommends the best crop to grow based on soil nutrients (N, P, K), pH level, temperature, humidity, and rainfall. It uses a **Random Forest Classifier** trained on a Kaggle dataset of 2200+ records across 22 crop types.

---

## Project Structure

```
crop_project/
├── app.py                        # Main entry point - authentication + page routing
├── requirements.txt              # Python dependencies
├── Crop_recommendation.csv       # Dataset (2200 records, 22 crops)
├── assets/
│   ├── style.css                 # Custom dark-theme UI styling
│   ├── confusion_matrix.png      # Saved confusion matrix image
│   └── feature_importance.png    # Saved feature importance chart
├── models/
│   ├── train_model.py            # Script to train and save the ML model
│   └── crop_model.pkl            # Trained model (pickle file)
├── pages/
│   ├── dashboard.py              # Dashboard page - model stats overview
│   ├── crop_recommendation.py    # Core prediction page - input form + results
│   ├── analytics.py              # Data analysis & visualization page
│   ├── reports.py                # CSV export / report download page
│   └── about.py                  # Project info, methodology, architecture
└── utils/
    ├── preprocessing.py          # Data loading, cleaning, encoding, splitting
    ├── visualization.py          # Plotly chart creation functions
    └── helpers.py                # Crop info lookup, soil health scoring, etc.
```

---

## File-by-File Explanation

### 1. `app.py` — Main Application (Entry Point)

**Purpose:** Starts the Streamlit app, handles login/logout, and routes between pages.

**What it does:**
- Sets page config (title, icon, wide layout)
- Loads `assets/style.css` for dark theme styling
- Manages session state for authentication (`authenticated`, `username`, `current_page`)
- Shows a **login page** (any username/password works — demo auth)
- After login, displays a **sidebar** with user info, navigation radio buttons, and logout
- Uses a **page mapping dictionary** to lazy-import and call the correct `render_*()` function from the `pages/` folder based on the selected navigation item
- Pages: Dashboard, Crop Recommendation, Analytics, Reports, About

---

### 2. `models/train_model.py` — Model Training Script

**Purpose:** Trains a Random Forest Classifier and saves it as `crop_model.pkl`.

**What it does (11-step pipeline):**
1. **Load Dataset** — reads `Crop_recommendation.csv` via `utils.preprocessing.load_dataset()`
2. **Clean Data** — handles missing values (median fill) and removes duplicates
3. **Encode Labels** — converts crop names to numeric labels using `LabelEncoder`
4. **Prepare Features** — creates feature matrix `X` (N, P, K, temp, humidity, pH, rainfall) and target vector `y`
5. **Split Data** — 80% training / 20% testing with stratified splitting
6. **Train Model** — Random Forest Classifier (100 trees, max_depth=10, min_samples_split=5, min_samples_leaf=2)
7. **Evaluate Model** — computes training accuracy, test accuracy, classification report, and confusion matrix
8. **Feature Importance** — extracts and ranks feature importance scores
9. **Save Model** — saves model + label_encoder + feature_columns + accuracy + feature_importance to `crop_model.pkl` using `joblib`
10. **Visualizations** — saves `feature_importance.png` and `confusion_matrix.png` to the `assets/` folder
11. **Test Prediction** — runs a sample input through the model to verify it works

---

### 3. `pages/dashboard.py` — Dashboard Page

**Purpose:** Shows a high-level overview of the trained model and dataset.

**What it does:**
- Loads the saved model (`crop_model.pkl`) and dataset (`Crop_recommendation.csv`)
- Displays 4 key metrics in cards: **Model Accuracy**, **Crop Classes** (22), **Dataset Records** (2200), **Algorithm** (Random Forest)
- Shows **Top 4 Most Influential Features** as horizontal progress bars with percentage values
- Shows a **Dataset Snapshot** (first 6 rows) in a data table

---

### 4. `pages/crop_recommendation.py` — Crop Recommendation Page

**Purpose:** The core feature — user inputs soil/climate values and gets a crop prediction.

**What it does:**
- Loads the trained model from `crop_model.pkl`
- Displays model info: accuracy, number of crop classes, algorithm name
- Provides an **input form** with sliders for:
  - Soil Nutrients: Nitrogen (N), Phosphorus (P), Potassium (K), pH Level
  - Climate Conditions: Temperature, Humidity, Rainfall
- On clicking the **"Predict Best Crop"** button:
  1. Prepares input as a numpy array
  2. Runs `model.predict()` to get the predicted crop
  3. Gets confidence score from `predict_proba()`
  4. Gets **top 3 crop recommendations** with their confidence percentages
  5. Calculates a **Soil Health Score** (N/P/K/pH normalized)
  6. Shows **Crop Information** (description, water requirement, growing season, soil type)
  7. Shows **Fertilizer Recommendation** (NPK ratio)
  8. Shows **Input Parameters Summary** table with status indicators (High/Moderate/Low)
  9. Shows **Farming Recommendations** — warnings or success messages based on temperature, humidity, rainfall, and pH levels
- Includes an expandable info section about the model's details and how it works

---

### 5. `pages/analytics.py` — Analytics Page

**Purpose:** Deep data visualization and analysis of the crop dataset.

**What it does:**
- Loads the dataset and shows overview metrics (total records, features, crop types, columns)
- Has **4 tabs** for different analyses:

  **Tab 1 — Feature Analysis:**
  - Correlation heatmap of numeric features
  - Feature statistics (describe table)
  - Interactive histogram for any selected feature

  **Tab 2 — Crop Distribution:**
  - Pie chart showing crop distribution
  - Bar chart of crop frequency
  - Crop-wise statistics table (mean N, P, K, temp, humidity, pH, rainfall per crop)

  **Tab 3 — Climate Analysis:**
  - Temperature vs Humidity scatter plot (colored by crop)
  - Rainfall distribution histogram
  - Temperature box plot
  - Humidity box plot
  - Climate summary statistics table

  **Tab 4 — Soil Analysis:**
  - NPK metrics (average and max)
  - NPK distribution histograms (side by side)
  - pH level distribution with acidic/alkaline threshold markers
  - pH classification counts (Acidic / Optimal / Alkaline)
  - Soil health score distribution histogram

- Also shows **Model Performance Analytics** section with feature importance bar chart (if model exists)

---

### 6. `pages/reports.py` — Reports Page

**Purpose:** Allows downloading the dataset and model summary as CSV.

**What it does:**
- **Dataset Export:** Loads `Crop_recommendation.csv` and provides a download button
- **Model Insights Export:** Loads `crop_model.pkl`, creates a summary DataFrame (algorithm, accuracy, classes, feature importance), and provides a download button
- Files are named with the current date (e.g., `crop_dataset_20260516.csv`)

---

### 7. `pages/about.py` — About Page

**Purpose:** Provides complete project documentation within the app.

**What it does:**
- **Project Overview** — title and description
- **Abstract** — summarizes the project's purpose and approach
- **Project Objectives** — primary and secondary goals
- **Methodology** — 7-step development approach (data collection preprocessing training evaluation web app integration testing)
- **Technologies Used** — Python, Streamlit, Scikit-learn, Pandas, NumPy, Plotly, Joblib
- **System Architecture** — 5 layers: Data Processing ML Application Visualization
- **Key Features** — crop recommendation and analytics
- **Future Scope** — IoT integration, mobile app, deep learning, disease detection, etc.
- **Project Information** — type, academic year, domain, technologies

---

### 8. `utils/preprocessing.py` — Data Preprocessing

**Purpose:** All data loading and transformation functions for model training.

**Functions:**

| Function | What it does |
|---|---|
| `load_dataset(filepath)` | Reads CSV, handles file-not-found errors |
| `clean_data(df)` | Fills missing values with median, removes duplicates |
| `encode_labels(df, label_column)` | Converts crop names to numeric using `LabelEncoder` |
| `prepare_features(df, feature_columns, label_column)` | Extracts X (features) and y (target) from DataFrame |
| `split_data(X, y, test_size, random_state)` | Train/test split with stratification |
| `scale_features(X_train, X_test)` | StandardScaler normalization |
| `get_feature_importance(model, feature_names)` | Extracts feature importance as a DataFrame |

---

### 9. `utils/visualization.py` — Visualization Utilities

**Purpose:** Creates Plotly charts used across the app and training script.

**Functions:**

| Function | What it creates |
|---|---|
| `create_feature_importance_chart(df)` | Horizontal bar chart of feature importance |
| `create_confusion_matrix_heatmap(cm, class_names)` | Heatmap of model confusion matrix |
| `create_correlation_heatmap(df)` | Correlation matrix heatmap (RdBu colorscale) |
| `create_crop_distribution_chart(df)` | Donut pie chart of crop distribution |
| `create_rainfall_analysis_chart(df)` | Scatter plot (rainfall vs temperature, colored by crop) |
| `create_accuracy_chart(scores)` | Line chart of accuracy over iterations |

All charts use `plotly_dark` template for consistent dark theme.

---

### 10. `utils/helpers.py` — Helper Functions

**Purpose:** Utility functions for crop info, soil health scoring, formatting.

**Functions:**

| Function | What it does |
|---|---|
| `get_crop_recommendation_info(crop_name)` | Returns a dict with description, water requirement, growing season, soil type, and fertilizer recommendation for known crops (rice, wheat, maize, cotton, sugarcane). Falls back to generic info for unknown crops. |
| `format_confidence_score(score)` | Converts a 0-1 score to a readable string like "92.3% (Very High Confidence)" |
| `create_status_card(title, value, status, color)` | Generates HTML for a styled status card |
| `get_soil_health_indicator(n, p, k, ph)` | Normalizes NPK values (relative to max), scores pH on optimal range, returns overall score (0-100) and status (Excellent/Good/Moderate/Poor) |
| `export_to_csv(data, filename)` | Converts DataFrame to CSV bytes for download |

---

### 11. `assets/style.css` — Custom Stylesheet (512 lines)

**Purpose:** Gives the entire app a professional dark-theme look with green accent colors.

**Key styles:**
- CSS variables for colors (`--primary-color: #00ff88`, `--dark-bg: #0a0e27`, etc.)
- Card components with hover effects and gradient backgrounds
- Metric cards with colored left borders (green/blue/yellow/red)
- Animated status indicators (pulsing dots)
- Green gradient buttons with shadow effects
- Styled input fields, sliders, tables, tabs, expanders
- Login page centered card layout
- Prediction result box with gradient border
- Custom scrollbar in green theme
- Responsive design for mobile
- Fade-in and slide-in animations

---

### 12. `Crop_recommendation.csv` — Dataset

- **2200 rows**, 8 columns: `N, P, K, temperature, humidity, ph, rainfall, label`
- **22 crop types:** rice, maize, chickpea, kidneybeans, pigeonpeas, mothbeans, mungbean, blackgram, lentil, pomegranate, banana, mango, grapes, watermelon, muskmelon, apple, orange, papaya, coconut, cotton, jute, coffee

---

### 13. `requirements.txt` — Dependencies

| Library | Purpose |
|---|---|
| `streamlit` | Web app framework |
| `pandas` | Data manipulation |
| `numpy` | Numerical computing |
| `scikit-learn` | ML model (Random Forest) |
| `plotly` | Interactive charts |
| `joblib` | Model persistence |
| `matplotlib` | Static plots (training) |
| `seaborn` | Statistical plots (training) |

---

## Approach / Methodology (How the Project Was Built)

The project follows a **7-step systematic development lifecycle:**

### Step 1: Data Collection
- Sourced the **Kaggle Crop Recommendation Dataset**
- Contains 2200+ records with 7 soil/climate features and 22 crop labels

### Step 2: Data Preprocessing
- Load data using `utils/preprocessing.py`
- Handle missing values (median imputation)
- Remove duplicate records
- Encode categorical crop names to numeric labels using `LabelEncoder`
- Split into training (80%) and testing (20%) sets with stratification

### Step 3: Model Training
- Algorithm: **Random Forest Classifier** (ensemble of 100 decision trees)
- Hyperparameters: `max_depth=10`, `min_samples_split=5`, `min_samples_leaf=2`
- Train on X_train, evaluate on X_test
- Achieves **~97-99% accuracy** on the dataset

### Step 4: Model Evaluation
- Calculate training and test accuracy
- Generate classification report (precision, recall, F1-score per crop)
- Create confusion matrix heatmap
- Analyze feature importance to find most influential factors

### Step 5: Save and Export
- Save trained model, label encoder, feature columns, accuracy, and feature importance to `crop_model.pkl` using `joblib`
- Save visualizations as PNG images

### Step 6: Web Application
- Built with **Streamlit** (Python web framework)
- 5 pages: Dashboard, Crop Recommendation, Analytics, Reports, About
- Modular architecture: `app.py` routes to page-specific `render_*()` functions
- Dark theme UI with custom CSS

### Step 7: Integration and Testing
- Web app loads the trained model and uses it for real-time predictions
- Prediction page takes user input via sliders sends to model displays results with confidence scores, soil health, crop info, and farming recommendations
- Analytics page provides interactive data exploration
- Reports page enables CSV export of dataset and model summary

---

## How to Run

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Train the model (optional - model is pre-saved)
python models/train_model.py

# 3. Run the app
streamlit run app.py

# 4. Open in browser (default: http://localhost:8501)
# Login with any username and password
```

---

## Key Technical Details

| Aspect | Detail |
|---|---|
| **ML Algorithm** | Random Forest Classifier |
| **Features** | N, P, K, Temperature, Humidity, pH, Rainfall |
| **Target** | 22 crop types |
| **Train/Test Split** | 80/20 with stratification |
| **Model Accuracy** | ~97-99% (on test set) |
| **Framework** | Streamlit (Python) |
| **Charts** | Plotly (interactive) |
| **Model File** | `models/crop_model.pkl` (Joblib) |
| **UI Theme** | Custom dark theme with green accents |
| **Authentication** | Simple demo login (any credentials work) |
| **Most Important Feature** | Typically rainfall or temperature |

---

## Quick Summary for Your Teacher

> "This is an AI-based crop recommendation system built with Python. It uses a Random Forest machine learning model trained on 2200 records of soil and climate data to predict the best crop for given conditions. The model was trained using Scikit-learn and saved with Joblib. The frontend is built with Streamlit, which provides an interactive web interface with 5 pages: a Dashboard showing model stats, a Crop Recommendation page with input sliders and predictions, an Analytics page with interactive Plotly charts, a Reports page for CSV export, and an About page documenting the project. The system follows a modular architecture with separate files for preprocessing, visualization, helpers, and page rendering. The Random Forest model analyzes 7 features Nitrogen, Phosphorus, Potassium, pH, Temperature, Humidity, and Rainfall and outputs the most suitable crop from 22 options with a confidence score."
