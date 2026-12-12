# Week 2 · Recall quiz

Sat 12 Dec 2026 · answered from memory, no notes · **score: 8/10**

## Part 1: metrics

## 1. Why does 99.83% accuracy mean nothing on this data?

Because it doesn't show how many frauds are caught and how many are missed, which is what precision and recall do: precision is how many of the frauds the model caught match actual frauds, and recall is, out of the total actual frauds, how many are caught.

> **Correction:** add the main reason: the data is 99.83% normal, so a model that always says "not fraud" gets 99.83% accuracy while catching 0 frauds.

## 2. What are the 4 numbers from `confusion_matrix(...).ravel()`, in order?

True negative, false positive, false negative, true positive: the confusion matrix spread across one array.

## 3. Precision in one sentence. Recall in one sentence.

Precision is the frauds the model caught which are actually frauds. Recall is, from the total actual fraud transactions, how many the model caught.

> **Correction:** precision is a fraction, not a total: out of the transactions the model **flagged** as fraud, how many are actually fraud.

## 4. What's the default threshold? If you raise it to 0.8, what happens to precision and to recall?

The default threshold is 0.5. If it is raised to 0.8, precision increases but recall decreases, because the number of frauds caught is reduced.

> **Correction:** precision **usually** increases. The Day 10 PR curve shows it doesn't always.

## 5. What does average precision measure, and what score would random guessing get on this data?

It is the average of all the precision scores obtained while adjusting the threshold. The second question I couldn't get.

> **Correction:** ❌ it tries every threshold once and averages the precision scores, giving more weight where recall went up. Random guessing scores about **0.0017**, the share of fraud in the data (0.17%).

## Part 2: models and code

## 6. What does `predict_proba(X_test)[:, 1]` give you?

It gives an array of fraud probabilities.

> **Correction:** one fraud probability for every row in `X_test` (all 56,962), not only the frauds caught.

## 7. What does `scale_pos_weight` do, and how do you calculate it?

It helps balance the fraudulent transactions with the non-fraudulent transactions in the training data. The formula is number of 0s / number of 1s in the training data.

> **Correction:** it balances the **weights**, not the data: each missed fraud counts about 578× more while training. The data itself doesn't change.

## 8. What does `StandardScaler` do, and which warning did it remove?

It adjusts the weights/score of each value in the training so that the mean becomes 0 and the standard deviation becomes 1. It removed the convergence warning.

> **Correction:** ❌ it changes the **input column values**, not the model's weights or scores: each column gets mean 0 and standard deviation 1.

## 9. Why `stratify=y` in `train_test_split`?

It makes sure the percentage of fraud and non-fraud in the training data is the same in the test data too.

## 10. XGBoost vs logistic regression: which won, and by how much on PR-AUC?

XGBoost won with a PR-AUC of 0.83, where scaled logistic regression is 0.73.

> **Correction:** that's **0.10 higher**, not "10% more" (10% of 0.73 would be 0.073).
