from pathlib import Path

import pandas as pd
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from xgboost import XGBClassifier

# Path relative to this file, so it works on any machine (data/ is gitignored)
DATA_PATH = Path(__file__).parent / "data" / "creditcard.csv"

credit_card_data = pd.read_csv(DATA_PATH)
# print(credit_card_data.head())
print(credit_card_data.shape)

X = credit_card_data.drop(columns=["Class"])
y = credit_card_data["Class"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=24
)

# XGBoost basics -> 1. n_estimators 2. max_depth 3. learning_rate 4. scale_pos_weight
# n_estimators: total number of decision trees to build sequentially (like 1000 rounds of improvement)
# max_depth: how deep each tree can ask if/else questions (4 to 6 prevents overfitting/memorizing)
# learning_rate: how big each new tree's correction step is (0.1 is a common, careful choice; XGBoost's default is 0.3)
# scale_pos_weight: multiplier to give extra penalty when missing rare fraud cases (negatives / positives ≈ 578)
xgb_model = XGBClassifier(
    n_estimators=1000, max_depth=4, learning_rate=0.1, scale_pos_weight=578
)
xgb_model.fit(X_train, y_train)


predict = xgb_model.predict(X_test)
print(predict)

print("accuracy: ", accuracy_score(y_test, predict))
print("always-say-0 accuracy:", accuracy_score(y_test, [0] * len(y_test)))
