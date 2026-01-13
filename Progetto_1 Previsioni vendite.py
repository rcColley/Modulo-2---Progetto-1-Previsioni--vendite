import pandas as pd
import numpy as np

df = pd.read_csv("vendite_storiche.csv")

df.head()
df.info()
df.describe()

df["Vendite"] = df["Vendite"].fillna(0)
df["Prezzo"] = df["Prezzo"].fillna(df["Prezzo"].mean())

print("Duplicati:", df.duplicated().sum())
df = df.drop_duplicates()

df["Data"] = pd.to_datetime(df["Data"], errors="coerce")

df["Vendite"] = pd.to_numeric(df["Vendite"], errors="coerce")

df = df.dropna(subset=["Data"])



vendite_per_prodotto = (
    df.groupby("Prodotto")["Vendite"]
    .sum()
    .sort_values(ascending=False)
)

print("Vendite totali per prodotto:", vendite_per_prodotto)

prodotto_piu_venduto = vendite_per_prodotto.idxmax()
prodotto_meno_venduto = vendite_per_prodotto.idxmin()

print("Prodotto più venduto:", prodotto_piu_venduto)
print("Prodotto meno venduto:", prodotto_meno_venduto)

vendite_medie_giornaliere = (
    df.groupby("Data")["Vendite"]
    .sum()
    .mean()
)

print("Vendite medie giornaliere:", vendite_medie_giornaliere)