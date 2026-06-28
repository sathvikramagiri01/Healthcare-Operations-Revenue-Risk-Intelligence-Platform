import pandas as pd

# Load modeling dataset
df = pd.read_csv("model_table.csv")

print("Monitoring started...\n")

# -------------------------
# 1. Missing value checks
# -------------------------
missing = df.isna().mean()*100
print("Missing % by column:\n", missing, "\n")

# -------------------------
# 2. Numeric range checks
# -------------------------
numeric_cols = df.select_dtypes(include="number").columns

range_summary = df[numeric_cols].describe().T[
    ["min","max","mean"]
]

print("Numeric range summary:\n", range_summary, "\n")

# -------------------------
# 3. Unseen category check example
# -------------------------
categorical_cols = df.select_dtypes(include="object").columns

for col in categorical_cols:
    unique_vals = df[col].nunique()
    print(f"{col} unique categories:", unique_vals)

print("\nMonitoring completed.")