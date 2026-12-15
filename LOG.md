## Day 1 · Tue 1 Dec
- did: repo + uv (Rust package manager, like npm) + ruff (linter/formatter, like ESLint + Prettier) + pytest; first test passes
- broke: pytest had to go inside a virtual env, not a global install. venv = per-project box for Python + packages (like node_modules)
- next: type hints + dataclasses vs Java records

## Day 2 · Wed 2 Dec
- did: type hints (checked by mypy before running, ignored at runtime) + dataclasses; frozen=True ≈ Java record; field(default_factory=list) stops shared lists
- broke: first time writing Python tests, took most of the hour. 11 pass, 100% coverage on schemas.py
- next: asyncio vs Node's event loop

## Day 3 · Thu 3 Dec
- did: asyncio. gather ran 3 cooks in 1.0 s vs 3.0 s one at a time (like Promise.all). Coroutines don't run until awaited or scheduled; JS promises start right away
- broke: thought asyncio.sleep used another thread. It doesn't: one thread, await gives control back to the loop. time.sleep blocks it
- next: NumPy vectorization vs Python loops

## Day 4 · Fri 4 Dec
- did: NumPy vs Python loop on 1M ints: 22–37× faster (varies run to run). List ≈ 36 MB (pointers + 28-byte int objects) vs array 8 MB (contiguous int64)
- broke: thought vectorization = "all at once". It's still a loop, just in C over contiguous memory
- next: Sat recall quiz + Week 1 note

## Day 5 · Sat 5 Dec
- did: Week 1 quiz 3/4. NumPy 65× faster (middle of 3 runs: 38.5 ms vs 0.6 ms). Week 1 note written
- broke: still mixed up mypy: it checks before running, not at runtime. Nothing checks hints at runtime
- next: Week 2

## Day 6 · Mon 7 Dec
- did: pandas basics. pandas is for data cleaning and analysis, NumPy for large array computations; pandas is built on top of NumPy. Series = 1D, DataFrame = 2D. Loaded the Kaggle fraud data: 284,315 legitimate (0) vs 492 fraud (1), 99.83% vs 0.17%, using value_counts() and normalize=True
- broke: thought describe() shows metadata. It shows summary stats; info() shows metadata. to_numpy() gives a real NumPy array, only object dtype when columns mix types
- next: logistic regression baseline (accuracy trap)

## Day 7 · Tue 8 Dec
- did: logistic regression baseline. It's a classification model (yes/no), not regression. Split 80/20 with stratify so both sets keep 0.17% fraud. Accuracy 99.92% vs 99.83% for always saying "not fraud"
- broke: thought hitting max_iter was divergence. It's "did not converge": the model stopped before finishing tuning. Weights are learned from y_train only, never test data
- next: XGBoost

## Day 8 · Wed 9 Dec
- did: XGBoost (1000 trees, depth 4, learning rate 0.1, scale_pos_weight 578). Accuracy 99.95% vs logistic regression 99.92% vs always-"not fraud" 99.83%, same test set
- broke: XGBoost wouldn't load on Mac until brew install libomp. Then called predict() before fit(): the model must study before the exam
- next: confusion matrix, precision, recall: how many frauds each model actually caught

## Day 9 · Thu 10 Dec
- did: confusion matrix, precision, recall, PR-AUC on both models. XGBoost caught 78/98 frauds (8 false alarms), logistic regression 62/98 (11 false alarms). PR-AUC 0.83 vs 0.70. Accuracy hid this: 99.95% vs 99.92%
- broke: spent a lot of time on XGBoost's inside math (how leaf scores are calculated). My end goal is MLOps & inference, so I need what the parameters do and how to measure the model, not the math
- next: change the threshold from 0.5 to 0.3 and see how many more frauds XGBoost catches

## Day 10 · Fri 11 Dec
- did: compared both models on one precision-recall graph (PrecisionRecallDisplay.from_predictions). Added StandardScaler to logistic regression: PR-AUC 0.70 → 0.73 and the ConvergenceWarning is gone. XGBoost PR-AUC 0.83, higher precision than logistic regression at most recall levels
- broke: thought StandardScaler squeezes values to 0–1. It shifts each column to mean 0, std 1 (MinMaxScaler is the 0–1 one)
- next: Saturday recall quiz (no notes) + deliverable note

## Day 12 · Mon 14 Dec
- did: PyTorch tensors and autograd. Tensors are similar to NumPy arrays, but they can track gradients and run on GPUs. Every tensor has a dtype, shape and device. Loaded the fraud data as tensors. Autograd in 4 steps: requires_grad=True → calculate the loss → loss.backward() → w.grad. torch.no_grad() stops tracking
- broke: called it "backtracking"; the real name is backpropagation. Also thought .grad is the final answer: it's the direction to move w so the loss goes down (w.grad = -18 means make w bigger)
- next: 3-layer MLP on the fraud data

## Day 13 · Tue 15 Dec
- did: first neural network in PyTorch: nn.Sequential with 30 → 64 → 32 → 1 (Linear + ReLU). Forward pass on 1 and 8 transactions; sigmoid turns scores into fraud probabilities (~0.5 before training). Weighted loss with BCEWithLogitsLoss(pos_weight = normal ÷ fraud), then loss.backward()
- broke: used fit_transform on test data, which leaks test info: fit the scaler on train only, then transform test. The loss failed on shape [N, 1] vs [N]: fixed with .squeeze(1)
- next: training loop by hand with a train/val split
