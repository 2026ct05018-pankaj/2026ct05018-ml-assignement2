# Machine Learning Classification — BITS ID 2026CT05018

This repository contains my notebook-based implementation for the Work Integrated Learning Programmes Division M.Tech (AIML/DSE) Machine Learning assignment. The project compares five classification models on the UCI Bank Marketing dataset.

> **Academic-integrity note:** This is a runnable project scaffold, not a finished submission. Run the notebook yourself in BITS Virtual Lab, review its generated scores and plots, and write your own interpretation. Do not claim a screenshot or results you did not produce.

## a. Problem statement

Predict whether a client subscribes to a term deposit (`y`: `yes`/`no`) from bank-marketing campaign and client information. This is a binary classification task. The goal is to compare Logistic Regression, Decision Tree, k-Nearest Neighbors, Gaussian Naive Bayes, and Random Forest using the same stratified 80:20 holdout split and preprocessing fitted only on the training data.

## b. Dataset description

- **Dataset:** Bank Marketing (`bank-full.csv`), UCI Machine Learning Repository, dataset 222.
- **Source:** [UCI Bank Marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing)
- **Why selected:** It is a public, real-world binary-classification dataset with 45,211 instances and 16 input features, including numeric and categorical variables. It also contains `unknown` category values and a substantial class imbalance, making it suitable for demonstrating preprocessing and multiple classifiers.
- **Target:** `y` (`yes` or `no`), whether the client subscribed to a term deposit.
- **Feature types:** Numeric campaign/client measures and categorical client, contact, and campaign attributes. See the notebook for the exact inferred types and counts.
- **Missingness:** The source represents some unavailable categorical values as `unknown` rather than blank/null. The notebook reports both conventional missing values and `unknown` counts; it maps `unknown` to missing so the training-fold categorical imputer can handle them.
- **Class distribution:** The notebook prints raw counts and percentages before splitting and uses stratification to preserve proportions. Imbalance should be considered when interpreting accuracy alongside recall, F1, AUC, and MCC.
- **Duplicates:** The notebook reports and removes duplicate records before splitting.

## c. GitHub Repository Link

[https://github.com/2026ct05018-pankaj/2026ct05018-ml-assignement2](https://github.com/2026ct05018-pankaj/2026ct05018-ml-assignement2)

## d. Models used and evaluation

Run `model/2026CT05018_classification.ipynb` from the repository root. It downloads the public UCI archive, performs the reproducible analysis, prints the metrics table and creates visualizations. **Results are intentionally calculated by the notebook at run time rather than filled with unverified values.** Copy your own run's actual results into the PDF/README if required.

| ML Model Name | Accuracy | AUC | Precision | Recall | F1 | MCC |
|---|---:|---:|---:|---:|---:|---:|
| Logistic Regression | Run notebook | Run notebook | Run notebook | Run notebook | Run notebook | Run notebook |
| Decision Tree | Run notebook | Run notebook | Run notebook | Run notebook | Run notebook | Run notebook |
| kNN | Run notebook | Run notebook | Run notebook | Run notebook | Run notebook | Run notebook |
| Naive Bayes (Gaussian) | Run notebook | Run notebook | Run notebook | Run notebook | Run notebook | Run notebook |
| Random Forest (Ensemble) | Run notebook | Run notebook | Run notebook | Run notebook | Run notebook | Run notebook |

**Metrics:** Positive class is `yes`. The notebook reports accuracy, ROC AUC, precision, recall, F1, and Matthews correlation coefficient. AUC is computed from each model's positive-class probability (or decision score when needed). The grouped bar chart and heatmap visualize all six metrics for all five models.

### Model observations and overall winner

Do not infer a winner from accuracy alone: the dataset is imbalanced. After running the notebook, use the generated table and plots to complete the observations below in your own words. Consider the positive-class recall/precision trade-off, AUC, and MCC, and explain which metric(s) matter most for this task.

| ML Model Name | Observation about model performance (complete after your run) |
|---|---|
| Logistic Regression | Add your observation based on the generated metrics and plots. |
| Decision Tree | Add your observation based on the generated metrics and plots. |
| kNN | Add your observation based on the generated metrics and plots. |
| Naive Bayes (Gaussian) | Add your observation based on the generated metrics and plots. |
| Random Forest (Ensemble) | Add your observation based on the generated metrics and plots. |
| Overall winner for this dataset | State your choice and justify it using the metrics relevant to your use case. |

## Preprocessing and experiment design

1. Download and load the UCI `bank-full.csv` semicolon-delimited file.
2. Convert source `unknown` category entries to missing values; report missing values and remove duplicate rows.
3. Split features and target; use an 80:20 stratified split with fixed seed `2026`.
4. Fit median numeric imputation, standard scaling, most-frequent categorical imputation, and one-hot encoding inside a `ColumnTransformer` in each model pipeline. These transformations are fitted only on training data.
5. Train all five models using the same split and calculate the required metrics.
6. Export the exact held-out raw rows to `test_data.csv` when the notebook is run. This file is generated rather than committed because it must match the notebook's processed dataset and split.
7. Save fitted pipelines as `model/saved_models/<model-name>.joblib` when run. These artifacts are generated and are not committed.

## Execution instructions

1. Open this repository in BITS Virtual Lab or another Python/Jupyter environment with internet access.
2. Install dependencies: `pip install -r requirements.txt`.
3. Open and run all cells in `model/2026CT05018_classification.ipynb` in order. The notebook downloads the dataset from UCI.
4. Inspect the printed class distribution, preprocessing checks, metrics, and figures. The notebook writes `test_data.csv` and saved model pipelines to `model/saved_models/`.
5. Capture your own screenshot of the completed execution in **BITS Virtual Lab** for the assignment PDF. This repository does not include a fabricated screenshot.
6. Add your own observations and the measured metrics to the README/PDF before submission. Include this README content in your PDF as instructed.

## Repository contents

```text
.
├── README.md
├── requirements.txt
└── model/
    └── 2026CT05018_classification.ipynb
```

`test_data.csv` and `model/saved_models/` are created by running the notebook. Include the generated test CSV in your final repository/submission after execution.
