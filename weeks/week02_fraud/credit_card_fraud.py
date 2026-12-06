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

# Path relative to this file, so it works on any machine (data/ is gitignored)
DATA_PATH = Path(__file__).parent / "data" / "creditcard.csv"

credit_card_data = pd.read_csv(DATA_PATH)
print(credit_card_data.head())
print(credit_card_data.shape)

# Check class distribution: Class is 1 for fraud and 0 for legitimate, and value_counts() counts each
print(credit_card_data["Class"].value_counts())
# In percentage format
print(credit_card_data["Class"].value_counts(normalize=True) * 100)
