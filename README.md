# ChurnSight-XAI

### Cost-Sensitive and Explainable AI for Telecom Customer Churn Prediction

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Ensemble-2E8B57)
![Explainable AI](https://img.shields.io/badge/Explainable%20AI-SHAP%20%7C%20LIME-orange)
![Project](https://img.shields.io/badge/Project-Academic-6C63FF)

**ChurnSight-XAI** is an end-to-end machine-learning project for identifying telecom customers who may stop using a service. It combines a weighted ensemble of gradient-boosting models with explainability techniques and business-oriented churn-risk analysis.

> The repository contains the analysis notebook, project documentation, selected aggregate evaluation outputs, and visualizations. The original dataset and serialized model artifacts are intentionally not included.

## Project highlights

- Exploratory data analysis and preprocessing for the Expresso telecom churn dataset.
- Categorical encoding, missing-value imputation, feature scaling, and Boruta feature selection.
- SMOTE applied to the training data to address class imbalance.
- XGBoost, CatBoost, and LightGBM model development and comparison.
- Weighted soft-voting ensemble (TriBoost) and baseline model evaluation.
- Model interpretation with SHAP and LIME.
- Churn-risk segmentation, threshold optimization, probability calibration, and additional interpretation analyses.

## Dataset

This project uses the **Expresso Churn Prediction Challenge** dataset from Zindi. The dataset is not redistributed in this repository. Obtain access from the [official Zindi competition page](https://zindi.africa/competitions/expresso-churn-prediction-challenge) and follow its terms and conditions.

See [`DATASET.md`](DATASET.md) for dataset details and expected filenames.

After obtaining the data, place `train.csv` and `test.csv` in the repository root. Do not commit these files unless you have verified that redistribution is permitted.

## Quick start (macOS / Linux)

### 1. Clone the repository

```bash
git clone https://github.com/aruneshwar-ss/ChurnSight-XAI.git
cd ChurnSight-XAI
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install jupyter ipykernel
```

### 4. Add the dataset

Place the permitted dataset files in the project root:

```text
ChurnSight-XAI/
├── train.csv
├── test.csv
└── Mini-Project-Churn prediction.ipynb
```

### 5. Launch Jupyter

```bash
jupyter notebook
```

Open `Mini-Project-Churn prediction.ipynb` and run the cells in order. Model training and explainability steps can be computationally intensive and may require substantial memory and time.

## Repository structure

```text
ChurnSight-XAI/
├── README.md
├── DATASET.md
├── requirements.txt
├── .gitignore
├── Mini-Project-Churn prediction.ipynb
└── outputs/
    ├── evaluation plots and aggregate metric tables
    ├── SHAP and LIME visualizations
    └── calibration, threshold, and risk-tier charts
```

## Selected outputs

The `outputs/` directory contains selected charts and aggregate evaluation tables to make the analysis easier to review without rerunning the full notebook. Customer-level prediction exports and large intermediate files are excluded.

## Methods and tools

| Area | Methods / libraries |
|---|---|
| Data processing | Python, pandas, NumPy, SciPy |
| Machine learning | scikit-learn, XGBoost, CatBoost, LightGBM |
| Imbalance handling | imbalanced-learn / SMOTE |
| Feature selection | Boruta |
| Explainability | SHAP, LIME |
| Visualization | Matplotlib, Seaborn |
| Notebook workflow | Jupyter |

## Team

- **Aruneshwar S**
- S Lakshman Guru Sai
- Sundar Raj S

Department of Computer Science & Engineering (AI & Data Science), SASTRA Deemed University.

## Academic use

Developed as an academic mini-project for educational and research purposes. Refer to the dataset provider's terms for data usage and redistribution conditions. No license is granted to third-party datasets.
