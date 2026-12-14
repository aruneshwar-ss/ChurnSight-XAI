# Dataset information

## Dataset used

**Expresso Churn Prediction Challenge** (Zindi).

Official competition page: https://zindi.africa/competitions/expresso-churn-prediction-challenge

This project uses telecom customer activity data for binary churn prediction. The dataset is not included in this repository. Download it only through a source where you have permission to use it, and follow the provider's terms.

## Expected files

The notebook currently expects these files in the repository root:

- `train.csv`
- `test.csv`

```text
ChurnSight-XAI/
├── train.csv       # keep local; do not commit
├── test.csv        # keep local; do not commit
└── Mini-Project-Churn prediction.ipynb
```

The `.gitignore` file excludes these filenames from Git by default. Before committing, run `git status --short` and confirm that neither dataset file is staged.

## Run on macOS

From the repository directory, activate your virtual environment and install dependencies:

```bash
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip install jupyter ipykernel
jupyter notebook
```

Open the notebook and execute its cells in order after placing the permitted dataset files in the project root.
