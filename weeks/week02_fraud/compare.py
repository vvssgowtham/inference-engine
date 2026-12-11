from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from data_util import load_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    PrecisionRecallDisplay,
    average_precision_score,
    precision_score,
    recall_score,
)
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from xgboost.sklearn import XGBClassifier

X_train, X_test, y_train, y_test = load_split()
scale_pos_weight = np.sum(y_train == 0) / np.sum(y_train == 1)
# StandardScaler shifts each column so its mean is 0 and its standard deviation is 1 (MinMaxScaler is the 0-1 one)
models = {
    "Log Regression Scaled": make_pipeline(
        StandardScaler(), LogisticRegression(max_iter=1000)
    ),
    "XGBoost": XGBClassifier(
        n_estimators=1000,
        max_depth=4,
        learning_rate=0.1,
        scale_pos_weight=scale_pos_weight,
    ),
}

figure, axis = plt.subplots(figsize=(6, 5))
for name, model in models.items():
    model.fit(X_train, y_train)
    predict_proba = model.predict_proba(X_test)[:, 1]

    predict = (predict_proba >= 0.5).astype(int)

    # PR-AUC: Overall model performance across different thresholds.
    # Average precision doesn't change the threshold "from time to time". It tries every threshold once,
    # then averages the precision values, giving more weight where recall went up.
    # Precision: Model fraud ani cheppina vatilo how many are actually fraud?
    # Recall: Actual fraud transactions lo how many did model catch?
    print(
        name,
        ":",
        average_precision_score(y_test, predict_proba),
        precision_score(y_test, predict),
        recall_score(y_test, predict),
    )

    PrecisionRecallDisplay.from_predictions(y_test, predict_proba, name=name, ax=axis)

out = Path("reports")
out.mkdir(exist_ok=True)

axis.set_title("Fraud: PR Curves")
figure.savefig(out / "pr_curves.png")
