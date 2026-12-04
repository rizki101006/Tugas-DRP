import pandas as pd

df = pd.read_csv("Data Mentah/DaftarSaham.csv", sep=",")
print(df.shape)
print(df.head())