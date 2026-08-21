import pandas as pd

# step 1
# Ścieżka do pliku
file_path = "data/raw/cyberattack_dataset.csv"

# Wczytanie danych
df = pd.read_csv(file_path)

# Podgląd
print("=== PIERWSZE 5 WIERSZY ===")
print(df.head())

print("\n=== KOLUMNY ===")
print(df.columns)

print("\n=== INFO ===")
print(df.info())

import pandas as pd

# step 2
# Wczytanie danych
file_path = "data/raw/cyberattack_dataset.csv"
df = pd.read_csv(file_path)

# Usunięcie pustej / śmieciowej kolumny
df = df.drop(columns=["Unnamed: 15"], errors="ignore")

# Usunięcie zbędnych spacji w nazwach kolumn
df.columns = df.columns.str.strip()

# Podstawowy podgląd
print("=== KOLUMNY PO CZYSZCZENIU ===")
print(df.columns)

print("\n=== BRAKI DANYCH ===")
print(df.isnull().sum())

print("\n=== WYMIAR DANYCH ===")
print(df.shape)

# step 3
print("\n=== TOP 10 CATEGORY ===")
print(df["Category"].value_counts().head(10))

print("\n=== TOP 10 ATTACK TYPE ===")
print(df["Attack Type"].value_counts().head(10))

print("\n=== TOP 10 TARGET TYPE ===")
print(df["Target Type"].value_counts().head(10))

print("\n=== TOP 10 IMPACT ===")
print(df["Impact"].value_counts().head(10))

# step 4
# NORMALIZACJA TEKSTU
text_columns = [
    "Category",
    "Attack Type",
    "Target Type",
    "Impact"
]

for col in text_columns:
    df[col] = df[col].str.lower().str.strip()

# step 5
print("\n=== TOP 10 IMPACT (PO CZYSZCZENIU) ===")
print(df["Impact"].value_counts().head(10))

# step 6 
print("\n=== TOP ATTACKS BY TARGET ===")
attack_target = df.groupby(["Target Type", "Attack Type"]).size().sort_values(ascending=False).head(10)
print(attack_target)

# step 7
def simplify_impact(x):
    if pd.isna(x):
        return "unknown"

    x = str(x).lower().strip()

    if "credential" in x:
        return "credential theft"
    elif "code execution" in x:
        return "code execution"
    elif "access" in x:
        return "unauthorized access"
    elif "compromise" in x:
        return "account/system compromise"
    else:
        return x
# step 8
df["Impact Clean"] = df["Impact"].apply(simplify_impact)

print("\n=== TOP IMPACT CLEAN ===")
print(df["Impact Clean"].value_counts().head(10))

# STEP 9
df.to_csv("data/processed/cyber_cleaned.csv", index=False)