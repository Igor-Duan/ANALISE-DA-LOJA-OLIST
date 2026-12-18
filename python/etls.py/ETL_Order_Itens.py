import pandas as pd

df = pd.read_csv("../../Data/Raw_Datasets/olist_order_items_dataset.csv")

print(df.isnull().sum())

print(df.duplicated().sum())

# -- nenhum nulo ou duplicado EM ORDERS --


print(df.head())


print(df.columns)

df["price_with_freight"] = df["price"] + df["freight_value"]



df["price_diff_freight"] = df["price"] - df["freight_value"]

print(df["price_with_freight"].sum())

df["shipping_limit_date"] = pd.to_datetime(df["shipping_limit_date"])

df["shipping_limit_date_year"] = df["shipping_limit_date"].dt.year


df["shipping_limit_date_month"] = df["shipping_limit_date"].dt.month

df["shipping_limit_date_day"] = df["shipping_limit_date"].dt.day


print(df.columns)


print(df.groupby("shipping_limit_date_month")["freight_value"]. sum().sort_values(ascending=False))



print(df.groupby("seller_id")["price_with_freight"]. sum().sort_values(ascending=False))








print(df["shipping_limit_date"].dtype)


df.to_csv("dados_tratados_Itens.csv", index=False)


print(" ETL itens concluido!")





