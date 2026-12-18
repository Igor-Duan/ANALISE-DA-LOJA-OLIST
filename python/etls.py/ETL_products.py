import pandas as pd
df = pd.read_csv("../../Data/Raw_Datasets/olist_products_dataset.csv")


# analise de coluna

print(df.columns)

#analise de validação de dados

print(df.duplicated().sum()) # nenhum duplicado

print(df.isna().sum()) # existem alguns nulos mas eles podem ser ainda importante para analise, para eu ter mais informações de dados

# ---

#volume do produto

df["product_volumn"] = df["product_length_cm"] * df["product_height_cm"] * df["product_width_cm"]

print(df["product_volumn"])


df["product_weight_kg"] = df["product_weight_g"] / 1000

print(df["product_weight_kg"])


df["product_density"] = df["product_weight_g"] / df["product_volumn"].replace(0,float("NaN"))
print(df["product_density"])

df.to_csv("dados_tratados_products_dataset.csv",index=False)


print("ETL de produtos concluido!")