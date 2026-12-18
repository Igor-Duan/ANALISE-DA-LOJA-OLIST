import pandas as pd

df = pd.read_csv("../../Data/Raw_Datasets/olist_order_payments_dataset.csv")

print(df.isna().sum())  # nenhum valor nulo

print(df.duplicated().sum()) # e obviamente nenhum nulo

# ---


print(df.columns)


print(df['payment_value'])

(print(df['payment_sequential'].sort_values(ascending=False)))


print(df['payment_installments'])

print(df["payment_type"].value_counts())





print(df["payment_installments"].describe())

# ---


df["payment_per_installmntes"] = df["payment_value"] / df["payment_installments"].replace(0, float("NaN"))

#print(df["payment_per_installmentes"].sort_values())


print(((df["payment_value"] > 0) & (df["payment_installments"] == 0)).sum())

#VALORES MAIORES Q 0 E PARCELA IGUAL A 0 E = 2

print((df["payment_installments"] == 0).sum())

#PARCELAS IGUAL A 0



df.to_csv("dados_tratados_order_payment_dataset.csv",index=False)

print("ETL order payments concluido!")


























