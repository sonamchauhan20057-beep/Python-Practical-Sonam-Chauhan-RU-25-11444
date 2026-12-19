# Name: Sonam Chauhan
# Roll Number: RU-25-11444
# Unit: 4
# Question: 4.3
# Program: NumPy Numerical Weather/Sales Matrix Analyzer

import numpy as np

np.random.seed(42)

# 120 values represent 30 days for 4 stores/cities.
data_1d = np.random.randint(50, 151, size=120).astype(float)
matrix = data_1d.reshape(30, 4)
weekly_view = matrix.reshape(3, 10, 4)

# Demonstrate invalid/missing values and replace them with column medians.
matrix[2, 1] = np.nan
matrix[15, 3] = np.nan
column_medians = np.nanmedian(matrix, axis=0)
invalid_rows, invalid_cols = np.where(np.isnan(matrix))
for row, col in zip(invalid_rows, invalid_cols):
    matrix[row, col] = column_medians[col]

print("===== NUMPY MATRIX ANALYSIS =====")
print("Matrix shape:", matrix.shape)
print("Weekly view shape:", weekly_view.shape)
print("\nFirst 5 days:\n", matrix[:5])

print("\nRow-wise totals (first 5 days):", np.sum(matrix, axis=1)[:5])
print("Column-wise totals:", np.sum(matrix, axis=0))
print("Column-wise means:", np.mean(matrix, axis=0))
print("Column-wise standard deviations:", np.std(matrix, axis=0))
print("Highest-value store index for each day (first 5):", np.argmax(matrix, axis=1)[:5])

# Extract the second 10-day block and Store 1 values.
print("\nSecond 10-day block shape:", weekly_view[1].shape)
print("Store 1 values for first 5 days:", matrix[:5, 0])

# Boolean indexing: values above the 90th percentile.
threshold = np.percentile(matrix, 90)
outliers = matrix[matrix > threshold]
print("\n90th percentile threshold:", round(threshold, 2))
print("Values above 90th percentile:", outliers)

# Broadcasting: calculate each store's percentage share per day.
daily_totals = matrix.sum(axis=1, keepdims=True)
percentage_share = np.divide(matrix, daily_totals,
                              out=np.zeros_like(matrix),
                              where=daily_totals != 0) * 100
print("\nPercentage share for first 3 days:\n", np.round(percentage_share[:3], 2))

np.savetxt("sales_matrix.csv", matrix, delimiter=",", fmt="%.2f",
           header="Store_1,Store_2,Store_3,Store_4", comments="")
print("\nSaved matrix to sales_matrix.csv")
