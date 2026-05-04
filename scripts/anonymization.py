import pandas as pd
import hashlib
import numpy as np
from pathlib import Path

# Load dataset
input_path = Path("../data/raw/purchase.csv")
df = pd.read_csv(input_path)

#  Hash function (pseudonymisation)
def hash_value(value):
    salt = "RGPD_SALT_2026"
    return hashlib.sha256((str(value) + salt).encode()).hexdigest()

# 1. Suppression des PII directes
df = df.drop(columns=["first_name", "last_name"])

# 2. Pseudonymisation customer_id
df["customer_id"] = df["customer_id"].apply(hash_value)

# 3. Transformation âge → catégories
df["age"] = pd.cut(
    df["age"],
    bins=[0, 18, 25, 35, 50, 65, 100],
    labels=["<18", "18-25", "26-35", "36-50", "51-65", "65+"]
)

# 4. Bruit sur income (protection statistique)
df["income"] = df["income"] + np.random.laplace(0, 500, len(df))

# 5. Lissage credit_score (option simple)
df["credit_score"] = df["credit_score"].apply(lambda x: round(x / 10) * 10)

# 6. Sauvegarde
output_path = Path("../data/curated/dataset_anonymized.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(output_path, index=False)

print("Dataset anonymisé RGPD prêt")