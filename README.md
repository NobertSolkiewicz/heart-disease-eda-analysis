# Heart Disease Analysis – EDA & Data Storytelling

## Project Overview
This project focuses on exploratory data analysis (EDA) of a heart disease dataset.
The goal was to identify which factors differentiate patients with heart disease from healthy individuals and to build a clear data-driven narrative.

---

## Objectives
- Perform full exploratory data analysis (EDA)
- Identify patterns and relationships in the data
- Compare features between healthy and diseased patients
- Build clear and interpretable insights
- Practice data storytelling

---

## Dataset
The dataset contains medical attributes such as:
- Age
- Blood pressure
- Cholesterol level
- Maximum heart rate (`thalach`)
- ST depression (`oldpeak`)
- Chest pain type (`cp`)
- Target variable (presence of heart disease)

---

## Analysis Approach

The analysis focused on comparing features between:
- Patients with heart disease (`target = 1`)
- Patients without heart disease (`target = 0`)

Key techniques used:
- GroupBy aggregations (mean, median)
- Distribution analysis
- Boxplots and categorical comparisons

---

## Key Insights

### 1. Weak Predictors
- Blood pressure and cholesterol did **not show clear differences** between healthy and diseased patients
- These variables were **not strong discriminators** in this dataset

---

### 2. Strong Numerical Indicators
- **Maximum heart rate (`thalach`)**
  - Patients with heart disease had significantly higher values (~20 bpm difference)

- **ST depression (`oldpeak`)**
  - Healthy patients showed higher values compared to diseased ones
  - This result is somewhat **counterintuitive**, suggesting dataset-specific behavior

---

### 3. Most Important Factor – Chest Pain Type
- Chest pain type showed the **strongest relationship with disease**
- Risk varied significantly:
  - Atypical angina → ~80% disease rate
  - Non-anginal pain → ~77%
  - Typical angina → ~25%

This indicates that **type of symptoms is more informative than traditional metrics like cholesterol**

---

## Key Takeaways

- Not all commonly assumed health indicators (e.g., cholesterol) are strong predictors
- Variables related to **physical response and symptoms** are more informative
- Data analysis requires **critical thinking**, especially when results are non-intuitive

---

## Example Visualization

### Target vs Choresterol
![Target vs Choresterol](images/target_by_cholesterol.png)

### Target vs Max Heart Rate
![Target vs Max Heart Rate](images/target_by_max_heart_ratepng.png)

### Target vs Oldpeak
![Target vs Oldpeak](images/target_by_oldpeak.png)

### Target vs Resting blood pressure blood pressureterol
![Target vs Resting blood pressure](images/target_by_resting_blood_pressure.png)

---
## Tools Used

- Python
- pandas
- matplotlib
- seaborn

---

## Future Improvements

- Apply machine learning models (classification)
- Feature importance analysis
- Correlation matrix exploration
- Work with a larger or more realistic dataset

---