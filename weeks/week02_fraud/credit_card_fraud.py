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
from sklearn.metrics import (
    accuracy_score,
    average_precision_score,
    confusion_matrix,
    precision_score,
    recall_score,
)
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

# after splitting we need to train the model with the data, right? Below is how we do it
model = LogisticRegression(max_iter=1000)
# ConvergenceWarning ("STOP: TOTAL NO. OF ITERATIONS REACHED LIMIT") means the model hit max_iter
# before it finished tuning the weights to match y_train (it did not converge). Scaling the data fixes it
model.fit(X_train, y_train)

# we should test the model, right?
pred = model.predict(X_test)
print(pred)

# accuracy
print("Accuracy: ", accuracy_score(y_test, pred))
print("always-say-0 accuracy:", accuracy_score(y_test, [0] * len(y_test)))

# Entire flow
# 1. Use pandas for reading data via csv
# 2. In general we count fraud and not fraud ones (counting alone doesn't train a model), then segregate the data into X and y using the Class label
# 3. we do train test split via the scikit-learn package and its model_selection module
# 4. We start actual training via logistic regression model with max iterations as per our requirement
#       a. logistic regression is a classifier which classifies whether an action is yes or no, how it works is each column is assigned with weights and each value is multiplied with weight given and final summation will be evaluated with sigmoid function which gives probability
#       b. .fit() continues until it tries to match training rows to y_train as close as possible
#       c. max_iter means weights can be adjusted up to 1000 times
# 5. we need to test the model, right? For that we use predict method with X_test
# 6. accuracy calculations with y_test and predicted results
# Weights: they're not set by priority. They start near 0, and the model learns them. Each round, it compares its probabilities with y_train only, never the test data, and adjusts the weights to get closer.

# Confusion matrix: a table comparing the model's predictions with the actual answers,
# as true negative, false positive, false negative and true positive.
# .ravel() flattens it into 4 numbers in this order: TN, FP, FN, TP (negative = normal, positive = fraud)
print("Confusion matrix: ", confusion_matrix(y_test, pred).ravel())
# Precision: out of the frauds the model predicted, how many are actually fraud.
# Recall: out of all the actual frauds, how many the model caught.
print("Precision: ", precision_score(y_test, pred))
print("Recall: ", recall_score(y_test, pred))

# Precision-recall curve: in XGBoost and logistic regression, the default threshold is 0.5.
# A probability above 0.5 means fraud, below means normal. We can adjust the threshold, which changes precision and recall.
# The graph of the two across all thresholds is the precision-recall curve.
# Average precision: the 0s and 1s alone can't be fully trusted. Both these models first predict a probability (predict_proba),
# and average precision turns those probabilities into one score (0 to 1) across all thresholds.
print(
    "Average precision: ",
    average_precision_score(y_test, model.predict_proba(X_test)[:, 1]),
)
