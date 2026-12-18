import pandas as pd

df = pd.read_csv("../../Data/Raw_Datasets/olist_order_reviews_dataset.csv")


#--


print(df.duplicated().sum()) # não existem duplicada


print(df.isna().sum()) # tem  muitos valores nulos mas provalvelmente e so comentarios vazios


#---



df["review_creation_date"] = pd.to_datetime(df["review_creation_date"])


df["review_creation_month"] = df["review_creation_date"].dt.month

df["review_creation_year"] = df["review_creation_date"].dt.year

df["review_creation_day"] = df["review_creation_date"].dt.day


df["review_answer_timestamp"] = pd.to_datetime(df["review_answer_timestamp"])

df["review_answer_timestamp_year"] = df["review_answer_timestamp"].dt.year

df["review_answer_timestamp_month"] = df["review_answer_timestamp"].dt.month

df["review_answer_timestamp_day"] = df["review_answer_timestamp"].dt.day


#--



print(df.columns)

print(df.describe())

print(df.groupby("review_score")["review_score"].value_counts().sort_values(ascending=False))

#--

df.to_csv("dados_limpos_order_reviews_dataset.csv",index=False)