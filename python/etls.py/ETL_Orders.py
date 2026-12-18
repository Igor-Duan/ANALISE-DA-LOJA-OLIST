import pandas as pd

df = pd.read_csv("../../Data/Raw_Datasets/olist_orders_dataset.csv")


print(df.columns)


print(df.duplicated().sum()) ## n da para tirar nada ja que sò  tem datas parecidas ao  todo


df["order_delivered_customer_date"] = pd.to_datetime(df["order_delivered_customer_date"])
print(df.isnull().sum())



print(df["order_delivered_customer_date"])


df["order_delivered_customer_day"] = df["order_delivered_customer_date"].dt.day

print(df["order_delivered_customer_day"])


df["order_delivered_customer_month"] = df["order_delivered_customer_date"].dt.month

print(df["order_delivered_customer_month"])


df["order_delivered_customer_year"] = df["order_delivered_customer_date"].dt.year

print(df["order_delivered_customer_year"])






# relembrar de tirar  o nulo ou mandalo cm  n  informado

print(df["order_delivered_carrier_date"])

# transformar em month, day, year e etc



print(df["order_approved_at"].head())

# mexer no tempo(separar em month day e year) e algumas colunas nulas


# nulo

print(df[df["order_delivered_customer_date"].isnull()]["order_status"].value_counts())



print(df[(df["order_status"] == "delivered") & (df["order_delivered_customer_date"].isnull())])


df.to_csv("Dados_Tratados_Orders.csv", index=False)


print("etl orders concluido")


































