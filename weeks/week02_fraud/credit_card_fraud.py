# Starting with pandas: pandas is an open-source Python library used for data manipulation, data cleaning and analysis.
# How is this different from NumPy? In general, NumPy is useful for large-scale mathematical computations involving arrays.
# The difference is that pandas is built on top of NumPy and adds labeled rows and columns (tables).

# pandas basics -> 1. Viewing data 2. Selection
# .head() top 5 rows by default, .tail() bottom 5 by default, .index the row labels, .columns the column names,
# .describe() quick stats, .sort_values() to order rows, .to_numpy() to extract a NumPy array
# .loc[row_label, column_label] selects by name/label (stop is inclusive)
# .iloc[row_pos, col_pos] selects by 0-based integer position (stop is exclusive)
# Boolean indexing filters rows with conditions, like df[df["col"] > 10] or df[df["col"].isin([...])]

from pathlib import Path

import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

# Path relative to this file, so it works on any machine (data/ is gitignored)
DATA_PATH = Path(__file__).parent / "data" / "creditcard.csv"

credit_card_data = pd.read_csv(DATA_PATH)
# print(credit_card_data.head())
print(credit_card_data.shape)

# Check class distribution: Class is 1 for fraud and 0 for legitimate, and value_counts() counts each
# print(credit_card_data["Class"].value_counts())
# In percentage format
# print(credit_card_data["Class"].value_counts(normalize=True) * 100)

# Only the column which is with 0 and 1 provides info that which is fraud and which is not fraud
X = credit_card_data.drop(columns=["Class"])
y = credit_card_data["Class"]

# Splitting of data for training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=24
)

# after splitting we need to train the model with the data right - below is how we do it
model = LogisticRegression(max_iter=1000)
# /Users/vvssgowtham/Documents/Gowtham/inference-engine/.venv/lib/python3.14/site-packages/sklearn/linear_model/_logistic.py:599: ConvergenceWarning: lbfgs failed to converge after 1000 iteration(s) (status=1):
# STOP: TOTAL NO. OF ITERATIONS REACHED LIMIT this is what convergenceWarning means (even before trying to match the y_train tuning is completed )
model.fit(X_train, y_train)

# we should test the model right
pred = model.predict(X_test)
print(pred)

# accuracy
print("Accuracy: ", accuracy_score(y_test, pred))
print("always-say-0 accuracy:", accuracy_score(y_test, [0] * len(y_test)))

# Entire flow
# 1. Use pandas for reading data via csv
# 2. In general we count fraud and not fraud ones(but that is not legitmate), however make sure data is segregated via X and Y with class label
# 3. we do train test split via scikit learn package and model selection class
# 4. We start actual training via logistic regression model with max iterations as per our requirement
#       a. logistic regression is classifier which classifies whether an action is yes or no, how it works is each column is assigned with weights and each value is multiplied with weight given and final summation will be evaluated with sigmoid function which gives probability
#       b. .fit() continous until it tries to match training rows to y_train as close as possible
#       c. max_iter means weights can be adjusted 1000 times
# 5. we need to test the model right, for that we use predict method with X_test
# 6. accuracy calculations with y_test and predicted results
# Weights: they're not set by priority. They start near 0, and the model learns them. Each round, it compares its probabilities with y_train only, never the test data, and adjusts the weights to get closer.