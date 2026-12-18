import pandas as pd

df = pd.read_csv("../../Data/Raw_Datasets/olist_sellers_dataset.csv")

#---

print(df.isna().sum()) # nenhum valor nulo

print(df.duplicated().sum())

print(df["seller_state"].value_counts())

print(df["seller_city"].value_counts())

#-

print(df.columns)


# sem dados ou motivos para criar ou transformar colunas.

df.to_csv("dados_limpos_sellers_dataset.csv",index=False)


print("ETL sellers concluido!")

