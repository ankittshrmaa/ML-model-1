I start learing AI, and this is my First ML progarm, ist too simple but neccesory. 
# ML Model – Salary Prediction
#Goal

Build a simple Machine Learning model that predicts **salary** based on:

* Years of experience
* Test score (out of 10)
* Interview score (out of 10)

This project is meant to practice **data preprocessing, linear regression, and basic ML workflow using Python**.

---

## Tech Stack

* Python 3
* Pandas (data handling)
* NumPy (numerical operations)
* scikit-learn (Linear Regression)

---

## Project Structure

```
ML-model-1/
│── hire.csv        # Dataset
│── index.py        # ML training & prediction script
│── README.md       # Project documentation
```

---

## Dataset (`hire.csv`)

The dataset contains the following columns:

* `experience` – Work experience (in words: two, five, etc.)
* `test_score(out of 10)` – Candidate test score
* `interview_score(out of 10)` – Interview performance score
* `salary($)` – Target value

Missing values are handled and text-based experience values are converted into numbers.

---

## How the Model Works

1. Load CSV data using Pandas
2. Convert experience words to numeric values
3. Handle missing test scores
4. Train a **Linear Regression** model
5. Predict salary for new input values

---

## How to Run

### 1. Create virtual environment (optional but recommended)

```
python -m venv .venv
.venv\Scripts\activate
```

### 2. Install dependencies

```
pip install pandas numpy scikit-learn word2number
```

### 3. Run the project

```
python index.py
```

---

## Output

The script trains a linear regression model and prints salary predictions based on input features.

---

## Learning Purpose

This project focuses on:

* Understanding ML data flow
* Feature preprocessing
* Linear Regression fundamentals
* Clean project structure
