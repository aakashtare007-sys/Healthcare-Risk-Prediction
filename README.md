# Healthcare Risk Prediction

A Python and Streamlit machine-learning project that explores patient outcome prediction using structured healthcare data.

## Project overview

The Jupyter notebook prepares patient, diagnosis, outcome, and laboratory data, engineers features, and trains a **Logistic Regression** classifier. The trained model is saved as `Risk_Model.pkl` and loaded by the Streamlit interface.

> **Educational project only:** This repository is not a medical device and must not be used for diagnosis, treatment, triage, or real clinical decisions.

## Technologies

- Python
- Pandas and NumPy
- Scikit-learn (Logistic Regression, train/test split, evaluation metrics)
- Joblib (model persistence)
- Streamlit (interactive interface)
- Matplotlib (ROC curve visualization in the notebook)
- Jupyter Notebook

## Repository files

| File | Purpose |
| --- | --- |
| `Risk_Model1.ipynb` | Notebook for data preparation, feature engineering, model training, and evaluation |
| `Risk_Model.py` | Streamlit application script |
| `Risk_Model final.py` | Second copy of the Streamlit application script |
| `Risk_Model.pkl` | Serialized trained model loaded by the Streamlit app |
| `patients.xlsx` | Patient dataset |
| `labs.csv` | Laboratory test records |
| `diagnoses.csv` | Diagnosis ID lookup |
| `outcomes.csv` | Outcome ID lookup |
| `heart-disease.csv` | Additional heart-disease dataset; it is not referenced by the current notebook workflow |

## Features used by the notebook

The notebook creates these model input features:

- `Age`
- `LengthOfStay` (calculated from admission and discharge dates)
- `TreatmentCost`
- `AbnormalLabCount` (derived from selected laboratory test results)

The notebook maps the outcome labels to three encoded classes:

- `0`: Recovered
- `1`: Complicated
- `2`: Deceased

It uses a 70/30 train/test split with `random_state=42` and trains Logistic Regression with `max_iter=500`. The notebook includes accuracy, classification-report, confusion-matrix, and ROC-curve evaluation work.

## Setup

1. Clone this repository:

   ```bash
   git clone https://github.com/aakashtare007-sys/Healthcare-Risk-Prediction.git
   cd Healthcare-Risk-Prediction
   ```

2. Create and activate a virtual environment (recommended):

   **Windows**
   ```bash
   python -m venv .venv
   .venv\\Scripts\\activate
   ```

   **macOS/Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Run the Streamlit application

The application loads the existing `Risk_Model.pkl` file from the project directory.

```bash
streamlit run "Risk_Model final.py"
```

You can also run the other copy:

```bash
streamlit run Risk_Model.py
```

## Notebook data-file note

The notebook currently reads `patients.csv`, but the repository contains `patients.xlsx`. To create the CSV expected by the notebook, run this once from the project directory:

```python
import pandas as pd

patients = pd.read_excel("patients.xlsx")
patients.to_csv("patients.csv", index=False)
```

Then open `Risk_Model1.ipynb` and run its data-preparation and training cells. The Streamlit app uses the already-saved `Risk_Model.pkl`; retrain and save the model again if you change the training data or model code.

## Current limitations to review

- The notebook trains a **three-class outcome model** (Recovered, Complicated, Deceased), while the current Streamlit scripts display a simplified High Risk/Low Risk label and use the probability at class index 1. These interpretations do not fully match the notebook's three outcome classes and should be corrected before relying on the displayed labels or probability.
- The notebook contains exploratory/duplicate cells from development. Review and clean the workflow before treating it as a reproducible production pipeline.
- The notebook's abnormal-lab rules are simplified project assumptions, not clinical reference ranges.

## Data privacy

Only publish datasets that you have permission to share and that contain no directly or indirectly identifiable patient information. Do not upload real patient records, credentials, secrets, or private medical information.

## Disclaimer

This project is for learning and portfolio demonstration. Predictions are not clinically validated and must not guide medical decisions.
