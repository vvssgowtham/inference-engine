from pathlib import Path

import pandas as pd
import torch
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from torch import nn

DATA_PATH = Path(__file__).parent.parent / "week02_fraud" / "data" / "creditcard.csv"
data_frame = pd.read_csv(DATA_PATH)

X = data_frame.drop(columns="Class").values
y = data_frame["Class"].values

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=24
)

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)  # fit on train only, never test

# Convert into tensors
X_train = torch.tensor(X_train, dtype=torch.float32)
y_train = torch.tensor(y_train, dtype=torch.float32)

model = nn.Sequential(
    nn.Linear(30, 64), nn.ReLU(), nn.Linear(64, 32), nn.ReLU(), nn.Linear(32, 1)
)
print("\nModel:")
print(model)

# forward propagation with 1 transaction
with torch.no_grad():
    output = model(X_train[:1])
print("\nOne transaction output:", output.item())

# forward propagation with 8 transactions
with torch.no_grad():
    scores = model(X_train[:8])
    probabilities = torch.sigmoid(scores)
print("\nFraud probabilities:")
print(probabilities)

# calculate loss
pos_weight = (y_train == 0).sum() / (y_train == 1).sum()
loss_fn = nn.BCEWithLogitsLoss(pos_weight=pos_weight)
# Scikit-learn Logistic Regression / XGBoost: [200000]
# PyTorch Neural Network: [200000, 1]
# PyTorch keeps the single output neuron as an extra dimension, so squeeze(1) converts [200000, 1] to [200000].
loss = loss_fn(model(X_train).squeeze(1), y_train)  # [N, 1] -> [N] to match y_train
print("\nPositive weight:", pos_weight.item())
print("Loss:", loss.item())

# Backpropagation
loss.backward()
