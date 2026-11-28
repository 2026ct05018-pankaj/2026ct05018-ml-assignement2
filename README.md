# Machine Learning Classification Assignment — 2026CT05018

This repository implements five binary classification models using the **UCI Bank Marketing** dataset.

## a. Problem statement

Predict whether a bank client subscribes to a term deposit.

- **Target variable:** `y`
- **Positive class:** `yes` — the client subscribed
- **Negative class:** `no` — the client did not subscribe

## b. Dataset description

- **Name:** Bank Marketing
- **Source:** [UCI Machine Learning Repository — Bank Marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing)
- **Source file:** `bank-full.csv`
- **Instances:** 45,211 rows in the original dataset
- **Predictors:** 16 input features
- **Feature types:** Numeric and categorical features covering client demographics, financial status, contact details, and previous campaign information
- **Target type:** Binary categorical variable
- **Why selected:** It is a public real-world classification dataset with more than 1,000 instances and at least 12 features. It contains mixed feature types, duplicate records, source `unknown` category values, and a substantially imbalanced target.
- **Missing values:** The source represents some unavailable categorical values as `unknown`; the notebook converts these values to missing and imputes them inside the preprocessing pipeline.
- **Duplicates:** Duplicate records are identified and removed before the train/test split.
- **Class imbalance:** The target distribution is reported in the notebook before preprocessing and maintained through a stratified 80:20 split.

## c. Repository link

[https://github.com/2026ct05018-pankaj/2026ct05018-ml-assignement2](https://github.com/2026ct05018-pankaj/2026ct05018-ml-assignement2)

## d. Models used

| ML Model Name | Accuracy | AUC | Precision | Recall | F1 | MCC |
|---|---:|---:|---:|---:|---:|---:|
| Logistic Regression | Run notebook | Run notebook | Run notebook | Run notebook | Run notebook | Run notebook |
| Decision Tree | Run notebook | Run notebook | Run notebook | Run notebook | Run notebook | Run notebook |
| kNN | Run notebook | Run notebook | Run notebook | Run notebook | Run notebook | Run notebook |
| Naive Bayes (Gaussian) | Run notebook | Run notebook | Run notebook | Run notebook | Run notebook | Run notebook |
| Random Forest (Ensemble) | Run notebook | Run notebook | Run notebook | Run notebook | Run notebook | Run notebook |

Open `model/2026CT05018_classification.ipynb` and run all cells to generate the actual metric values. The notebook also generates grouped-bar and heatmap visualizations.

### Model observations

| ML Model Name | Observation about model performance |
|---|---|
| Logistic Regression | Complete using the metrics produced by your notebook run. |
| Decision Tree | Complete using the metrics produced by your notebook run. |
| kNN | Complete using the metrics produced by your notebook run. |
| Naive Bayes (Gaussian) | Complete using the metrics produced by your notebook run. |
| Random Forest (Ensemble) | Complete using the metrics produced by your notebook run. |
| Overall winner for this dataset | Select based on the observed held-out metrics and explain which metric is most important for this imbalanced task. |

## Preprocessing

1. Download `bank-full.csv` directly from the UCI archive.
2. Convert categorical `unknown` values to missing values.
3. Remove duplicate records.
4. Separate features from the `y` target and encode `no=0`, `yes=1`.
5. Use a fixed random seed: `2026`.
6. Use a stratified 80:20 train-test split.
7. Fit preprocessing only on training data:
   - Numeric features: median imputation and standard scaling
   - Categorical features: most-frequent imputation and one-hot encoding

## Execution instructions

1. Clone or download the repository.
2. From the project root, install dependencies:

```bash
python3 -m pip install -r requirements.txt
```

3. Start Jupyter Notebook:

```bash
python3 -m jupyter notebook
```

4. Open `model/2026CT05018_classification.ipynb`.
5. Choose **Kernel → Restart & Run All**.
6. Use the output to complete the README metrics and observations if required.

An internet connection is required because the notebook downloads the UCI dataset automatically.

## Generated repository files

Running the notebook creates:

- `test_data.csv` — held-out test rows and target labels
- `model/saved_models/*.joblib` — fitted model pipelines

Both directories/files are created automatically when the relevant notebook cells run successfully.

## Repository structure

```text
.
├── README.md
├── requirements.txt
├── test_data.csv
└── model/
    ├── 2026CT05018_classification.ipynb
    └── saved_models/
```
