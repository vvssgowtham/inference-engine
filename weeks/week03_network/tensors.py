from pathlib import Path

import pandas as pd
import torch

DATA_PATH = Path(__file__).parent.parent / "week02_fraud" / "data" / "creditcard.csv"
data_frame = pd.read_csv(DATA_PATH)

# 1. Introduction to PyTorch: tensors are like NumPy arrays, with a few additional features:
# automatic differentiation (autograd) and the capability to run on GPUs (e.g. NVIDIA CUDA)

X = torch.tensor(data_frame.drop(columns="Class").values, dtype=torch.float32)
y = torch.tensor(data_frame["Class"].values, dtype=torch.float32)
print(X.shape, X.dtype, X.device)
print(y.shape, y.dtype, y.device)

# 2. Autograd works out how much each value changed the loss (backpropagation)

# requires_grad=True: PyTorch tracks every operation involving w
w = torch.tensor(2.0, requires_grad=True)
# PyTorch creates a calculation history
loss = (w * 3 - 9) ** 2
# backpropagation: go back through the history to find how w affects the loss
loss.backward()
# PyTorch travels backwards through that calculation history.
# - It checks how each operation affects the loss.
# - It calculates the gradient for w.
# - It stores the result in w.grad.
# -18: the direction to move w so the loss goes down (negative = make w bigger)
print(w.grad)

# stops tracking (used when predicting, no training needed)
with torch.no_grad():
    print((w * 3).requires_grad)  # False

# difference between numpy and pytorch
# Feature                  NumPy                      PyTorch
# Data structure           Array                      Tensor
# Mathematical operations  Yes                        Yes
# Automatic gradients      No                         Yes
# GPU support              Not built in               Yes
# Deep learning            Not its main purpose       Main use case
# Neural network training  Not built in               Yes
